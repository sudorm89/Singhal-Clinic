import json
import os
from pathlib import Path

try:
    from flask import Flask, render_template
except ModuleNotFoundError as error:
    if error.name == "flask":
        raise SystemExit(
            "Flask is not installed yet. Run: python -m pip install -r requirements.txt"
        ) from error
    raise

app = Flask(__name__)
PROJECT_DIR = Path(__file__).resolve().parent
CAMP_NOTICE_FILE = PROJECT_DIR / "camp_notice.json"
GOOGLE_MAPS_KEY_FILE = PROJECT_DIR / "google_maps_api_key.txt"
CAMP_NOTICE_DEFAULT = {
    "active": False,
    "title": "No new camp date posted",
    "date": "",
    "message": "Call the clinic to ask about the next health check-up camp.",
    "updated_on": "",
}

CLINIC = {
    "name": "Singhal Clinic",
    "doctor": "Dr. Amit Singhal",
    "address": "Shop No. 41, Ground Floor, Park Plaza Market, CSC-6, Pocket 6, Sector 9, Rohini, Delhi – 110085",
    "landmark": "Near Metro Pillar No. 400 · Behind Sai Baba Apartment",
    "phones": ["+91 78270 26512", "+91 88608 02550", "011-46082550"],
    "primary_phone": "+917827026512",
    "email": "amitsinghal60@gmail.com",
    "rating": "5.0",
    "google_listing_url": "https://www.google.com/maps/search/?api=1&query=Singhal+Clinic+Sector+9+Rohini+Delhi&query_place_id=ChIJYaRhCDgBDTkRKOWW7H1-EXk",
    "google_review_url": "https://search.google.com/local/writereview?placeid=ChIJYaRhCDgBDTkRKOWW7H1-EXk",
    "fee": "Approx. ₹600",
    "hours": [
        ("Monday – Saturday", "8:30 am – 1:30 pm", "5:00 pm – 8:30 pm"),
        ("Sunday", "9:00 am – 1:30 pm", ""),
    ],
    "map_query": "Singhal Clinic Shop No. 41 Park Plaza Market CSC-6 Sector 9 Rohini Delhi 110085",
}

NAV_ITEMS = [
    ("doctor", "Doctor", "doctor"),
    ("treatments", "Treatments", "treatments"),
    ("facilities", "Facilities", "facilities"),
    ("reviews", "Reviews", "reviews"),
    ("health_camps", "Health camps", "camps"),
    ("contact", "Visit us", "contact"),
]


@app.context_processor
def shared_template_data():
    maps_api_key = os.environ.get("GOOGLE_MAPS_API_KEY", "").strip()
    if not maps_api_key:
        try:
            maps_api_key = GOOGLE_MAPS_KEY_FILE.read_text(encoding="utf-8").strip()
        except OSError:
            maps_api_key = ""
    return {"clinic": CLINIC, "nav_items": NAV_ITEMS, "maps_api_key": maps_api_key}


def page(template, title, description, active, **extra_context):
    return render_template(
        template,
        page_title=title,
        page_description=description,
        active_page=active,
        **extra_context,
    )


def read_camp_notice():
    try:
        with CAMP_NOTICE_FILE.open("r", encoding="utf-8") as notice_file:
            notice = json.load(notice_file)
        if not isinstance(notice, dict):
            return CAMP_NOTICE_DEFAULT.copy()
        return {**CAMP_NOTICE_DEFAULT, **notice}
    except (OSError, json.JSONDecodeError):
        return CAMP_NOTICE_DEFAULT.copy()


@app.route("/")
def home():
    return page(
        "home.html",
        "Singhal Clinic | General Medicine & Diabetes Care in Rohini",
        "General medicine, diabetes and chronic care with Dr. Amit Singhal in Sector 9, Rohini, Delhi.",
        "home",
    )


@app.route("/doctor")
def doctor():
    return page(
        "doctor.html",
        "About Dr. Amit Singhal | Singhal Clinic, Rohini",
        "Learn about Dr. Amit Singhal’s qualifications, medical registration and hospital experience.",
        "doctor",
    )


@app.route("/treatments")
def treatments():
    return page(
        "treatments.html",
        "Treatments & General Medicine | Singhal Clinic",
        "Explore general medicine, diabetes and chronic condition care offered at Singhal Clinic in Rohini.",
        "treatments",
    )


@app.route("/facilities")
def facilities():
    return page(
        "facilities.html",
        "Clinic Facilities & Basic Tests | Singhal Clinic",
        "Learn about ECG, blood sugar checks, blood pressure monitoring, nebulisation and basic tests at the clinic.",
        "facilities",
    )


@app.route("/reviews")
def reviews():
    return page(
        "reviews.html",
        "Patient Reviews | Singhal Clinic, Rohini",
        "See Singhal Clinic’s Google rating and open the clinic listing to read patient feedback.",
        "reviews",
    )


@app.route("/health-camps")
def health_camps():
    return page(
        "camps.html",
        "Health Camps & Announcements | Singhal Clinic",
        "Ask Singhal Clinic about upcoming community health check-up camps in Rohini.",
        "health_camps",
        camp_notice=read_camp_notice(),
    )


@app.route("/contact")
def contact():
    return page(
        "contact.html",
        "Contact & Clinic Timings | Singhal Clinic, Rohini",
        "Find Singhal Clinic in Sector 9, Rohini, Delhi. View clinic timings, address and contact numbers.",
        "contact",
    )


if __name__ == "__main__":
    print("Singhal Clinic is running at http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)
