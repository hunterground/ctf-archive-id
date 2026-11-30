import os
import secrets
from functools import wraps
from threading import Lock

from flask import Flask, jsonify, redirect, render_template, request, session, url_for


app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "development-only-secret")

FLAG = os.environ.get(
    "FLAG",
    "COMPFEST18{the_server_sets_the_price_31b6e0c4fa}",
)

USERS = {
    "player": {
        "password": "training123",
        "display_name": "Hacker Class Participant",
        "balance": 100,
    }
}

PRODUCTS = {
    1: {
        "id": 1,
        "name": "Sticker Pack",
        "description": "Five waterproof Hacker Class stickers.",
        "price": 25,
        "restricted": False,
    },
    2: {
        "id": 2,
        "name": "Pocket Notebook",
        "description": "A compact notebook for request and response notes.",
        "price": 50,
        "restricted": False,
    },
    9: {
        "id": 9,
        "name": "Collector Pin",
        "description": "A limited pin reserved for dedicated collectors.",
        "price": 1000,
        "restricted": True,
    },
}

PURCHASES = {}
PURCHASE_LOCK = Lock()


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "username" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)

    return wrapped


@app.get("/health")
def health():
    return {"status": "ok"}


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        user = USERS.get(username)
        if user and user["password"] == password:
            session.clear()
            session["username"] = username
            return redirect(url_for("store"))
        error = "Invalid username or password."
    return render_template("login.html", error=error)


@app.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.get("/")
def index():
    if "username" in session:
        return redirect(url_for("store"))
    return redirect(url_for("login"))


@app.get("/store")
@login_required
def store():
    username = session["username"]
    return render_template(
        "store.html",
        products=PRODUCTS.values(),
        display_name=USERS[username]["display_name"],
        balance=USERS[username]["balance"],
    )


@app.post("/api/quote")
@login_required
def quote():
    data = request.get_json(silent=True) or {}
    try:
        product_id = int(data.get("product_id"))
        quantity = int(data.get("quantity", 1))
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid product or quantity."}), 400

    product = PRODUCTS.get(product_id)
    if product is None or quantity < 1 or quantity > 5:
        return jsonify({"error": "Invalid product or quantity."}), 400

    return jsonify(
        {
            "product_id": product_id,
            "product_name": product["name"],
            "quantity": quantity,
            "unit_price": product["price"],
            "total": product["price"] * quantity,
        }
    )


@app.post("/api/checkout")
@login_required
def checkout():
    data = request.get_json(silent=True) or {}
    try:
        product_id = int(data.get("product_id"))
        quantity = int(data.get("quantity", 1))
        unit_price = int(data.get("unit_price"))
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid checkout request."}), 400

    product = PRODUCTS.get(product_id)
    if product is None or quantity < 1 or quantity > 5 or unit_price < 1:
        return jsonify({"error": "Invalid checkout request."}), 400

    username = session["username"]
    total = unit_price * quantity

    with PURCHASE_LOCK:
        if total > USERS[username]["balance"]:
            return jsonify({"error": "Insufficient balance."}), 400

        USERS[username]["balance"] -= total
        receipt_id = secrets.token_hex(8)
        PURCHASES[receipt_id] = {
            "id": receipt_id,
            "owner": username,
            "product_id": product_id,
            "product_name": product["name"],
            "quantity": quantity,
            "charged_unit_price": unit_price,
            "charged_total": total,
        }

    return jsonify(
        {
            "status": "completed",
            "receipt_url": url_for("receipt", receipt_id=receipt_id),
        }
    )


@app.get("/receipt/<receipt_id>")
@login_required
def receipt(receipt_id):
    purchase = PURCHASES.get(receipt_id)
    if purchase is None or purchase["owner"] != session["username"]:
        return "Receipt not found.", 404

    reward = FLAG if purchase["product_id"] == 9 else None
    return render_template("receipt.html", purchase=purchase, reward=reward)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
