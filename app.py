
from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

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

    with open("javoblar.txt", "a", encoding="utf-8") as file:
        file.write(
            f"Бувимнинг совға истаги: {wish_text}\n"
            f"Сана: {datetime.now()}\n"
            "-------------------------\n"
        )

    return render_template("thankyou.html")

if __name__ == "__main__":
    app.run()
