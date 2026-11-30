from hashlib import sha256


FLAG = 'm4yb3_u_sh0u1d_n0t_d3pend_t0o_much_0n_pyth0n_d3comp1lers'

print(FLAG)
from string import ascii_letters,digits 
from random import sample, seed, randint

seed('give me your seed')
chset = ascii_letters+digits
def shf(x):
    return sample(x, k=len(x))

a = list(chset)
print('Shuffled:', ''.join(shf(a)))

lst_shits = []

for ch in FLAG:
    fucked = chset + ''.join([chr(x) for x in [randint(0,30) for _ in range(12)]])
    if ch != '_':
        stupid_str = ''.join(shf(fucked.replace(ch, '')))
        lst_shits.append(stupid_str)
    else:
        stupid_str = shf(fucked)
        lst_shits.append(''.join(stupid_str))

print(f'List shits: \n{lst_shits}')
