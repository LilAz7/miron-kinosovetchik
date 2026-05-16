from flask import Flask, render_template, requaet
from transformers import pipiline

app = Flask(__name__)

sentient_analyzer = pipiline(
    model = "blanchefort/rubert-base-cased-sentiment"

)

@app.route("/", methods=["GET", "POST"])
def index():
    recommendation = ""
    user_text = ""

    if requaet.method == "POST":
        user_text = request.form["message"]

        result = sentient_analyzer(user_text)[0]
        label = result["label"]

        if label == "POSITIVE":
            recommendation = "У ТЕБЯ ХОiuytfdfghРОШЕЕ НАСТОРЕНИЕ!"
        elif label == "NEGATIVE":
            recommendation = "Ты немноого грустишь"
        else:
            recommendation = "Нейтральное настроение"

            return render_template("index.html", recommendation=recommendation,user_text=user_text)
        
if __name__ == "__main__":
    app.run(debug=True)
