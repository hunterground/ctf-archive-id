# vm operations:
# 0: halt
# 1: set register
# 2: get register
# 3: add
# 4: sub
# 5: mul
# 6: div
# 7: mod
# 8: push
# 9: pop
# 10: eq

OP_HALT = 0
OP_SET = 1
OP_GET = 2
OP_ADD = 3
OP_SUB = 4
OP_MUL = 5
OP_DIV = 6
OP_JNEQ = 7
OP_READ = 8
OP_JMP = 9

flag = b'CBC2024{0x00_baby_vm_or_baby_d3m0n_vm_1a9f9c}'

import random


code = [
    OP_JMP, 6,

    OP_SET, 0, -1,
    OP_HALT
]

ops = ['+', '-']

for f in flag:
    op  = random.choice(ops)
    if op == '-':
        val = random.randint(1, f)
    else:
        val = random.randint(1, 0xff - f)

    correct = eval(f'{f} {op} {val}')

    code += [
        OP_READ, 0,
        OP_SET,  1, val,
        OP_ADD if op == '+' else OP_SUB, 0, 1,
        OP_SET, 1, correct,
        OP_JNEQ, 0, 1, 2,
    ]

code += [
    OP_SET, 0, 1,
    OP_HALT,
]

def vm_exec(code):
    pc = 0
    regs = [0] * 8
    stack = []
    while True:
        op = code[pc]
        if op == OP_HALT:
            break
        elif op == OP_SET:
            regs[code[pc+1]] = code[pc+2]
            pc += 3
        elif op == OP_GET:
            stack.append(regs[code[pc+1]])
            pc += 2
        elif op == OP_ADD:
            regs[code[pc+1]] += regs[code[pc+2]]
            pc += 3
        elif op == OP_SUB:
            regs[code[pc+1]] -= regs[code[pc+2]]
            pc += 3
        elif op == OP_MUL:
            regs[code[pc+1]] *= regs[code[pc+2]]
            pc += 3
        elif op == OP_DIV:
            regs[code[pc+1]] /= regs[code[pc+2]]
            pc += 3
        elif op == OP_JMP:
            pc = code[pc+1]
        elif op == OP_JNEQ:
            if regs[code[pc+1]] != regs[code[pc+2]]:
                pc = code[pc+3]
            else:
                pc += 4
        elif op == OP_READ:
            regs[code[pc+1]] = int(input())
            pc += 2
        else:
            raise Exception('invalid opcode')

    print(f'{regs=}, {stack=}')
    return regs[0]

def main():
    # print(vm_exec(code))
    print(code)

if __name__ == '__main__':
    main()
