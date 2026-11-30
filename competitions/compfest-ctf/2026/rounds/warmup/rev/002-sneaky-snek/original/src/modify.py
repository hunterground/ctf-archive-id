import marshal
import dis
import types
import time
import struct
from opcode import opmap
from os import system
import importlib.util

system('python -m py_compile source.py')

pyc_in = "__pycache__/source.cpython-313.pyc"
pyc_out = "out.pyc"

# Read .pyc file and extract code object
with open(pyc_in, "rb") as f:
    header = f.read(16)  # 4 bytes magic, 4 bytes bitfield, 8 bytes timestamp/hash
    code = marshal.load(f)

# Optional: disassemble original
print("== Before patching ==")
dis.dis(code)

# Define opcodes (wrapped for readability)
class Op:
    def __getattribute__(self, x):
        return opmap[x]

o = Op()

# Patch function
def patch_code(code, off, patch):
    orig = code.co_code
    return orig[:off] + patch + orig[off:]

# Rebuild CodeType for Python 3.7
from hashlib import sha512
# patched_names = tuple( '(' + str(int.from_bytes(sha512(x.encode()).digest(), byteorder='big') * 9)  + ').to_bytes() + ' + x + f' + b"{sha512(x.encode()).hexdigest()}"' if x not in __builtins__.__dict__ and x != 'sha256' and x != 'hexdigest' and x != 'hashlib'  and x != 'replace' and x != 'encode' else x for x in code.co_names)

import random

def byte_range(first, last):
    return list(range(first, last+1))

first_values = byte_range(0x00, 0x7F) + byte_range(0xC2, 0xF4)
trailing_values = byte_range(0x80, 0xBF)

def random_utf8():
    first = random.choice(first_values)
    if first <= 0x7F:
        return bytes([first])
    elif first <= 0xDF:
        return bytes([first, random.choice(trailing_values)])
    elif first == 0xE0:
        return bytes([first, random.choice(byte_range(0xA0, 0xBF)), random.choice(trailing_values)])
    elif first == 0xED:
        return bytes([first, random.choice(byte_range(0x80, 0x9F)), random.choice(trailing_values)])
    elif first <= 0xEF:
        return bytes([first, random.choice(trailing_values), random.choice(trailing_values)])
    elif first == 0xF0:
        return bytes([first, random.choice(byte_range(0x90, 0xBF)), random.choice(trailing_values), random.choice(trailing_values)])
    elif first <= 0xF3:
        return bytes([first, random.choice(trailing_values), random.choice(trailing_values), random.choice(trailing_values)])
    elif first == 0xF4:
        return bytes([first, random.choice(byte_range(0x80, 0x8F)), random.choice(trailing_values), random.choice(trailing_values)])

def random_utf8_seq(l):
    return b''.join(random_utf8() for _ in range(l))
patched_names = list(code.co_names)
print(code.co_cellvars)
print(patched_names)
a = 'COMPFEST18{{{flag}_{__import__("hashlib").sha256(flag.encode()).hexdigest()[:16]}}}'

from secrets import token_bytes

patched_names[patched_names.index('tk')] = random_utf8_seq(100).decode()
patched_names[patched_names.index('check')] = random_utf8_seq(100).decode()
patched_names[patched_names.index('label')] = random_utf8_seq(100).decode()
patched_names[patched_names.index('submit_button')] = random_utf8_seq(100).decode()

patched_names = tuple(patched_names)
print(patched_names)
patched_code = types.CodeType(
    code.co_argcount,
    code.co_posonlyargcount,
    code.co_kwonlyargcount,
    code.co_nlocals,
    code.co_stacksize,
    code.co_flags,
    code.co_code,
    code.co_consts,
    patched_names,            
    code.co_varnames,
    code.co_filename,
    code.co_name,
    code.co_qualname,
    code.co_firstlineno,
    code.co_linetable,
    code.co_exceptiontable,
    code.co_freevars,
    code.co_cellvars
)

# Optional: disassemble patched
print("\n== After patching ==")
# dis.dis(patched_code)

# Rebuild .pyc header
def build_pyc_header():
    magic = importlib.util.MAGIC_NUMBER 
    bitfield = b'\x00\x00\x00\x00'
    timestamp = struct.pack('Q', int(time.time()))
    return magic + bitfield + timestamp

# Save patched code to new .pyc file
with open(pyc_out, "wb") as f:
    f.write(build_pyc_header())
    shit_code = marshal.dumps(patched_code)
    f.write(shit_code)

print(f"\n✅ Patched .pyc written to {pyc_out}")
