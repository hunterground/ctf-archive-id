#!/usr/bin/python3

from pwn import xor
import random

FLAG = b"CBC2024{61d317665079b0486906c4f2f15b36de}"
KEYS = b"A82F2-982AD-FF20A-A1EF2"
OPS  = ['+', '-']

MAX_OPERATIONS = 5

encs = xor(FLAG, KEYS)

for i in range(len(encs)):
    print(f"0x{encs[i]:x}", end=", ")
print()

visited = {i: False for i in range(len(KEYS))}
countes = {i: 0 for i in range(len(KEYS))}
indexes = list(range(len(KEYS)))

for i in range(len(KEYS)):
    if KEYS[i] == ord('-'):
        print(i)
        visited[i] = True

while not all(visited.values()):
    gen, ops, n = "", "", 0

    while n < 5:
        op  = random.choice(OPS)
        idx = random.choice(indexes)

        if KEYS[idx] == ord('-'):
            continue
        
        gen += f"{KEYS[idx]} {op} "
        ops += f"keys[{idx}] {op} "

        if countes[idx] == MAX_OPERATIONS:
            indexes.remove(idx)

        visited[idx] = True
        countes[idx] += 1
        n += 1
    
    print(ops[:-3], "=", eval(gen[:-3]))
    
        