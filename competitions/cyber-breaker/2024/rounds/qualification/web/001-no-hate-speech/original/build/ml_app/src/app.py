import torch
import warnings
import io
import os
from flask import (
    Flask,
    request,
    session,
)
from transformers import AutoTokenizer, pipeline

warnings.filterwarnings("ignore")
os.environ["TRANSFORMERS_CACHE"] = "/tmp/huggingface_transformers"

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")
app.config["MAX_CONTENT_LENGTH"] = 100 * 1000
MODEL = torch.load("models/model.pt")


def analyze_sentiment(user_input: str, model):
    tokenizer = AutoTokenizer.from_pretrained(
        "mdhugol/indonesia-bert-sentiment-classification"
    )

    sentiment_analysis = pipeline(
        "sentiment-analysis", model=model, tokenizer=tokenizer
    )

    label_index = {"LABEL_0": "positive", "LABEL_1": "neutral", "LABEL_2": "negative"}

    result = sentiment_analysis(user_input)
    status = label_index[result[0]["label"]]  # type: ignore
    score = result[0]["score"]  # type: ignore

    output = {"text": user_input, "label": status, "score": score * 100}

    return output


@app.route("/analyze", methods=["POST"])
def analyze():
    if "user_input" not in request.form:
        return {"message": "No input provided"}
    user_input = request.form["user_input"]
    result = analyze_sentiment(user_input, MODEL)
    return result


@app.route("/custom-analyze", methods=["POST"])
def custom_analyze():
    if "admin" not in session:
        return {"message": "Unauthorized access"}
    if "user_input" in request.form:
        user_input = request.form["user_input"]
        result = {"message:": "Model not provided"}
        if "model_file" in request.files and request.files["model_file"]:
            model_file = request.files["model_file"]
            try:
                model = torch.load(io.BytesIO(model_file.read()))
                result = analyze_sentiment(user_input, model)
            except Exception as e:
                result = {"message": "Something went wrong", "error": str(e)}
        return result
    else:
        return {"message": "No input provided"}


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)
