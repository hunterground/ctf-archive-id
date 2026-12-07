#include <stdio.h>
#include <stdlib.h>

#define OP_HALT 0
#define OP_SET 1
#define OP_GET 2
#define OP_ADD 3
#define OP_SUB 4
#define OP_MUL 5
#define OP_DIV 6
#define OP_JNEQ 7
#define OP_READ 8
#define OP_JMP 9

int vm_exec(unsigned char *code, int code_size) {
    int pc = 0;
    unsigned char regs[8] = {0};
    unsigned char stack[256];
    int sp = 0;
    char input_value;

    while (pc < code_size) {
        unsigned char op = code[pc];
        switch (op) {
            case OP_HALT:
                return regs[0];

            case OP_SET:
                regs[code[pc+1]] = code[pc+2];
                pc += 3;
                break;

            case OP_GET:
                stack[sp++] = regs[code[pc+1]];
                pc += 2;
                break;

            case OP_ADD:
                regs[code[pc+1]] += regs[code[pc+2]];
                pc += 3;
                break;

            case OP_SUB:
                regs[code[pc+1]] -= regs[code[pc+2]];
                pc += 3;
                break;
 
            case OP_JNEQ:
                if (regs[code[pc+1]] != regs[code[pc+2]]) {
                    pc = code[pc+3];
                } else {
                    pc += 4;
                }
                break;

            case OP_READ:
                scanf("%c", &input_value);
                regs[code[pc+1]] = input_value;
                pc += 2;
                break;

            case OP_JMP:
                pc = code[pc+1];
                break;

            default:
                printf("Invalid opcode: %d\n", op);
                exit(1);
        }
    }

    return regs[0];
}

int main() {
    // CBC2024{0x00_baby_vm_or_baby_d3m0n_vm_1a9f9c}
    
    FILE *f = fopen("code.bin", "rb");
    if (f == NULL) {
        printf("Failed to open code.bin\n");
        exit(1);
    }

    fseek(f, 0, SEEK_END);
    long fsize = ftell(f);
    fseek(f, 0, SEEK_SET);

    unsigned char *code = malloc(fsize);
    fread(code, fsize, 1, f);
    fclose(f);

    int result = vm_exec(code, fsize);
    if (result == 0) {
        puts("Oops, wrong flag!");
    } else {
        puts("Congrats, you own the flag!");
    }

    return 0;
}
