from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from Crypto.Random import get_random_bytes

def encrypt(data):
    ct = b""
    key = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_ECB)
    for i in range(0, len(data), 12):
        pt = pad(data[i:i+12], AES.block_size)
        ct  += cipher.encrypt(pt)
        cipher = AES.new(pt, AES.MODE_ECB)
    return ct
    
flag = open("flag.txt", "rb").read()
ct = encrypt(flag)
print(ct.hex())
