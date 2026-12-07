from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import secrets

def chunks(lst, n):
    """Yield successive n-sized chunks from lst."""
    for i in range(0, len(lst), n):
        yield lst[i:i + n]

flag = ## REDACTED ##
flag = list(chunks(flag, len(flag)//16))
key = bytes(secrets.choice(range(1, 17)) for _ in range(16))

cipher = AES.new(key, AES.MODE_ECB)
for i, k in enumerate(key):
    pt_bytes = pad(flag[i], AES.block_size)
    for _ in range(k << 20):
        ct_bytes = cipher.encrypt(pt_bytes)
    ct = ct_bytes.hex()

    filename = f'{i}.txt'
    with open(filename, 'w') as f:
        f.write(ct)
        f.close()

print(f"hint_key = {key[:5]}")

