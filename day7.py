from flask import Flask, request, render_template_string

app = Flask(__name__)

def get_answer(option):
    if option == "library":
        return "The library is open 8:30 am to 6:00 pm, Monday to Saturday."
    elif option == "bus":
        return "Apply for a bus pass at the transport office."
    elif option == "fees":
        return "Pay fees at the accounts office before the last date."
    elif option == "exam":
        return "Exam timetable is available on the notice board and website."
    elif option == "hostel":
        return "Hostel application is available at the hostel office."
    elif option == "placement":
        return "Placement cell is in Room No. 5, Main Block. Contact placement officer."
    elif option == "canteen":
        return "Canteen is open 8:00 am to 5:00 pm. Lunch time 12:30 to 1:30."
    elif option == "principal":
        return "Principal office is on 2nd floor, Admin Block. Timing 10 am to 4 pm."
    else:
        return "Please select any one option."

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>College FAQ Helper</title>
    <style>
        body { font-family: Arial; background: #eef2ff; text-align: center; }
        .box { background: white; width: 550px; margin: 30px auto; padding: 25px; border-radius: 15px; box-shadow: 0 0 10px gray; }
        button { padding: 12px 20px; margin: 6px; font-size: 16px; background: #4a6cf7; color: white; border: none; border-radius: 8px; cursor: pointer; }
        button:hover { background: #2f4bd0; }
        .answer { background: #d9ffe0; padding: 15px; border-radius: 8px; margin-top: 20px; font-size: 18px; }
        .question { color: #333; }
    </style>
</head>
<body>
    <div class="box">
        <h1>🎓 College FAQ Helper</h1>
        <p>Select any one option:</p>

        <form method="POST">
            <button name="option" value="library">📚 Library</button>
            <button name="option" value="bus">🚌 Bus Pass</button>
            <button name="option" value="fees">💰 Fees</button>
            <button name="option" value="exam">📝 Exam</button>
            <button name="option" value="hostel">🏠 Hostel</button>
            <button name="option" value="placement">💼 Placement</button>
            <button name="option" value="canteen">🍔 Canteen</button>
            <button name="option" value="principal">👨‍💼 Principal</button>
        </form>

        {% if answer %}
        <div class="answer">
            <p class="question"><b>You selected: {{ selected }}</b></p>
            <p><b>Bot:</b> {{ answer }}</p>
        </div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    answer = None
    selected = None
    if request.method == "POST":
        selected = request.form["option"]
        answer = get_answer(selected)
    return render_template_string(HTML_PAGE, answer=answer, selected=selected)

if __name__ == "__main__":
    app.run(debug=True)