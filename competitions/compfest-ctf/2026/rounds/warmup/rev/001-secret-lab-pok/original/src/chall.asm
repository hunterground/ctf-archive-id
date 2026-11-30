.global _start
.intel_syntax noprefix
.section .text

_start:
    xor rcx, rcx

one: # JU7UR_P30KR
    lea rax, byte ptr [x + rcx]
    mov bl, [rax]
    xor bl, 0x69
    add bl, 0xe7 # 0xe7 = twos comp of 25
    xor rdx, rdx

s1:
    inc bl
    inc rdx
    cmp rdx, 25
    jnz s1
    xor bl, 0x96
    mov byte ptr [z + rcx], bl
    inc rcx
    cmp rcx, 11
    jnz one
    lea rax, [x + rcx]

two: # 4_!S
    mov bx, [rax]
    add bx, 190
    xor bx, 0x42
    shr bx, 4
    xor bl, 4
    shr bx, 4
    mov byte ptr [z + rcx], bl
    add rax, 2
    inc rcx
    cmp rcx, 15
    jnz two
    and rdx, 0
    mov dx, 0xfe
    shl dl, 8
    xor dx, 0xfe
    shl dx, 8
    or dx, 0xbf
    xor dx, 64

three: # _FUN_bU7
    mov bx, [rax]
    and bx, dx

    # swap location bc big endian
    push rax
    mov al, bl
    shl ax, 8
    shr bx, 8
    add bx, ax
    shr bx, 1

    # swap back
    xor rax, rax
    mov al, bl
    shl ax, 8
    shr bx, 8
    add bx, ax
    pop rax

    mov word ptr [z + rcx], bx
    add rax, 2
    add rcx, 2
    cmp rcx, 23
    jnz three

four: # _N07_tH3_
    mov ebx, [rax]
    not ebx
    shl ebx, 2
    inc bl
    shl ebx, 2
    inc bl
    shl ebx, 3
    add bl, 7
    shl ebx, 1
    inc bl
    mov dword ptr [z + rcx], ebx
    add rax, 4
    add rcx, 4
    mov bl, 95
    mov byte ptr [z + rcx], bl
    inc rcx
    mov ebx, [rax]
    not ebx
    shl ebx, 4
    inc bl
    xor bl, 6
    shl ebx, 2
    inc bl
    shl ebx, 2
    mov dword ptr [z + rcx], ebx
    add rax, 4
    add rcx, 4

five: # eX4M_7hO
    mov rbx, [rax]
    shr rbx, 1
    push rax
    xor rax, rax
    xor rdx, rdx

s2:
    shr rbx, 1
    rcl rax, 1
    test rbx, rbx
    jnz s2
    mov rbx, rax
    mov qword ptr [z + rcx], rbx
    jmp b

b: # debug print
    mov rax, 1
    mov rdi, 1
    lea rsi, [z]
    mov rdx, 40
    syscall
    mov rdi, 0

exit:
    mov rax, 60
    syscall

.section .data
    z: .space 40
    x: .byte 0xb5, 0xaa, 0xc8, 0xaa, 0xad, 0xa0, 0xaf, 0xcc, 0xcf, 0xb4, 0xad
       .quad 5962238958690513854
       .quad 8046461106730470846
       .quad 18419947566587760561
       .quad 11968928106916091634