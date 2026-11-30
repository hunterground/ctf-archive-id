from Crypto.Util.number import getPrime

def sieve(n):
    is_prime = [True] * (n + 1)
    is_prime[0:2] = [False, False] 

    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n + 1, i):
                is_prime[j] = False

    primes = [i for i, prime in enumerate(is_prime) if prime]
    return primes

p = sieve(int(1e6))

flag = 'COMPFEST18{Gak apa-apa, kita tulis ulang semuanya pake Rust, ya?}'
U128_MAX = 340282366920938463463374607431768211455
ct = []


for idx, c in enumerate(flag):
    p1,p2 = p[ord(c)], getPrime( 10 + int(idx ** 1.2)//4 )
    assert p2 > p1

    print(p1, p2)
                                
    ct.append(p1 * p2)

assert max(ct) < U128_MAX//2
print(ct)