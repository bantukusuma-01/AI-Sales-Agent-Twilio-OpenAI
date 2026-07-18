from twilio.rest import Client
from dotenv import load_dotenv
import os
import sys
import urllib.parse
import urllib.request

load_dotenv()

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_FROM_NUMBER = os.getenv("TWILIO_FROM_NUMBER", "")
VOICE_WEBHOOK_URL = os.getenv("VOICE_WEBHOOK_URL", "")
SIMULATE_MODE = os.getenv("SIMULATE_MODE", "false").lower() in ["true", "1", "yes"]


def get_phone_number_from_args():
    args = [arg for arg in sys.argv[1:] if arg != "--simulate"]
    if args:
        return args[0]
    return os.getenv("STUDENT_PHONE_NUMBER", "")


def validate_env_vars():
    missing = []
    for var in ["TWILIO_ACCOUNT_SID", "TWILIO_AUTH_TOKEN", "TWILIO_FROM_NUMBER", "VOICE_WEBHOOK_URL"]:
        if not os.getenv(var):
            missing.append(var)
    if missing:
        raise RuntimeError(f"Missing environment variables: {', '.join(missing)}")


def simulate_call(phone_number):
    print("[SIMULATION MODE] No real Twilio call will be placed")
    data = urllib.parse.urlencode({
        "CallSid": "SIMULATED_CALL_SID",
        "From": phone_number,
        "To": TWILIO_FROM_NUMBER,
        "CallStatus": "in-progress"
    }).encode()
    request = urllib.request.Request(VOICE_WEBHOOK_URL, data=data)
    with urllib.request.urlopen(request) as response:
        print("Webhook response:", response.read().decode())
    print("Simulation complete")


def place_real_call(phone_number):
    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    try:
        call = client.calls.create(to=phone_number, from_=TWILIO_FROM_NUMBER, url=VOICE_WEBHOOK_URL)
        print(f"Call initiated successfully. SID: {call.sid}")
    except Exception as exc:
        error_message = str(exc)
        if "21219" in error_message:
            print("Trial account restriction: Cannot call this number. Upgrade Twilio account or verify the number.")
        else:
            print("Twilio error:", error_message)
        sys.exit(1)


if __name__ == "__main__":
    validate_env_vars()
    phone = get_phone_number_from_args()
    if not phone:
        print("Please provide a phone number with country code.")
        sys.exit(1)
    if SIMULATE_MODE or "--simulate" in sys.argv:
        simulate_call(phone)
    else:
        place_real_call(phone)
