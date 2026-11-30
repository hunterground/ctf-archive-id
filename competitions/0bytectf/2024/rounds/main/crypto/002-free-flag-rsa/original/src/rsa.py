#!/usr/bin/env python3

from Crypto.Util.number import getPrime, bytes_to_long

flags = '0byteCTF{Congratz!___Th3_M0st_B4s1c_RSA_1s_s0_34sy_Right?}'
chunk_size = 4

p = getPrime(32)
q = getPrime(32)

def BasicRSAChall():
	e = 65537
	n = int(p * q)
	print(" ################################################# ")
	print(" ##### Free Flag! (for those who learn math) ##### ")
	print(" ################################################# ")
	print(" [?] n:", str(n))
	print(" [?] e:", str(e))
	count = 0
	for i in range(0, len(flags), chunk_size):
		count += 1
		flag_chunked = flags[i:i+chunk_size]
		secret = bytes_to_long(flag_chunked.encode())
		if secret >= n:
			raise ValueError("Message is too large for the given RSA modulus.")
		encrypted = pow(secret, e, n)
		print(" [!] flag-0x%i:" % count, str(encrypted))

def main():
	BasicRSAChall()
	exit()

if __name__ == "__main__":
	main()
