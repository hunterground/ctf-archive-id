import base64
import os
from itertools import cycle

def _4cr(key, data):
    S = list(range(256))
    j = 0
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]

    i = j = 0
    keystream = []
    for byte in data:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        keystream.append(S[(S[i] + S[j]) % 256])

    return bytes([c ^ k for c, k in zip(data, cycle(keystream))])

def __4cr(key, plaintext):
    return _4cr([ord(c) for c in key], plaintext)

key = os.urandom(32).decode('latin1')

the_missing_text = [
    b"Sometimes, what you have been tirelessly searching for, ",
    b"that elusive and significant thing, is right in front of",
    b" you. It might be something important that holds the key",
    b" to a breakthrough, a solution, or even a sense of peace",
    b". Often, the very thing you are looking for is here, clo",
    b"ser than you think, waiting to be recognized and appreci",
    b"ated. Your flag is: 0byteCTF{Lif3_1s_n0t_L1k3_RC4__Y0u_M",
    b"u5t_b3_Str0n6_4nd_5tr0ng3r} In lifes journey, there are ",
    b"moments when you realize that the very thing you've been",
    b" seeking, something important that feels essential to yo",
    b"ur growth or happiness, is already within your reach. It",
    b" may not have been obvious at first, but what you are lo",
    b"oking for is here, quietly waiting for you to discover i",
    b"ts value. Sometimes, it takes a change in perspective to",
    b" see that what you need has been with you all along.    "
]

for text in the_missing_text:
    ciphertext = base64.b64encode(__4cr(key, text)).decode('utf-8')
    print(ciphertext)
