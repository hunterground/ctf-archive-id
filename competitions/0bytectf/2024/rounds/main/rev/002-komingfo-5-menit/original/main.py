#!/usr/bin/env python

from time import time
from hashlib import md5
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from base64 import b64encode

import random


def RANSOM_NOTES():
    TEMPLATE_MESSAGE = """
        YOUR FILE HAS BEEN ENCRYPTED BY O-BIT-WARE
        SEND 69 BTC TO 0x31337

        TTD.
        OBIT
    """

    with open("o-bit-ware.txt", "w") as obitware:
        obitware.write(TEMPLATE_MESSAGE)
    obitware.close()
    return True

def generate_key(SIZE):
    char = "".join(chr(_) for _ in range(32, 128))
    return "".join(random.choice(char) for _ in range(SIZE))

def encrypt_1(IV, KEY, DATA):
    CIPHER = AES.new(KEY, AES.MODE_CBC, IV)
    PADDED_DATA = pad(DATA, AES.block_size)
    return CIPHER.encrypt(PADDED_DATA)

def encrypt_2(DATA):
    return "".join(chr(ord(x)^1) if y % 2 == 0 else chr(ord(x)^2) for y,x in enumerate(DATA)).encode()


TIME = int(time())
random.seed(TIME)

MD5_TIME = md5(str(TIME).encode()).hexdigest()
IV = bytes.fromhex(MD5_TIME)
KEY = generate_key(16).encode()

MESSAGE = open("flag.png", "rb").read()
ENCRYPT = encrypt_1(IV, KEY, MESSAGE)
ENCRYPT = encrypt_2(str(ENCRYPT))
ENCRYPT = b64encode(ENCRYPT).decode()

with open("flag.enc", "w") as flag:
    flag.write(str(ENCRYPT))
flag.close()

RANSOM_NOTES()
