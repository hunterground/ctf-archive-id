from Crypto.Util.number import *

flag = open("flag.txt", "rb").read()
binFlag = "".join([bin(i)[2:].rjust(8, "0") for i in flag])

p = getPrime(64)
c_list = []
for b in binFlag:
    e = getPrime(32)
    res = pow(e, 2, p)
    if b == "1":
        c_list.append(res)
    else:
        c_list.append(-res % p)

print("p =", p)
print("c_list =", c_list)