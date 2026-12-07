from Crypto.Util.number import getPrime, isPrime, inverse, bytes_to_long


def gen_key():
    while True:
        p = getPrime(0x200)
        if isPrime(p + 0x20):
            break

    q = p + 0x20
    return p, q, p * q


e = 0x10001
p, q, n = gen_key()
flag = b"CBC2024{1a4608f0a72b4f698fb05725480c3657}"
m = bytes_to_long(flag)

c = pow(m, e, n)
print(e, n, c)
