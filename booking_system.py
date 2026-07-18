import json
import os
from datetime import datetime

BOOKINGS_FILE = "student_bookings.json"

COURSES = {
    "python": {
        "name": "Python Full Stack",
        "duration": "8 weeks",
        "fee": "12,000 INR (20% discount)",
        "next_batch": "Monday",
        "topics": ["Python", "Django", "React", "Databases", "APIs"]
    },
    "java": {
        "name": "Java Full Stack",
        "duration": "10 weeks",
        "fee": "14,000 INR (20% discount)",
        "next_batch": "Monday",
        "topics": ["Java", "Spring Boot", "React", "Databases", "Microservices"]
    }
}

DEMO_SLOTS = {
    "Monday": ["10:00 AM", "2:00 PM", "4:00 PM"],
    "Tuesday": ["10:00 AM", "2:00 PM", "4:00 PM"],
    "Wednesday": ["10:00 AM", "2:00 PM", "4:00 PM"],
    "Thursday": ["10:00 AM", "2:00 PM", "4:00 PM"],
    "Friday": ["10:00 AM", "2:00 PM", "4:00 PM"]
}


def load_bookings():
    try:
        if not os.path.exists(BOOKINGS_FILE):
            return []
        with open(BOOKINGS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception:
        return []


def save_booking(booking):
    bookings = load_bookings()
    bookings.append(booking)
    with open(BOOKINGS_FILE, "w", encoding="utf-8") as file:
        json.dump(bookings, file, indent=2, ensure_ascii=False)


def create_booking(phone_number, course_name, demo_date, demo_time="10:00 AM", student_name=""):
    booking = {
        "student_name": student_name,
        "student_phone": phone_number,
        "course_name": course_name,
        "demo_date": demo_date,
        "demo_time": demo_time,
        "booking_date": datetime.now().strftime("%Y-%m-%d"),
        "booking_time": datetime.now().strftime("%H:%M:%S"),
        "booking_status": "confirmed"
    }
    save_booking(booking)
    return booking


def get_bookings_for_date(date):
    bookings = load_bookings()
    return [booking for booking in bookings if booking.get("demo_date") == date]


def get_student_booking(phone_number):
    bookings = load_bookings()
    for booking in bookings:
        if booking.get("student_phone") == phone_number:
            return booking
    return None


def get_booking_confirmation_message(booking):
    return (
        f"బ్రో! మీ booking confirm అయ్యింది. Course: {booking.get('course_name')}, "
        f"Date: {booking.get('demo_date')}, Time: {booking.get('demo_time')}."
    )


def get_course_info(course_name):
    if not course_name:
        return None
    key = course_name.strip().lower()
    if key in COURSES:
        return COURSES[key]
    if "python" in key:
        return COURSES.get("python")
    if "java" in key:
        return COURSES.get("java")
    return None
