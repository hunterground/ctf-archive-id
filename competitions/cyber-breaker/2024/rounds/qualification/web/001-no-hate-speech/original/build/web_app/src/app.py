import requests
import os
from flask import Flask, render_template, render_template_string, request

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")


def evil_char(data):
    blacklist = ["_", "]", "[", ">", "<", "{{", "}}", ".", "$"]
    for i in blacklist:
        if i in data:
            return True


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/check", methods=["POST"])
def is_this_hate_speech():
    sentence = request.form["sentence"]
    if evil_char(sentence):
        return render_template("evil.html")
    response = requests.post(
        "http://ml_app:5000/analyze", data={"user_input": sentence}
    )
    result = response.json()
    print(result)
    html = f"""
        Sentence: {result['text']}<br>
        Label: {result['label']}<br>
        Score: {result['score']}<br>
        """
    result = render_template_string(html)
    return render_template("result.html", result=result)


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5001)
