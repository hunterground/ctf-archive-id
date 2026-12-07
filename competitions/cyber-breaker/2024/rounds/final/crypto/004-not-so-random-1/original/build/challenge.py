from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad
import random

def chunks(lst, n):
    """Yield successive n-sized chunks from lst."""
    for i in range(0, len(lst), n):
        yield lst[i:i + n]

flag = open("flag.txt", "rb").read()
flag = list(chunks(flag, len(flag)//8))

seeds = bytearray(random.getrandbits(4) for _ in range(8))
random.seed(seeds)

key = bytearray(random.getrandbits(8) for _ in range(16))
iv = bytearray(random.getrandbits(8) for _ in range(16))
cipher = AES.new(key, AES.MODE_CBC, iv = iv)

ct_lst= []
for i in range(8):
    ct_bytes = flag[i]
    for _ in range(seeds[i]):
        ct_bytes = pad(ct_bytes, AES.block_size)
        ct_bytes = cipher.encrypt(ct_bytes)
        cipher = AES.new(key, AES.MODE_CBC, iv = iv)
    ct_lst.append(ct_bytes.hex())

print(f"ct_lst = {ct_lst}")