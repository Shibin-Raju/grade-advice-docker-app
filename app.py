from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>Student Performance Checker</h2>
    <form action="/result" method="post">
        Student Name:<br>
        <input type="text" name="name" required><br><br>

        Subject:<br>
        <input type="text" name="subject" required><br><br>

        Marks:<br>
        <input type="number" name="marks" required><br><br>

        <input type="submit" value="Check Result">
    </form>
    """

@app.route("/result", methods=["POST"])
def result():
    name = request.form.get("name")
    subject = request.form.get("subject")
    marks = request.form.get("marks")

    if not name or not subject or not marks:
        return "<h3>Please fill all the fields.</h3><a href='/'>Go Back</a>"

    marks = int(marks)

    if marks >= 90:
        advice = "Excellent performance! Keep it up."
    elif marks >= 75:
        advice = "Very good. A little more practice will make you perfect."
    elif marks >= 50:
        advice = "Average performance. Focus more on studies."
    else:
        advice = "Needs improvement. Consider extra study time."

    return f"""
    <h2>Student Result</h2>
    <p><b>Name:</b> {name}</p>
    <p><b>Subject:</b> {subject}</p>
    <p><b>Marks:</b> {marks}</p>
    <p><b>Advice:</b> {advice}</p>
    <br>
    <a href="/">Go Back</a>
    """

if __name__ == "__main__":
    app.run(debug=True, port=5001)
