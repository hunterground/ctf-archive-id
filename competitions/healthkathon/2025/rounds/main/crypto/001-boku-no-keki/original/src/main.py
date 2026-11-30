import base64
import json
import os
import secrets
from dataclasses import dataclass
from typing import Tuple

from flask import Flask, request, make_response
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

FLAG = os.environ.get("FLAG", "CTF{FLAG}")
app = Flask(__name__)
# Stable key across worker restarts: read from APP_KEY_B64 or use a fixed default
_app_key_b64 = os.environ.get("APP_KEY_B64")
if _app_key_b64:
	padding = '=' * (-len(_app_key_b64) % 4)
	SECRET_KEY = base64.urlsafe_b64decode(_app_key_b64 + padding)
else:
	SECRET_KEY = b"3cf01c6ad337ab6de93aa5f0ac9b9a00"[:16]  # 16 bytes, deterministic for the challenge


def pkcs7_pad(data: bytes, block_size: int = 16) -> bytes:
	pad_len = block_size - (len(data) % block_size)
	return data + bytes([pad_len] * pad_len)


class PaddingError(Exception):
    pass


def pkcs7_unpad(padded: bytes, block_size: int = 16) -> bytes:
    if len(padded) == 0 or len(padded) % block_size != 0:
        raise PaddingError("Invalid padded length")
    pad_len = padded[-1]
    if pad_len == 0 or pad_len > block_size:
        raise PaddingError("Invalid pad value")
    if padded[-pad_len:] != bytes([pad_len] * pad_len):
        raise PaddingError("Bad PKCS#7 padding")
    return padded[:-pad_len]


def encrypt(plaintext: bytes) -> bytes:
	iv = os.urandom(16)
	cipher = Cipher(algorithms.AES(SECRET_KEY), modes.CBC(iv), backend=default_backend())
	encryptor = cipher.encryptor()
	ct = encryptor.update(pkcs7_pad(plaintext)) + encryptor.finalize()
	return iv + ct


def decrypt(data: bytes) -> bytes:
    if len(data) < 32 or len(data) % 16 != 0:
        raise ValueError("Invalid ciphertext length")
    iv, ct = data[:16], data[16:]
    cipher = Cipher(algorithms.AES(SECRET_KEY), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    pt_padded = decryptor.update(ct) + decryptor.finalize()
    return pkcs7_unpad(pt_padded)


def b64e(b: bytes) -> str:
	return base64.urlsafe_b64encode(b).decode().rstrip("=")


def b64d(s: str) -> bytes:
	padding = '=' * (-len(s) % 4)
	return base64.urlsafe_b64decode(s + padding)


def new_cookie_payload(is_admin: bool = False) -> str:
	obj = {"admin": is_admin}
	pt = json.dumps(obj, separators=(",", ":")).encode()
	return b64e(encrypt(pt))


def read_cookie_payload(cookie_value: str) -> Tuple[bool, dict]:
	data = b64d(cookie_value)
	pt = decrypt(data)
	obj = json.loads(pt.decode())
	return True, obj


@app.after_request
def add_security_headers(resp):
	resp.headers["X-Content-Type-Options"] = "nosniff"
	resp.headers["X-Frame-Options"] = "DENY"
	resp.headers["Cache-Control"] = "no-store"
	return resp


@app.route("/")
def index():
	resp = make_response(
"""
<h1>Boku no Keki</h1>
<p>Selamat datang di CTF BPJS dek. Silakan akses halaman /admin untuk mendapatkan flag ya dek.</p>
<p>Catatan: Hanya seorang bang admin yang boleh melihat flag ya dek!!!!!</p>
"""
	)
	if "auth" not in request.cookies:
		resp.set_cookie("auth", new_cookie_payload(False), httponly=True, samesite="Lax")
	return resp


@app.route("/admin")
def admin():
	cookie = request.cookies.get("auth")
	if not cookie:
		resp = make_response("Missing cookie. Issued a new one. Retry /admin")
		resp.set_cookie("auth", new_cookie_payload(False), httponly=True, samesite="Lax")
		return resp, 400
	try:
		valid, obj = read_cookie_payload(cookie)
	except PaddingError:
		# Padding oracle clue: return 500 on padding errors, but also issue a fresh cookie
		resp = make_response("Server error while reading cookie")
		resp.set_cookie("auth", new_cookie_payload(False), httponly=True, samesite="Lax")
		return resp, 500
	except Exception:
		resp = make_response("Invalid/expired auth cookie. Issued a new one. Retry /admin")
		resp.set_cookie("auth", new_cookie_payload(False), httponly=True, samesite="Lax")
		return resp, 400

	if isinstance(obj, dict) and obj.get("admin") is True:
		return f"<h2>Silahkan Flag nya bang adm00n</h2><p>Flag: {FLAG}</p>"

	return "GABOLEH: KAMU ADALAH SEORANG DEK!!!!!<br>MENGERTI TIDAK!!!!!!", 403


def create_app():
	return app


if __name__ == "__main__":
	app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
