from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from Crypto.Util.Padding import unpad

flag = b"CBC2024{ffb9cf6dd314aa917466cd9ddfcf035c}"
keys = b"V2uw4H6JPcKSPirA"
iv = b"WQxYmPfKnQPOZTnY"


def encrypt(data):
    cipher = AES.new(keys, AES.MODE_CBC, iv)
    return cipher.encrypt(pad(data, AES.block_size))

def decrypt(data):
    cipher = AES.new(keys, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(data), AES.block_size)

def main():
    enc = encrypt(flag)

    for i in keys:
        print(hex(i), end=", ")
    print()


    for i in iv:
        print(hex(i), end=", ")
    print()

    for i in enc:
        print(hex(i), end=", ")
    print()

    dec = decrypt(enc)
    print(dec)


if __name__ == "__main__":
    main()

