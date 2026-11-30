from flask import Flask, request, jsonify
import jwt
import datetime
import os

app = Flask(__name__)

# Load keys from files in working directory
with open("private.pem", "rb") as f:
    PRIVATE_KEY = f.read()

with open("public.pem", "rb") as f:
    PUBLIC_KEY_PEM = f.read()  # serve this directly to players

_public_lines = PUBLIC_KEY_PEM.decode().splitlines()
_public_inner = "".join(_public_lines[1:-1])
PUBLIC_KEY_HMAC_SECRET = _public_inner.encode()

# Flag (replace with your real per-instance flag as appropriate)
FLAG = "BPJS{63790c7f3d1e5c249589dcb41b5abe08}"

def make_rs256_user_token(username: str):
    payload = {
        "sub": username,
        "role": "user",
        "iat": datetime.datetime.utcnow(),
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
    }
    token = jwt.encode(payload, PRIVATE_KEY, algorithm="RS256")
    # PyJWT may return bytes on some versions; ensure string
    if isinstance(token, bytes):
        token = token.decode()
    return token

@app.route("/")
def index():
    return "Halo Dek!", 200

@app.route("/login", methods=["POST"])
def login():
    data = request.json or {}
    username = data.get("username", "guest")
    token = make_rs256_user_token(username)
    return jsonify({"token": token})

@app.route("/public", methods=["GET"])
def public_key():
    return PUBLIC_KEY_PEM, 200, {"Content-Type": "application/x-pem-file"}

@app.route("/admin", methods=["GET"])
def admin_area():
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return jsonify({"error": "missing token"}), 401
    token = auth.split(None, 1)[1].strip()

    try:
        payload = jwt.decode(token, PUBLIC_KEY_HMAC_SECRET, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        return jsonify({"error": "expired token"}), 401
    except Exception as e:
        return jsonify({"error": "invalid token", "msg": str(e)}), 401

    if payload.get("role") == "admin":
        return jsonify({"flag": FLAG})
    else:
        return jsonify({"flag": "Kamu hanyalah seorang dek, hanya admin yang dapet flag ya dek!", "payload": payload}), 403

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5005"))
    app.run(host="0.0.0.0", port=port)
