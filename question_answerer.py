from knowledge_base import FAQS


def detect_question_type(user_text):
    if not user_text:
        return "unclear", None
    text = user_text.lower()

    if any(phrase in text for phrase in ["who are you", "who r you", "what is your name", "introduce yourself", "tell me about yourself", "who is speaking"]):
        return "who_are_you", None
    if any(phrase in text for phrase in ["what can you do", "what do you do", "your purpose", "how can you help", "help me", "what are you"]):
        return "what_can_you_do", None
    if "gemini" in text:
        if any(phrase in text for phrase in ["how", "work", "works", "what is", "explain", "how does", "does it"]):
            return "how_gemini_works", None
        return "google_gemini", None
    if any(phrase in text for phrase in ["what is ai", "ai how", "how does ai work", "artificial intelligence", "large language model", "llm", "chatgpt"]):
        return "what_is_ai", None
    if any(phrase in text for phrase in ["transformer", "attention mechanism", "attention model", "large language model", "llm"]):
        return "what_is_llm", None
    if any(phrase in text for phrase in ["training data", "trained on", "training process", "train the model", "fine tune"]):
        return "what_is_training_data", None
    if any(phrase in text for phrase in ["are you a sales", "sales agent", "salesperson", "sales person", "are you both", "agent or ai"]):
        return "are_you_sales_agent", None
    if any(phrase in text for phrase in ["how do you work", "how do you answer", "how are you responding", "how do you know", "how does this work"]):
        return "how_ai_assistant_works", None
    if any(phrase in text for phrase in ["course details", "full stack course", "python full stack", "course content", "tell me about course"]):
        return "course_details", None
    if any(phrase in text for phrase in ["book slot", "demo slot", "demo booking", "free demo", "demo class", "book demo"]):
        return "demo_class", "YES! We have completely FREE demo class - 1 hour hands-on coding session..."
    if any(word in text for word in ["doubt", "confused", "clear", "understand", "not clear"]):
        return "general_doubt", "బ్రో, doubt clear చెయ్యడానికి నేను మీకు help చేస్తాను. ఏ part unclear అనీ చెప్పు బ్రో."
    if "what" in text or "full stack" in text:
        return "what_is_full_stack", None
    if "why python" in text or "why learn python" in text:
        return "why_python", None
    if any(word in text for word in ["placement", "job", "salary"]):
        if "guarantee" in text or "100%" in text:
            return "placement_guarantee", None
        if "salary" in text or "money" in text:
            return "salary_expectations", None
        return "placement", "Our placement rate is 85% and we support with resume building, interview prep, and company referrals."
    if any(word in text for word in ["when", "start date", "batch", "timing", "schedule"]):
        if "flexible" in text or "working" in text:
            return "schedule_flexible", None
        return "course_timing", None
    if any(word in text for word in ["fees", "fee", "cost", "price", "how much", "discount"]):
        return "fees_and_discounts", None
    if any(word in text for word in ["prerequisite", "experience", "knowledge", "beginner", "zero"]) or "python" in text:
        return "prerequisite_skills", None
    if any(word in text for word in ["batch size", "students per batch", "class size"]):
        return "batch_size", None
    if any(word in text for word in ["after", "job assistance", "support"]):
        return "after_course", None
    if any(word in text for word in ["project", "practical", "real project", "build", "create"]):
        return "projects_real", None
    if any(word in text for word in ["internship", "intern", "paid internship"]):
        return "internship", None
    if any(word in text for word in ["refund", "money back", "guarantee", "not satisfied"]):
        return "refund_policy", None
    if any(word in text for word in ["certificate", "certified", "recognized", "value", "worth"]):
        return "certificate_value", None
    if any(word in text for word in ["weeks", "how long", "duration", "learning pace", "8 weeks"]):
        return "learning_pace", None
    if any(word in text for word in ["difficult", "hard", "tough", "easy"]):
        return "difficulty_level", None
    if any(word in text for word in ["time", "busy", "work", "job", "college"]):
        return "time_commitment", None
    if any(word in text for word in ["worth", "value", "benefit", "advantage", "good"]):
        return "course_worth", None
    if any(word in text for word in ["mentor", "teacher", "instructor", "support"]):
        return "mentor_support", None

    return "unclear", None


