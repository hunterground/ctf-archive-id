from hashlib import sha512
from pwn import pprint
from random import seed, choices, randrange, randbytes
from string import printable


def gen_flag(s):
    content = f'{s}_{sha512(s.encode()).hexdigest()}'
    return f'COMPFEST18{{{content}}}'

FLAG = gen_flag('sur3ly_y0u_gu7s_d1dn7_str1ng5_gr3p_th15_g0_5tr1ngs_ch4lls_r1gh7???_anyw4y_h3r3s_s0me_l0ng_h4sh_c0z1_kn0w_y0u_d3fin3tely_used_4_scr1p7')
print(FLAG)
def generate(x, i):
    rnd = randrange(i+1, (0x17 ^ i) + i + 10)
    temp = (choices(charset, k=rnd))
    temp[i] = x
    return ''.join(temp)

seed(0)
charset = list(filter(lambda x: x not in '\n\t\"\'\\/%` ' and 32 <= ord(x) <= 126, printable))
ct = []
f = open('array', 'w')
print('{', file=f)
for k,ch in enumerate(FLAG):
    ct.append(generate(ch, k^0x17))
    print(f'\t"{ct[k]}", ',file=f)
print('}',file=f)
