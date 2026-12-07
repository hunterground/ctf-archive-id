from Crypto.PublicKey import RSA
from Crypto.Util.number import bytes_to_long

key = RSA.generate(0x200 * 2)
flag = b"CBC2024{c72dc4c65f7844d98aca217d5bcb73d7}"
m = bytes_to_long(flag)

e = 3
n = key.n
c = pow(m, e, n)

print(e, n, c)
