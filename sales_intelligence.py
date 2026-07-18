class SalesIntelligence:
    def get_introduction(self):
        return (
            "హలో బ్రో! నేను అజయ్. Ten Thousand Coders నుండి calling. నాకు soft skills and technical training లో 10 years experience ఉంది బ్రో. "
            "మీకు software engineer కావలసిందేనా బ్రో?"
        )

    def get_interest_question(self):
        return "Engineering student ఆవా లేదా technical skills learn చేయాలనుకుంటున్నావా బ్రో? Yes లేదా no చెప్పు బ్రో."

    def get_encouragement_response(self):
        return (
            "బాగుంది బ్రో! నీ interest చూసి నాకు చాలా సంతోషం. ఈ course లో నీరు actual industry practices, real projects, job-ready skills నేర్చుకుంటావు బ్రో."
        )

    def get_rejection_response(self):
        return "సరే బ్రో, ఏ problem లేదు. తర్వాత నీకు interest వచ్చే తర్వాత call చేస్తూ ఉంటాను బ్రో."

    def get_mid_flow_answer_intro(self, question_type):
        responses = {
            "fees_and_discounts": "నీకు సరైన question బ్రో! ఈ investment గురించి honest explain చేస్తాను బ్రో. ",
            "placement_guarantee": "చాలా important question బ్రో! నేను నా 10 years experience నుండి చెప్తాను బ్రో. ",
            "course_timing": "ఈ schedule గురించి explain చేయడానికి ready గా ఉన్నాను బ్రో. ",
            "prerequisite_skills": "బ్రో, ఈ pre-requisite గురించి discuss చేద్దాం. ",
            "batch_size": "ఈ batch size policy explain చేసుకుంటాం బ్రో. ",
            "after_course": "After course support గురించి clear చేసి తక్కువ రోజుల్లో మీరు job-ready అయ్యేలా చూస్తాం బ్రో. ",
            "refund_policy": "మీ安心 కోసం refund policy explain చేస్తాను బ్రో. "
        }
        return responses.get(question_type, "నీ question కి friendly response ఇస్తున్నాను బ్రో. ")

    def get_after_answer_continuation(self):
        return (
            "ఇక్కడ చెప్పిన విషయాలు clear అయ్యాయా బ్రో? ఇంకొంచెం details కావాలా? నేను మీకు help చేస్తాను బ్రో."
        )

    def get_demo_push_message(self, turn_number):
        if turn_number >= 4:
            return (
                "తర్వాత నేను నీకు suggest చేస్తాను బ్రో - free demo class కి వెళ్లు బ్రో. "
                "Demo లో free coding session, doubts clear, career guidance ఉంటుంది."
            )
        return None

    def get_closing_message(self):
        return (
            "ఇది చాలా nice conversation బ్రో. నీతో మాట్లాడటం చాలా బాగా ఉంది బ్రో. "
            "పోయే ముందు free demo consider చేయు బ్రో, future కోసం ఇది good opportunity."
        )

    def get_objection_handler(self, objection_type):
        handlers = {
            "expensive": (
                "ఇది expense కాదు investment బ్రో. మీరు skills నేర్చుకుని 6 months లోఈ డబ్బు easily recover చేసుకోవచ్చు. "
                "Real projects, job support తో మీ career కి boost వస్తుంది బ్రో."
            ),
            "time": (
                "ఏ busy schedule ఉన్నా problem కాదు బ్రో. మేము flexible schedule ఇస్తాము: evening classes, weekend classes, recorded sessions."
            ),
            "doubt": (
                "మీకు安心 కావాలంటే 30-day money back guarantee ఉంది బ్రో. మొదటి month బాగలేదంటే refund policy apply అవుతుంది."
            ),
            "job_guarantee": (
                "100% guarantee చెప్పలేము బ్రో, కానీ 85% placement rate ఉంది. Resume building, interview prep, referrals, freelance projects support చేస్తాము."
            )
        }
        return handlers.get(objection_type, "నా experience ప్రకారం ఇది మీకు మంచి opportunity బ్రో. ఏ concern ఉంటే specific గా అడగండి బ్రో.")


sales_person = SalesIntelligence()


def get_intro_message():
    return sales_person.get_introduction()


def get_interest_check():
    return sales_person.get_interest_question()


def get_yes_response():
    return sales_person.get_encouragement_response()


def get_no_response():
    return sales_person.get_rejection_response()


def get_answer_intro(q_type):
    return sales_person.get_mid_flow_answer_intro(q_type)


def get_after_answer():
    return sales_person.get_after_answer_continuation()


def get_demo_message(turn):
    return sales_person.get_demo_push_message(turn)


def get_close():
    return sales_person.get_closing_message()


def handle_objection(obj_type):
    return sales_person.get_objection_handler(obj_type)
