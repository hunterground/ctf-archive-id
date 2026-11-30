# encrypt_class.py
# Usage: python3 encrypt_class.py
import subprocess, hashlib, os
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

# Must match PART_A, PART_B and IV_HEX from Main.java
PART_A = b"bpjs-2025"
PART_B = b"0byte-ctf"
IV_HEX = "3a7f1342dd532ff319ae92f4820edf65"

def build_hidden_class():
    # compile HiddenValidator.java
    if not os.path.exists("HiddenValidator.class"):
        print("[*] Compiling HiddenValidator.java")
        subprocess.check_call(["javac", "HiddenValidator.java"])
    else:
        print("[*] HiddenValidator.class already exists")

def derive_key(a, b):
    h = hashlib.sha256(a + b).digest()
    return h[:16]  # AES-128

def hex_to_bytes(h):
    return bytes.fromhex(h)

def encrypt_class():
    with open("HiddenValidator.class", "rb") as f:
        cls = f.read()
    key = derive_key(PART_A, PART_B)
    iv = hex_to_bytes(IV_HEX)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    enc = cipher.encrypt(pad(cls, AES.block_size))
    with open("data.enc", "wb") as f:
        f.write(enc)
    print("[*] Wrote data.enc (encrypted HiddenValidator.class)")

if __name__ == "__main__":
    build_hidden_class()
    encrypt_class()
