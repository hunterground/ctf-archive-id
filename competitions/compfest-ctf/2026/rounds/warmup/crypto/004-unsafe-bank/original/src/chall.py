import random
import signal
import sys
from Crypto.Util.number import bytes_to_long, getPrime
from string import ascii_letters

username = ''.join(random.choices(ascii_letters, k=4))
password = ''.join(random.choices(ascii_letters, k=4))
FLAG = "COMPFEST18{a_gentle_introduction_to_lattice_based_cryptanalysis_joseph_surin_my_goat_izin_curi_challnya_puh_tipsen}"

def verify():
    def timeout_handler(signum, frame):
        print("\nTime's up. Connection closed.")
        sys.exit(1)

    signal.signal(signal.SIGALRM, timeout_handler)
    print(f"Now, repeat the username and password to me")
    signal.alarm(5)
    try:
        username_inp = input("Username: ")
        password_inp = input("Password: ")
    finally:
        signal.alarm(0)
    
    if username_inp == username and password_inp == password:
        print(f"Here is your reward: {FLAG}")
    
def main():
    N = getPrime(256) * getPrime(256)
    e = 3
    
    m = f"The username is {username} and the password is {password}"
    ct = pow(bytes_to_long(m.encode()), e, N)

    print(f"N: {N}")
    print(f"e: {e}")
    print(f"ct: {ct}")
    
    verify()

if __name__ == "__main__":
    main()
