from flask import Flask, request, render_template, jsonify, redirect, url_for
from twilio.twiml.voice_response import VoiceResponse, Gather
from dotenv import load_dotenv
import os
import sys
import subprocess
import time
import urllib.request
import urllib.error
import json
import shutil
from knowledge_base import COURSE_INFO, FAQS
from question_answerer import detect_question_type, generate_answer
from sales_intelligence import (get_intro_message, get_interest_check, get_yes_response,
                                get_no_response, get_answer_intro, get_after_answer,
                                get_demo_message, get_close, handle_objection)
from course_booking import (get_course_selection, get_course_confirmation, get_demo_booking,
                           get_demo_time, get_booking_confirmation, get_closing,
                           extract_course, extract_day, extract_time)
from booking_system import create_booking

app = Flask(__name__)
load_dotenv()


def get_local_ngrok_path():
    local_path = os.path.join(os.getcwd(), "ngrok.exe")
    if os.path.exists(local_path):
        return local_path
    return shutil.which("ngrok")


def get_ngrok_tunnels():
    try:
        with urllib.request.urlopen("http://127.0.0.1:4040/api/tunnels") as response:
            data = json.load(response)
            return data.get("tunnels", [])
    except Exception:
        return []


def get_public_voice_url():
    tunnels = get_ngrok_tunnels()
    for tunnel in tunnels:
        if tunnel.get("proto") == "https":
            public_url = tunnel.get("public_url")
            return f"{public_url}/voice"
    return None


