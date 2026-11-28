
from flask import Flask, render_template, jsonify

app = Flask(__name__)

lessons = [
    {
        "id": 1,
        "title": "Cybersecurity Fundamentals",
        "description": "Learn the basics of digital security.",
        "content": "Cybersecurity is the practice of protecting computers, networks and data from digital attacks. Its three main principles are confidentiality, integrity and availability."
    },
    {
        "id": 2,
        "title": "Network Security",
        "description": "Understand how networks are protected.",
        "content": "Network security protects connected devices and information. Firewalls, encryption and secure network configurations help reduce risks."
    },
    {
        "id": 3,
        "title": "Password Security",
        "description": "Learn about secure authentication.",
        "content": "Strong passwords should be long, unique and difficult to guess. Password managers and multi-factor authentication improve account security."
    },
    {
        "id": 4,
        "title": "Phishing Awareness",
        "description": "Recognize deceptive messages.",
        "content": "Phishing uses deceptive emails, messages or websites to trick people into sharing information. Check senders carefully and verify unexpected requests independently."
    },
    {
        "id": 5,
        "title": "Digital Privacy",
        "description": "Protect your personal information.",
        "content": "Digital privacy involves controlling how personal information is collected, stored and shared. Review app permissions and use privacy settings."
    },
    {
        "id": 6,
        "title": "Ethical Hacking",
        "description": "Explore responsible security testing.",
        "content": "Ethical hacking involves testing systems with explicit permission to identify weaknesses and help improve security."
    }
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/lessons")
def lesson_list():
    return render_template("lessons.html", lessons=lessons)

@app.route("/lesson/<int:lesson_id>")
def lesson_detail(lesson_id):
    lesson = next((l for l in lessons if l["id"] == lesson_id), None)

    if lesson is None:
        return "Lesson not found", 404

    return render_template("lesson.html", lesson=lesson)
@app.route("/quiz")
def quiz():
    return render_template("quiz.html")

@app.route("/api/lessons")
def api_lessons():
    return jsonify(lessons)

if __name__ == "__main__":
    app.run(debug=True)
