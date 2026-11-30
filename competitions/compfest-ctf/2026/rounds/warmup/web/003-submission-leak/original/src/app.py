import os
from functools import wraps

from flask import Flask, jsonify, redirect, render_template, request, session, url_for


app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "development-only-secret")

FLAG = os.environ.get(
    "FLAG",
    "COMPFEST18{authorization_checks_belong_on_every_object_8f1c2a9d70}",
)

USERS = {
    "player": {
        "password": "training123",
        "display_name": "Hacker Class Participant",
    },
    "administrator": {
        "password": os.environ.get("ADMIN_PASSWORD", "not-used-by-participants"),
        "display_name": "Lead Reviewer",
    },
}

SUBMISSIONS = {
    1842: {
        "id": 1842,
        "owner": "player",
        "title": "HTTP Request Notes",
        "content": "I documented the request and response flow.",
        "status": "reviewed",
        "reviewer_note": "Good start. Keep testing authorization boundaries.",
    },
    1337: {
        "id": 1337,
        "owner": "administrator",
        "title": "Internal Reviewer Checklist",
        "content": "This submission is restricted to the review team.",
        "status": "internal",
        "reviewer_note": FLAG,
    },
}

ACTIVITY = [
    {
        "message": "Submission 1842 was reviewed.",
        "submission_id": 1842,
        "visibility": "participant",
    },
    {
        "message": "Submission 1337 was updated by the lead reviewer.",
        "submission_id": 1337,
        "visibility": "review-team",
    },
]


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
            return redirect(url_for("dashboard"))
        error = "Invalid username or password."
    return render_template("login.html", error=error)


@app.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.get("/")
def index():
    if "username" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.get("/dashboard")
@login_required
def dashboard():
    username = session["username"]
    own_submissions = [
        submission
        for submission in SUBMISSIONS.values()
        if submission["owner"] == username
    ]
    return render_template(
        "dashboard.html",
        display_name=USERS[username]["display_name"],
        submissions=own_submissions,
    )


@app.get("/api/activity")
@login_required
def activity():
    return jsonify(ACTIVITY)


@app.get("/api/submissions/<int:submission_id>")
@login_required
def submission_detail(submission_id):
    submission = SUBMISSIONS.get(submission_id)
    if submission is None:
        return jsonify({"error": "Submission not found."}), 404

    # The endpoint verifies authentication but not object ownership.
    return jsonify(submission)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