def start_ngrok(port=5000):
    ngrok_path = get_local_ngrok_path()
    if not ngrok_path:
        raise RuntimeError("ngrok executable not found")
    subprocess.Popen([ngrok_path, "http", str(port)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    start = time.time()
    while time.time() - start < 15:
        url = get_public_voice_url()
        if url:
            return url
        time.sleep(1)
    raise RuntimeError("ngrok tunnel did not start in time")


def ensure_voice_webhook_url():
    webhook_url = os.getenv("VOICE_WEBHOOK_URL", "")
    if webhook_url:
        return webhook_url
    public_url = get_public_voice_url()
    if public_url:
        return public_url
    return start_ngrok(5000)


call_state = {}
conversation_history = {}


def get_state(call_id):
    if call_id not in call_state:
        call_state[call_id] = {
            "stage": "intro",
            "questions_asked": [],
            "demo_offered": False,
            "course_selected": None,
            "demo_date": None,
            "demo_time": None,
            "student_name": None,
            "student_mobile": None,
            "details_step": 0,
            "interested": False
        }
    return call_state[call_id]


def update_state(call_id, state):
    call_state[call_id] = state


def is_affirmative(text):
    if not text:
        return False
    text = text.lower()
    return any(word in text for word in ["yes", "ya", "yup", "sure", "okay", "want", "నేను", "అవును", "సరే"])


def is_negative(text):
    if not text:
        return False
    text = text.lower()
    return any(word in text for word in ["no", "don't", "dont", "nah", "not interested", "కాదు", "లేదు"])


def add_to_history(call_id, role, text):
    if call_id not in conversation_history:
        conversation_history[call_id] = []
    conversation_history[call_id].append({"role": role, "text": text})


def get_turn(call_id):
    state = get_state(call_id)
    return len(conversation_history.get(call_id, []))


def increment_turn(call_id):
    add_to_history(call_id, "system", "turn increment")


def get_stage_followup_prompt(state):
    stage = state.get("stage")
    if stage == "course_selection":
        return get_course_selection()
    if stage == "demo_interest":
        return get_demo_booking(state.get("course_selected", "course"))
    if stage == "demo_date_selection":
        return get_demo_time()
    if stage == "demo_time_selection":
        return "Please tell me your name and phone number so I can confirm your demo booking."
    return None


def try_general_question_response(response, call_id, user_input, state):
    question_type, direct_answer = detect_question_type(user_input)
    if question_type == "unclear":
        return None
    answer = direct_answer if direct_answer else generate_answer(question_type, user_input)
    add_to_history(call_id, "assistant", answer)
    twiml = VoiceResponse()
    gather = Gather(input="speech", action="/process", method="POST", timeout=3)
    gather.say(answer, voice="Polly.Aditi", language="en-IN")
    twiml.append(gather)
    follow_up = get_stage_followup_prompt(state)
    if follow_up:
        twiml.say(follow_up, voice="Polly.Aditi", language="en-IN")
    return str(twiml)


@app.route("/health", methods=["GET"])
def health():
    return "✅ Real AI Sales Agent is running with ACTUAL course knowledge!"


@app.route("/", methods=["GET"])
def index():
    webhook_url = os.getenv("VOICE_WEBHOOK_URL", "")
    return render_template("index.html", voice_webhook_url=webhook_url)


@app.route("/trigger_call", methods=["POST"])
def trigger_call():
    data = request.get_json(force=True, silent=True) or request.form
    phone = data.get("phone")
    if not phone:
        return jsonify({"success": False, "message": "Phone number is required."}), 400

    required_env = ["TWILIO_ACCOUNT_SID", "TWILIO_AUTH_TOKEN", "TWILIO_FROM_NUMBER", "VOICE_WEBHOOK_URL"]
    missing = [var for var in required_env if not os.getenv(var)]
    if missing:
        return jsonify({"success": False, "message": f"Missing env vars: {', '.join(missing)}"}), 500

    simulate_mode = os.getenv("SIMULATE_MODE", "false").lower() in ["true", "1", "yes"]
    if simulate_mode:
        payload = urllib.parse.urlencode({
            "CallSid": "SIMULATED_CALL_SID",
            "From": phone,
            "To": os.getenv("TWILIO_FROM_NUMBER", ""),
            "CallStatus": "in-progress"
        }).encode()
        req = urllib.request.Request(os.getenv("VOICE_WEBHOOK_URL"), data=payload)
        try:
            with urllib.request.urlopen(req) as resp:
                resp.read()
        except Exception:
            pass
        return jsonify({"success": True, "message": "Simulated call triggered."})

    from twilio.rest import Client
    client = Client(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN"))
    try:
        call = client.calls.create(to=phone, from_=os.getenv("TWILIO_FROM_NUMBER"), url=os.getenv("VOICE_WEBHOOK_URL"))
        return jsonify({"success": True, "message": f"Call initiated: {call.sid}"})
    except Exception as exc:
        return jsonify({"success": False, "message": str(exc)}), 500


@app.route("/voice", methods=["POST"])
def voice():
    call_id = request.values.get("CallSid", "unknown")
    from_number = request.values.get("From", "")
    state = get_state(call_id)
    state["student_mobile"] = from_number
    update_state(call_id, state)
    add_to_history(call_id, "assistant", "call_started")

    response = VoiceResponse()
    gather = Gather(input="speech", action="/process", method="POST", timeout=3)
    text = f"{get_intro_message()} {get_interest_check()}"
    gather.say(text, voice="Polly.Aditi", language="en-IN")
    response.append(gather)
    response.redirect("/voice")
    return str(response)


@app.route("/process", methods=["POST"])
def process():
    user_input = request.values.get("SpeechResult", "") or request.values.get("Transcript", "") or ""
    call_id = request.values.get("CallSid", "unknown")
    state = get_state(call_id)
    add_to_history(call_id, "user", user_input)
    turn = get_turn(call_id)

    response = VoiceResponse()
    if not user_input.strip():
        response.say("Sorry, I could not hear you clearly. Please repeat.", voice="Polly.Aditi", language="en-IN")
        gather = Gather(input="speech", action="/process", method="POST", timeout=3)
        response.append(gather)
        return str(response)

    if any(phrase in user_input.lower() for phrase in ["stop calling", "don't call", "do not call", "remove me"]):
        response.say("మీకు సమస్య ఉంటే మాఫీ. ఇప్పుడు ఆ call ముగిస్తా బ్రో.", voice="Polly.Aditi", language="en-IN")
        response.hangup()
        return str(response)

    if state["stage"] == "intro":
        if is_affirmative(user_input):
            state["stage"] = "course_selection"
            state["interested"] = True
            update_state(call_id, state)
            response.say(get_yes_response(), voice="Polly.Aditi", language="en-IN")
            gather = Gather(input="speech", action="/process", method="POST", timeout=3)
            gather.say(get_course_selection(), voice="Polly.Aditi", language="en-IN")
            response.append(gather)
            return str(response)
        if is_negative(user_input):
            response.say(get_no_response(), voice="Polly.Aditi", language="en-IN")
            response.hangup()
            return str(response)
        general = try_general_question_response(response, call_id, user_input, state)
        if general:
            return general
        response.say("నాకు మీ answer అంత క్లియర్ కాలేదు. మీరు interest ఉందా అని చెప్పండి బ్రో.", voice="Polly.Aditi", language="en-IN")
        gather = Gather(input="speech", action="/process", method="POST", timeout=3)
        response.append(gather)
        return str(response)

    if state["stage"] == "course_selection":
        course = extract_course(user_input)
        if course:
            state["course_selected"] = course
            state["stage"] = "demo_interest"
            update_state(call_id, state)
            response.say(get_course_confirmation(course), voice="Polly.Aditi", language="en-IN")
            gather = Gather(input="speech", action="/process", method="POST", timeout=3)
            gather.say(get_demo_booking(course), voice="Polly.Aditi", language="en-IN")
            response.append(gather)
            return str(response)
        general = try_general_question_response(response, call_id, user_input, state)
        if general:
            return general
        response.say("దయచేసి Python లేదా Java course ఎంచుకోండి బ్రో.", voice="Polly.Aditi", language="en-IN")
        gather = Gather(input="speech", action="/process", method="POST", timeout=3)
        response.append(gather)
        return str(response)

    if state["stage"] == "demo_interest":
        if is_affirmative(user_input):
            state["stage"] = "demo_date_selection"
            update_state(call_id, state)
            response.say(get_demo_time(), voice="Polly.Aditi", language="en-IN")
            gather = Gather(input="speech", action="/process", method="POST", timeout=3)
            response.append(gather)
            return str(response)
        if is_negative(user_input):
            response.say("సరే బ్రో. మీకు అవసరం లేకపోతే తరువాత contact చేస్తాం.", voice="Polly.Aditi", language="en-IN")
            response.hangup()
            return str(response)
        general = try_general_question_response(response, call_id, user_input, state)
        if general:
            return general
        response.say("Demo కోసం హاں చెప్పండి లేదా లేదు చెప్పండి బ్రో.", voice="Polly.Aditi", language="en-IN")
        gather = Gather(input="speech", action="/process", method="POST", timeout=3)
        response.append(gather)
        return str(response)

    if state["stage"] == "demo_date_selection":
        day = extract_day(user_input)
        if day:
            state["demo_date"] = day
            state["stage"] = "demo_time_selection"
            update_state(call_id, state)
            response.say(get_demo_time(), voice="Polly.Aditi", language="en-IN")
            gather = Gather(input="speech", action="/process", method="POST", timeout=3)
            response.append(gather)
            return str(response)
        general = try_general_question_response(response, call_id, user_input, state)
        if general:
            return general
        response.say("దయచేసి Monday నుండి Friday మధ్య ఒక demo day చెప్పండి బ్రో.", voice="Polly.Aditi", language="en-IN")
        gather = Gather(input="speech", action="/process", method="POST", timeout=3)
        response.append(gather)
        return str(response)

    if state["stage"] == "demo_time_selection":
        demo_time = extract_time(user_input)
        if demo_time:
            state["demo_time"] = demo_time
            state["stage"] = "collect_student_details"
            update_state(call_id, state)
            response.say("Nice బ్రో. ఇప్పుడు మీ name చెప్పండి.", voice="Polly.Aditi", language="en-IN")
            gather = Gather(input="speech", action="/process", method="POST", timeout=3)
            response.append(gather)
            return str(response)
        general = try_general_question_response(response, call_id, user_input, state)
        if general:
            return general
        response.say("Available times: 10 AM, 2 PM, 4 PM. దయచేసి ఒక time చెప్పండి బ్రో.", voice="Polly.Aditi", language="en-IN")
        gather = Gather(input="speech", action="/process", method="POST", timeout=3)
        response.append(gather)
        return str(response)

    if state["stage"] == "collect_student_details":
        if state["details_step"] == 0:
            state["student_name"] = user_input.strip()
            state["details_step"] = 1
            update_state(call_id, state)
            response.say("మీ phone number చెప్పండి, country code తో ఒకటకి.", voice="Polly.Aditi", language="en-IN")
            gather = Gather(input="speech", action="/process", method="POST", timeout=3)
            response.append(gather)
            return str(response)

        if state["details_step"] == 1:
            state["student_mobile"] = user_input.strip()
            state["details_step"] = 2
            update_state(call_id, state)
            response.say(
                f"మీ పేరు {state['student_name']}, ఫోన్ {state['student_mobile']} correct ఏనా? హاں లేదా కాదు చెప్పండి.",
                voice="Polly.Aditi", language="en-IN"
            )
            gather = Gather(input="speech", action="/process", method="POST", timeout=3)
            response.append(gather)
            return str(response)

        if state["details_step"] == 2:
            if is_affirmative(user_input):
                booking = create_booking(
                    phone_number=state["student_mobile"],
                    course_name=state["course_selected"],
                    demo_date=state["demo_date"],
                    demo_time=state["demo_time"],
                    student_name=state["student_name"]
                )
                response.say(get_booking_confirmation(booking), voice="Polly.Aditi", language="en-IN")
                response.say(get_closing(booking), voice="Polly.Aditi", language="en-IN")
                response.hangup()
                return str(response)
            if is_negative(user_input):
                state["details_step"] = 0
                update_state(call_id, state)
                response.say("సరే బ్రో, మళ్లీ మీ పేరు చెప్పండి.", voice="Polly.Aditi", language="en-IN")
                gather = Gather(input="speech", action="/process", method="POST", timeout=3)
                response.append(gather)
                return str(response)
            response.say("హاں లేదా కాదు చెప్పండి బ్రో.", voice="Polly.Aditi", language="en-IN")
            gather = Gather(input="speech", action="/process", method="POST", timeout=3)
            response.append(gather)
            return str(response)

    general = try_general_question_response(response, call_id, user_input, state)
    if general:
        return general

    response.say("సరే బ్రో, మీ question clear కాదు. మరలా చెప్పవచ్చా?", voice="Polly.Aditi", language="en-IN")
    gather = Gather(input="speech", action="/process", method="POST", timeout=3)
    response.append(gather)
    return str(response)


if __name__ == "__main__":
    ensure_voice_webhook_url()
    app.run(debug=True, port=5000)
