

from flask import Flask, render_template, request

app = Flask(__name__)

faqs = [
    {
        "category": "Admission",
        "question": "How can I apply for admission?",
        "answer": "You can apply through the college admission office or official admission portal.",
        "keywords": ["apply", "admission", "join"]
    },
    {
        "category": "Fees",
        "question": "How can I pay my college fees?",
        "answer": "Students can contact the accounts department for fee payment methods and deadlines.",
        "keywords": ["fees", "payment", "money"]
    },
    {
        "category": "Examination",
        "question": "How can I get my exam timetable?",
        "answer": "Check the examination section of the college website or contact your department.",
        "keywords": ["exam", "timetable", "schedule"]
    },
    {
        "category": "Placement",
        "question": "Does the college provide placement training?",
        "answer": "The placement cell can provide information about aptitude, coding, communication and interview training.",
        "keywords": ["placement", "job", "training", "company"]
    },
    {
        "category": "Scholarship",
        "question": "How can I apply for scholarships?",
        "answer": "Contact the scholarship office to learn about available scholarships, eligibility and required documents.",
        "keywords": ["scholarship", "financial", "student"]
    },
    {
        "category": "Facilities",
        "question": "Does the college provide hostel facilities?",
        "answer": "Contact the college hostel office for accommodation availability, fees and rules.",
        "keywords": ["hostel", "room", "accommodation"]
    },
    {
        "category": "Library",
        "question": "What are the library facilities?",
        "answer": "Contact the library to check book availability, borrowing rules and working hours.",
        "keywords": ["library", "books", "reading"]
    },
    {
        "category": "Transport",
        "question": "Is college bus transportation available?",
        "answer": "Contact the transport department for bus routes, timings and transport fees.",
        "keywords": ["bus", "transport", "travel"]
    },
    {
        "category": "Academics",
        "question": "How can I contact my department?",
        "answer": "Visit your department office or check the official college website for contact details.",
        "keywords": ["department", "hod", "faculty"]
    },
    {
        "category": "Internship",
        "question": "How can I find internship opportunities?",
        "answer": "Check the placement cell announcements and contact your department for internship guidance.",
        "keywords": ["internship", "intern", "training"]
    }
]


@app.route("/", methods=["GET", "POST"])
def home():

    query = request.form.get("question", "").strip()
    category = request.form.get("category", "All")

    results = faqs

    if category != "All":
        results = [
            faq for faq in results
            if faq["category"] == category
        ]

    if query:
        search = query.lower()

        results = [
            faq for faq in results
            if search in faq["question"].lower()
            or search in faq["answer"].lower()
            or any(search in word.lower()
                   for word in faq["keywords"])
        ]

    categories = sorted(set(
        faq["category"] for faq in faqs
    ))

    return render_template(
        "index.html",
        faqs=results,
        categories=categories,
        query=query,
        selected_category=category
    )


@app.route("/about")
def about():
    return """
    <h1>Smart College FAQ Assistant</h1>
    <p>A student support application built with Python Flask.</p>
    <a href="/">Back to Home</a>
    """


if __name__ == "__main__":
    app.run(debug=True)
