from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

# College FAQ details
faqs = {
    "library": "Library timing is 9 AM to 5 PM.",
    "exam": "Exam timetable is available on the notice board.",
    "attendance": "Minimum attendance is 75%.",
    "hostel": "Hostel facilities are available.",
    "bus": "College bus facilities are available.",
    "fees": "Contact the college office for fee details.",
    "placement": "The placement cell provides career guidance.",
    "hod": "Our HOD is Mr./Mrs. [Enter HOD Name].",
    "principal": "Our Principal is Mr./Mrs. [Enter Principal Name].",
    "department": "Our department is Information Technology.",
    "college": "Welcome to our college!",
    "canteen": "The college canteen provides food and refreshments.",
    "sports": "Sports facilities are available for students.",
    "contact": "Please contact the college office for assistance."
}

# Save questions during the running session
history = []


def get_answer(question):
    question = question.lower().strip()

    if not question:
        return "Please enter your question."

    if len(question) > 300:
        return "Question must be under 300 characters."

    for keyword, answer in faqs.items():
        if keyword in question:
            return answer

    return "Sorry! Answer not found. Please contact the college office."


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        question = request.form.get("question", "").strip()

        answer = get_answer(question)

        if question:
            history.append({
                "question": question,
                "answer": answer
            })

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>College FAQ Helper</title>
        <style>
            body {
                font-family: Arial;
                background: #eaf2f8;
                padding: 30px;
            }

            .container {
                background: white;
                max-width: 650px;
                margin: auto;
                padding: 30px;
                border-radius: 15px;
            }

            h1 {
                text-align: center;
                color: #174a7e;
            }

            input {
                width: 95%;
                padding: 12px;
                margin-top: 15px;
            }

            button {
                padding: 12px 25px;
                background: #174a7e;
                color: white;
                border: none;
                margin-top: 15px;
                cursor: pointer;
            }

            .history {
                background: #eaf2f8;
                padding: 15px;
                margin-top: 25px;
                border-radius: 10px;
            }

            .item {
                background: white;
                padding: 12px;
                margin-top: 10px;
                border-radius: 8px;
            }
        </style>
    </head>

    <body>
        <div class="container">

            <h1>College FAQ Helper</h1>

            <p>Welcome! Ask your college-related questions.</p>

            <form method="POST">
                <input
                    type="text"
                    name="question"
                    placeholder="Enter your question..."
                    maxlength="300"
                    required
                >
                <br>
                <button type="submit">Ask Question</button>
            </form>

            <div class="history">
                <h2>Question History</h2>
                HISTORY_PLACEHOLDER
            </div>

        </div>
    </body>
    </html>
    """

    history_html = ""

    for item in history:
        history_html += (
            '<div class="item"><b>Question:</b> '
            + str(escape(item["question"]))
            + '<br><b>Answer:</b> '
            + str(escape(item["answer"]))
            + '</div>'
        )

    if not history_html:
        history_html = "<p>No questions asked yet.</p>"

    return html.replace("HISTORY_PLACEHOLDER", history_html)


if __name__ == "__main__":
    app.run(debug=True)