import random
from Crypto.Util.number import *

class LCG:
    def __init__(self, state, a, c, m):
        self.state = state
        self.a = a
        self.c = c
        self.m = m

    def next(self):
        self.state = (self.a * self.state + self.c) % self.m
        return self.state
    
state = ## REDACTED ##
a = ## REDACTED ##
c = ## REDACTED ##
m = 2594826617
LCGs = LCG(state, a, c, m)

ct_lst = []
flag = open('flag.txt', "rb").read()
for i in range(0, len(flag), 3):
    pt = bytes_to_long(flag[i:i+3])
    ct = LCGs.next() ^ pt
    ct_lst.append(ct)

print("ct_lst =", ct_lst)
