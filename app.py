
from flask import Flask, render_template, request, session, redirect
from datetime import datetime
import os
import json

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key")

ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "12345")
FILE = "javoblar.json"

def get_answers():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/question")
def question():
    return render_template("question.html")

@app.route("/wish")
def wish():
    return render_template("wish.html")

@app.route("/save", methods=["POST"])
def save():
    wish_text = request.form.get("wish", "").strip()
    if not wish_text:
        return "Илтимос, совға номини ёзинг."

    answers = get_answers()
    answers.append({
        "wish": wish_text,
        "date": datetime.now().strftime("%d.%m.%Y %H:%M")
    })

    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(answers, f, ensure_ascii=False, indent=2)

    return render_template("thankyou.html")

@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASSWORD:
            session["admin"] = True
            return redirect("/answers")
        return "Пароль нотўғри. Орқага қайтинг."

    return """
    <meta charset="UTF-8">
    <form method="POST">
    <h1>АДМИН КИРИШ</h1>
    <input type="password" name="password" placeholder="Паролни киритинг">
    <button type="submit">КИРИШ</button>
    </form>
    """

@app.route("/answers")
def answers():
    if not session.get("admin"):
        return redirect("/admin")

    data = get_answers()
    html = "<meta charset='UTF-8'><h1>БУВИМНИНГ ЖАВОБЛАРИ</h1>"
    for item in data:
        html += f"<p>{item['wish']} — {item['date']}</p><hr>"
    return html

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/admin")