def generate_answer(question_type, user_text):
    if not question_type:
        return "సరే బ్రో, నాకు మీ question స్పష్టం కాలేదు. మరలా చెప్తారా బ్రో?"

    responses = {
        "who_are_you": "నేను మీ AI sales agent బ్రో! మీకు Full Stack course గురించి explain చేసి, free demo book చేసి, career guidance కూడా ఇస్తాను బ్రో.",
        "what_can_you_do": "నేను మీకు course structure, demo booking, fee details, placement support అన్ని explain చేస్తాను బ్రో. మీ questions కి Telugu-Englishలో స్పష్టంగా answer చేస్తాను బ్రో.",
        "google_gemini": "Google Gemini ఒక advanced AI model బ్రో. ఇది చాలా smart గా text, audio, image process చేస్తుంది.",
        "how_gemini_works": "Gemini ఎలా work చేస్తుంది బ్రో? ఇది large language model, deep learning use చేసి training data మీద train చేయబడింది. Prompt ఇచ్చినప్పుడు contextual answer ఇస్తుంది.",
        "what_is_ai": "చాలా important question బ్రో! AI అంటే künstliche intelligence కాదు, machines స్మార్ట్‌గా work చేయడానికి algorithms, data use చేయడం. మన course లో కూడా real industry tools explain చేస్తాం.",
        "what_is_llm": "LLM అంటే Large Language Model బ్రో. Transformer architecture, attention mechanism use చేయడం వల్ల ఇది text understanding, generation చేయగలదు.",
        "what_is_training_data": "Training data అంటే model trainingకి use చేసిన text, examples. ఇది model behavior define చేస్తుంది. మన course లో data concepts కూడా cover చేయబడతాయి.",
        "are_you_sales_agent": "నేను sales agent అయినా, same time AI assistant కూడా బ్రో. మీకు course details, demo slot, follow-up guidance ఇవ్వగలను బ్రో.",
        "how_ai_assistant_works": "నేను text/voice input analyze చేసి relevant answer ఇచ్చే assistant బ్రో. మేము predefined course knowledge use చేస్తాం, మీ doubts fast గా solve చేస్తాం బ్రో.",
        "course_details": "బాగుంది బ్రో! ఈ course లో Python, Django, Flask, React, REST APIs, databases, deployment, portfolio projects అన్ని నేర్పిస్తాం. ఏవైనా specific questions ఉంటే అడగండి బ్రో.",
        "demo_class": "YES! We have completely FREE demo class - 1 hour hands-on coding session...",
        "general_doubt": "బ్రో doubt clear చేసుకోవడానికి నేను ఇక్కడే ఉన్నాను. ఏ topic గురించి unclear అనిపిస్తే specific గా చెప్పు బ్రో.",
        "what_is_full_stack": f"నీ question బాగుందా బ్రో! {FAQS['what_is_full_stack']['answer']}",
        "why_python": f"నీ question బాగుందా బ్రో! {FAQS['why_python']['answer']}",
        "placement_guarantee": f"చాలా important question బ్రో! {FAQS['placement_guarantee']['answer']}",
        "placement": "మన course లో 85% placement rate ఉంది. Job assistance, resume review, interview prep, and company referrals support చేస్తాం బ్రో.",
        "salary_expectations": f"బ్రో, {FAQS['salary_expectations']['answer']}",
        "course_timing": f"నీ question బాగుందా బ్రో! {FAQS['course_timing']['answer']}",
        "schedule_flexible": f"బ్రో, {FAQS['schedule_flexible']['answer']}",
        "fees_and_discounts": f"నీ question బాగుందా బ్రో! {FAQS['fees_and_discounts']['answer']}",
        "prerequisite_skills": f"నీ question బాగుందా బ్రో! {FAQS['prerequisite_skills']['answer']}",
        "batch_size": f"నీ question బాగుందా బ్రో! {FAQS['batch_size']['answer']}",
        "after_course": f"నీ question బాగుందా బ్రో! {FAQS['after_course']['answer']}",
        "projects_real": f"నీ question బాగుందా బ్రో! {FAQS['projects_real']['answer']}",
        "internship": f"నీ question బాగుందా బ్రో! {FAQS['internship']['answer']}",
        "refund_policy": f"నీ question బాగుందా బ్రో! {FAQS['refund_policy']['answer']}",
        "certificate_value": f"నీ question బాగుందా బ్రో! {FAQS['certificate_value']['answer']}",
        "learning_pace": f"నీ question బాగుందా బ్రో! {FAQS['learning_pace']['answer']}",
        "difficulty_level": "ఈ course easy to follow గా design చేసాం. Beginners కి step-by-step support, mentors help, doubt sessions అందుబాటులో ఉంటాయి బ్రో.",
        "time_commitment": "ఇది flexible course బ్రో. మీరు busy ఉంటే evening లేదా weekend classes లేదా recorded sessions కూడా ఉపయోగించొచ్చు.",
        "course_worth": "ఇది investment బ్రో, expense కాదు. మీరు real skills, projects, job-ready training తీసుకుంటే future salary support చేస్తుంది.",
        "mentor_support": "మన mentors 5-10 years experience కలవారు. 1-on-1 doubts, code review, career guidance, lifetime support అందిస్తారు బ్రో."
    }
    return responses.get(question_type, "నేటి question కి suitable answer కోసం నాకు specific వివరాలు ఇవ్వండి బ్రో.")


def should_push_demo(conversation_turn, interest_level):
    if conversation_turn >= 5:
        return True
    if interest_level >= 2 and conversation_turn >= 3:
        return True
    return False


def get_demo_booking_response():
    return (
        "బ్రో, నేను suggest చేస్తాను: free demo class book చేసుకోండి. "
        "1 hour live coding session, doubt solving, career guidance."
    )


def get_sales_pitch_response(turn_number):
    if turn_number == 0:
        return (
            "హలో! నేను అజయ్. నాకు Ten Thousand Coders నుండి calling ఉంది. "
            "నేను నిన్ను Python Full Stack course గురించి 안내 చేస్తాను. 8 weeks course, 12,000 INR after discount, real projects, placement support."
        )
    return "బ్రో, ఈ course నుంచి మీరు software engineer గా career start చేయగలరు. మీకు interest ఉంటే next step demo book చేద్దాం 브ో."
