from pwn import *

context.arch = 'amd64'

flag = b"CBC2024{83aff36469178ee2aac7f6c2ed897eb2}"
keys = 24

enc_flag = xor(flag, keys)
 
shellcode = f'''
    lea rdi, [rip + inp]
    lea rsi, [rip + flag]
    mov rdx, {len(flag)}
    xor rax, rax

loop:
    mov al, [rdi]
    xor al, {keys}
    cmp al, [rsi]
    jne fail

    inc rdi
    inc rsi

    dec rdx
    jnz loop

success:
    mov rax, 0x2021
    ret
fail:
    mov rax, 0x2020
    ret
flag:
    .ascii "{enc_flag.decode()}"
inp:
    .ascii "AAAAAAAA"
'''

shellcode = asm(shellcode)

for c in shellcode:
    print(f"0x{c:02x}", end=", ")

