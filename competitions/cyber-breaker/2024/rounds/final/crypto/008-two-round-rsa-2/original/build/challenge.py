from Crypto.Util.number import *
import random 

def gen_key_1():
    p = getPrime(512)
    q = getPrime(512)
    e = getPrime(64)
    d = inverse(e, (p-1)*(q-1))
    n = p * q
    return e, d, n
    
def gen_key_2():
    while True:
        a = random.randint(10 ** 6, 10 ** 7)
        b = random.randint(10 ** 6, 10 ** 7)
        p = 2 * a * b + 1
        q = a ** 2 + b ** 2
        if isPrime(p) and isPrime(q):
            break
    e = 65537
    d = inverse(e, (p-1)*(q-1))
    n = p * q
    return e, d, n

flag = open("flag.txt", "rb").read()
m = bytes_to_long(flag)

e1, d1, n1 = gen_key_1()
c1 = pow(m, d1, n1)

e2, d2, n2 = gen_key_2()
c2 = pow(e1, e2, n2)

print("n1 = ", n1)
print("c1 = ", c1)
print("n2 = ", n2)
print("e2 = ", e2)
print("c2 = ", c2)