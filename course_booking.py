class CourseBookingManager:
    def get_course_selection_message(self):
        return (
            "బ్రో, ఎవరికి Full Stack course కావాలి? \n"
            "1. Python Full Stack - 8 weeks, 12,000 INR (after discount)\n"
            "2. Java Full Stack - 10 weeks, 14,000 INR (after discount)\n"
            "Please say 'Python', 'Java', 'Python Full Stack', or 'Java Full Stack' బ్రో."
        )

    def get_course_confirmation(self, course_name):
        if course_name.lower() == "python":
            course_details = "Python Full Stack course, 8 weeks, includes Python, Django, Flask, React, APIs, databases."
        else:
            course_details = "Java Full Stack course, 10 weeks, includes Java, Spring Boot, React, Microservices, databases."
        return (
            f"బాగుందా బ్రో! నీరు {course_name} చేయాలనుకుంటున్నారా బ్రో... "
            f"{course_details} "
            "Next batch soon, free demo available with live coding and doubt clarification బ్రో."
        )

    def get_demo_booking_message(self, course_name):
        return (
            f"బ్రో, {course_name} కోసం free demo booking చేయాలా? "
            "Available days: Monday, Tuesday, Wednesday, Thursday, Friday. "
            "ఏ రోజు convenient అనిపిస్తే చెప్పు బ్రో."
        )

    def get_demo_time_message(self):
        return (
            "Demo available times: 10:00 AM, 2:00 PM, 4:00 PM. "
            "ఏ time convenient అనిపిస్తే చెప్పు బ్రో."
        )

    def get_booking_confirmation(self, booking):
        return (
            f"బ్రో! Booking confirmed for {booking.get('course_name')} demo on {booking.get('demo_date')} at {booking.get('demo_time')}. "
            "నేను ఇప్పుడు మీ details save చేసినాను బ్రో."
        )

    def get_closing_message(self, booking):
        return (
            f"Thank you బ్రో! మీ booking details: {booking.get('course_name')} demo on {booking.get('demo_date')} at {booking.get('demo_time')}. "
            "Details SMS ద్వారా పంపబడతాయి. See you soon బ్రో! All the best for your bright future బ్రో!"
        )

    def get_course_name_from_input(self, user_input):
        if not user_input:
            return None
        text = user_input.lower()
        if "python" in text or "py" in text:
            return "python"
        if "java" in text:
            return "java"
        return None

    def get_day_from_input(self, user_input):
        if not user_input:
            return None
        text = user_input.lower()
        for day in ["monday", "tuesday", "wednesday", "thursday", "friday"]:
            if day in text:
                return day.capitalize()
        return None

    def get_time_from_input(self, user_input):
        if not user_input:
            return None
        text = user_input.lower()
        if "10" in text or "morning" in text or "10am" in text or "10 am" in text:
            return "10:00 AM"
        if "2" in text or "afternoon" in text or "2pm" in text or "2 pm" in text:
            return "2:00 PM"
        if "4" in text or "evening" in text or "4pm" in text or "4 pm" in text:
            return "4:00 PM"
        return None


booking_manager = CourseBookingManager()


def get_course_selection():
    return booking_manager.get_course_selection_message()


def get_course_confirmation(course_name):
    return booking_manager.get_course_confirmation(course_name)


def get_demo_booking(course_name):
    return booking_manager.get_demo_booking_message(course_name)


def get_demo_time():
    return booking_manager.get_demo_time_message()


def get_booking_confirmation(booking):
    return booking_manager.get_booking_confirmation(booking)


def get_closing(booking):
    return booking_manager.get_closing_message(booking)


def extract_course(user_input):
    return booking_manager.get_course_name_from_input(user_input)


def extract_day(user_input):
    return booking_manager.get_day_from_input(user_input)


def extract_time(user_input):
    return booking_manager.get_time_from_input(user_input)
