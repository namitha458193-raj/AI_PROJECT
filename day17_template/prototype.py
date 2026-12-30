from flask import Flask, render_template, request

app = Flask(__name__)

faqs = {
    "library": "The college library is open from 9 AM to 5 PM.",
    "exam": "Exam timetables are available on the college notice board.",
    "attendance": "Students should maintain at least 75% attendance.",
    "hostel": "Hostel facilities are available for students.",
    "bus": "College bus facilities are available on selected routes.",
    "fees": "Please contact the college office for fee details."
}


@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""

    if request.method == "POST":
        question = request.form.get("question", "").lower().strip()

        if not question:
            answer = "Please enter your question."

        elif len(question) > 300:
            answer = "Your question must be under 300 characters."

        else:
            found = False

            for keyword, response in faqs.items():
                if keyword in question:
                    answer = response
                    found = True
                    break

            if not found:
                answer = "Sorry, I don't know the answer. Please contact the college office."

    return render_template("index.html", answer=answer)


if __name__ == "__main__":
    app.run(debug=True)