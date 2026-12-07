from Crypto.Util.number import bytes_to_long, long_to_bytes
from base64 import b64encode
import numpy as np

def chunks(lst, n):
    """Yield successive n-sized chunks from lst."""
    for i in range(0, len(lst), n):
        yield lst[i:i + n]

def encrypt(message):
    s = list(chunks(message, len(message)//3))
    s = [bytes_to_long(x) for x in s]
    p = np.bitwise_xor(s[1], s[2])
    q = np.bitwise_and(s[1], s[2])
    r = np.bitwise_and(s[1], np.bitwise_not(s[2]))
    c1 = long_to_bytes(np.bitwise_xor(s[0], p))
    c2 = long_to_bytes(np.bitwise_xor(s[0], q))
    c3 = long_to_bytes(np.bitwise_xor(s[0], r))
    return b64encode(c1 + c2 + c3)

flag = open("flag.txt", "rb").read()
cipher = encrypt(flag)
print(f'cipher = {cipher}')