#include <stdio.h>
#include <sys/mman.h>
#include <sys/ptrace.h>
#include <stdlib.h>
#include <string.h>

char flag[] = {
    0x2, 0x7a, 0x71, 0x74, 0x2, 0x1f, 0xd, 0x43, 0x4, 0x70, 0x20, 0x1e, 0x77, 0x71, 0x4, 0x6, 0x74, 0x1d, 0x76, 0x8, 0x27, 0x76, 0x6, 0x79, 0xe, 0xb, 0x76, 0x4, 0x4e, 0xd, 0x5e, 0x0, 0x27, 0x75, 0x18, 0x24, 0x75, 0x4, 0x54, 0x24, 0x50
};

int validate_serial_key(char *keys) {
    if ((keys[5] != '-') || (keys[11] != '-') || (keys[17] != '-'))
        return -1;

    if (keys[13] + keys[19] - keys[14] + keys[12] + keys[22] != 189)
        return -1;

    if (keys[8] + keys[2] - keys[16] + keys[16] + keys[20] != 169)
        return -1;

    if (keys[19] - keys[6] - keys[21] - keys[19] - keys[20] != -196)
        return -1;

    if (keys[14] + keys[19] - keys[6] - keys[20] + keys[14] != 23)
        return -1;

    if (keys[9] - keys[6] - keys[15] - keys[20] - keys[22] != -159)
        return -1;

    if (keys[2] - keys[8] - keys[19] + keys[12] - keys[3] != -49)
        return -1;

    if (keys[13] - keys[18] + keys[12] + keys[4] - keys[14] != 75)
        return -1;

    if (keys[19] + keys[1] - keys[15] - keys[3] - keys[15] != -61)
        return -1;

    if (keys[14] - keys[21] + keys[21] + keys[6] - keys[15] != 59)
        return -1;

    if (keys[7] - keys[12] + keys[21] - keys[18] + keys[9] != 56)
        return -1;

    if (keys[20] - keys[21] + keys[13] - keys[21] + keys[9] != 64)
        return -1;

    if (keys[3] - keys[14] + keys[18] + keys[0] - keys[8] != 100)
        return -1;

    if (keys[9] - keys[7] - keys[13] + keys[2] + keys[0] != 54)
        return -1;

    if (keys[16] + keys[20] - keys[15] - keys[18] - keys[13] != -49)
        return -1;

    if (keys[7] + keys[13] - keys[2] + keys[22] + keys[3] != 196)
        return -1;

    if (keys[8] + keys[18] + keys[15] - keys[8] + keys[18] != 178)
        return -1;

    if (keys[8] - keys[4] + keys[16] - keys[22] - keys[12] != -55)
        return -1;

    if (keys[3] - keys[7] + keys[9] + keys[1] + keys[4] != 185)
        return -1;

    if (keys[16] - keys[12] + keys[3] + keys[2] - keys[7] != 59)
        return -1;

    if (keys[1] + keys[10] + keys[6] + keys[10] + keys[9] != 314)
        return -1;

    return 0;
}

char strxor(char *str, char *key, int len) {
    for (int i = 0; i < len; i++) {
        str[i] ^= key[i % strlen(key)];
    }
}
 
int main() {
    // A82F2-982AD-FF20A-A1EF2
    char keys[23] = {0};

    printf("Enter serial key to activate the software: ");
    scanf("%23s", keys);

    if (validate_serial_key(keys) == 0) {
        strxor(flag, keys, sizeof(flag));

        printf("Software activated successfully!\n");
        printf("Flag: %s\n", flag);

    } else {
        printf("Invalid serial key!\n");
    }
}
