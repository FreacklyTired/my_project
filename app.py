from flask import Flask, render_template, request, redirect, url_for, session
import json

app = Flask(__name__)
app.secret_key = "secret_key_for_games_quiz"

def load_questions():
    with open("data.json", "r", encoding="utf-8") as f:
        return json.load(f)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/app", methods=["GET", "POST"])
def quiz():
    questions = load_questions()

    if "current" not in session:
        session["current"] = 0
        session["score"] = 0
        session["answered"] = 0

    if request.method == "POST":
        selected = request.form.get("answer")

        if selected is None or selected == "":
            current = session["current"]
            return render_template("app.html", question=questions[current], error="Выберите вариант ответа!", score=session["score"])

        current = session["current"]
        correct_index = questions[current]["correct"]

        if int(selected) == correct_index:
            session["score"] += 1

        session["current"] += 1
        session["answered"] += 1

        if session["current"] >= len(questions):
            return redirect(url_for("progress"))

        return redirect(url_for("quiz"))

    current = session["current"]
    if current >= len(questions):
        return redirect(url_for("progress"))

    return render_template("app.html", question=questions[current], score=session["score"])

@app.route("/progress")
def progress():
    questions = load_questions()
    score = session.get("score", 0)
    total = len(questions)
    return render_template("progress.html", score=score, total=total)

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
    
