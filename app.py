import os
from email_validator import validate_email, EmailNotValidError
from flask_wtf.csrf import CSRFProtect

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from database import init_db, add_request, get_requests


app = Flask(__name__)

# Session security
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(32)
csrf = CSRFProtect(app)

# =========================================
# CONSTANTS
# =========================================

REQUEST_TYPES = [
    "New project",
    "Support",
    "Partnership",
    "Other"
]

MAX_MESSAGE_LENGTH = 2000


# =========================================
# TRANSLATIONS
# =========================================

TRANSLATIONS = {

    "en": {

        "page_title": "Submit a Request | SARH",
        "portal": "REQUEST PORTAL",
        "eyebrow": "WE'RE HERE TO HELP",
        "heading": "Let's start a conversation.",
        "intro": "Tell us a little about what you need. Our team will be happy to hear from you.",

        "name": "Full Name",
        "name_placeholder": "Enter your full name",

        "email": "Email Address",
        "email_placeholder": "name@example.com",

        "request_type": "Request Type",
        "choose_type": "Choose a request type",

        "message": "How can we help?",
        "message_placeholder": "Tell us more about your request...",

        "max_message": "Maximum",
        "characters": "characters.",

        "submit": "Submit Your Request",

        "success_title": "Request submitted successfully!",
        "success_message": "Thank you for contacting us. Your request has been received.",

        "admin_link": "View Admin Requests",
        "footer": "All rights reserved.",

        "total_requests": "Total Requests",
        "latest_submission": "Latest Submission",
        "submitted_requests": "Submitted Requests",
        "new_request": "New Request",

        "management_center": "MANAGEMENT CENTER",
        "dashboard": "Dashboard Overview",
        "inbox": "INBOX MANAGEMENT",

        "no_requests": "No requests yet",
        "empty_message": "Your inbox is currently empty. New submissions will appear here.",

        "email_error": "Please enter a valid email address.",
        "name_required": "Name is required.",
        "name_length": "Name must not exceed 100 characters.",
        "email_required": "Email is required.",
        "type_error": "Please select a valid request type.",
        "message_required": "Message is required.",
        "message_length": "Message must not exceed 2000 characters.",

        "request_type_names": {
            "New project": "New project",
            "Support": "Support",
            "Partnership": "Partnership",
            "Other": "Other"
        }
    },


    "ar": {

        "page_title": "تقديم طلب | صرح",
        "portal": "بوابة الطلبات",
        "eyebrow": "نحن هنا لمساعدتك",
        "heading": "لنبدأ بالتواصل.",
        "intro": "أخبرنا قليلًا عما تحتاج إليه، وسيسعد فريقنا بالتواصل معك.",

        "name": "الاسم الكامل",
        "name_placeholder": "أدخل اسمك الكامل",

        "email": "البريد الإلكتروني",
        "email_placeholder": "name@example.com",

        "request_type": "نوع الطلب",
        "choose_type": "اختر نوع الطلب",

        "message": "كيف يمكننا مساعدتك؟",
        "message_placeholder": "أخبرنا المزيد عن طلبك...",

        "max_message": "الحد الأقصى",
        "characters": "حرفًا.",

        "submit": "إرسال الطلب",

        "success_title": "تم إرسال طلبك بنجاح!",
        "success_message": "شكرًا لتواصلك معنا. لقد استلمنا طلبك.",

        "admin_link": "عرض طلبات الإدارة",
        "footer": "جميع الحقوق محفوظة.",

        "total_requests": "إجمالي الطلبات",
        "latest_submission": "أحدث طلب",
        "submitted_requests": "الطلبات المستلمة",
        "new_request": "طلب جديد",

        "management_center": "مركز الإدارة",
        "dashboard": "نظرة عامة",
        "inbox": "إدارة الطلبات",

        "no_requests": "لا توجد طلبات حتى الآن",
        "empty_message": "صندوق الطلبات فارغ حاليًا. ستظهر الطلبات الجديدة هنا.",

        "email_error": "يرجى إدخال بريد إلكتروني صحيح.",
        "name_required": "الاسم مطلوب.",
        "name_length": "يجب ألا يتجاوز الاسم 100 حرف.",
        "email_required": "البريد الإلكتروني مطلوب.",
        "type_error": "يرجى اختيار نوع طلب صحيح.",
        "message_required": "الرسالة مطلوبة.",
        "message_length": "يجب ألا تتجاوز الرسالة 2000 حرف.",

        "request_type_names": {
            "New project": "مشروع جديد",
            "Support": "الدعم الفني",
            "Partnership": "شراكة",
            "Other": "أخرى"
        }
    }
}


# =========================================
# LANGUAGE MANAGEMENT
# =========================================

@app.before_request
def set_language():

    selected_language = (
        request.args.get("lang")
        or request.form.get("lang")
    )

    if selected_language in TRANSLATIONS:
        session["language"] = selected_language

    session.setdefault("language", "en")


@app.context_processor
def inject_language():

    language = session.get("language", "en")

    return {
        "lang": language,
        "direction": "rtl" if language == "ar" else "ltr",
        "t": TRANSLATIONS[language],
        "request_type_names": TRANSLATIONS[language]["request_type_names"]
    }


# =========================================
# DATABASE INITIALIZATION
# =========================================

init_db()


# =========================================
# HOME - REQUEST FORM
# =========================================

@app.route("/", methods=["GET", "POST"])
def home():

    language = session.get("language", "en")
    translations = TRANSLATIONS[language]

    errors = {}

    form_data = {
        "name": "",
        "email": "",
        "request_type": "",
        "message": ""
    }

    if request.method == "POST":

        for field in form_data:
            form_data[field] = request.form.get(field, "").strip()

        # Validate name

        if not form_data["name"]:
            errors["name"] = translations["name_required"]

        elif len(form_data["name"]) > 100:
            errors["name"] = translations["name_length"]

        # Validate email

        email = form_data["email"]

        if not email:
            errors["email"] = translations["email_required"]
        else:
            try:
                validate_email(email, check_deliverability=False)
            except EmailNotValidError:
                errors["email"] = translations["email_error"]

        # Validate request type

        if form_data["request_type"] not in REQUEST_TYPES:
            errors["request_type"] = translations["type_error"]


        # Validate message

        message = form_data["message"]

        if not message:
            errors["message"] = translations["message_required"]

        elif len(message) > MAX_MESSAGE_LENGTH:
            errors["message"] = translations["message_length"]


        # Save only if all fields are valid

        if not errors:

            add_request(
                form_data["name"],
                form_data["email"],
                form_data["request_type"],
                form_data["message"]
            )

            return redirect(
                url_for(
                    "home",
                    submitted="1",
                    lang=language
                )
            )


    return render_template(
        "form.html",
        errors=errors,
        form_data=form_data,
        request_types=REQUEST_TYPES,
        submitted=request.args.get("submitted") == "1",
        max_message_length=MAX_MESSAGE_LENGTH
    )


# =========================================
# ADMIN - REQUEST LIST
# =========================================

@app.route("/admin")
def admin():

    requests = get_requests()

    return render_template(
        "admin.html",
        requests=requests
    )


# =========================================
# RUN APPLICATION
# =========================================

if __name__ == "__main__":

    app.run(debug=False)
