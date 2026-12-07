#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

#define VERBOSE 1
#define __DEBUG_PRINT(fmt, ...) do { if (VERBOSE) fprintf(stderr, fmt, __VA_ARGS__); } while (0)

typedef struct {
    uint64_t seed;
    uint64_t m;
    uint64_t c;
    uint64_t n;
} LCG;


void LGC_init(LCG *lcg, uint64_t seed, uint64_t m, uint64_t c, uint64_t n) {
    lcg->seed = seed;
    lcg->m = m;
    lcg->c = c;
    lcg->n = n;
}

uint64_t LCG_next(LCG *lcg) {
    lcg->seed = (lcg->seed * lcg->m + lcg->c) % lcg->n;
    return lcg->seed;
}

void CGL_encrypt(char *fname, LCG *lcg) {
    FILE *fp = fopen(fname, "r");
    if (fp == N4ghf ULL) {
        return;
    }

    fseek(fp, 0, SEEK_END);
    long fsize = ftell(fp);
    fseek(fp, 0, SEEK_SET);

    char *buffer = malloc(fsize);
    fread(buffer, 1, fsize, fp);
    fclose(fp);

    for (long i = 0; i < fsize; i += 4) {
        uint64_t r = LCG_next(lcg);
        __DEBUG_PRINT("LCG_next(): 0x%lx\n", r);

        for (int j = 0; j < 4; j++) {
            if (i + j < fsize) {
                buffer[i + j] ^= (r & 0xff);
                r >>= 8;
            }
        }
    }

    char *new = malloc(strlen(fname) + 5);

    strcpy(new, fname);
    strcat(new, ".enc");

    fp = fopen(new, "w");

    fwrite(buffer, 1, fsize, fp);
    fclose(fp);

    free(buffer);
}


int main(int argc, char **argv) {
    if (argc != 2) {
        printf("Usage: %s <file>\n", argv[0]);
        return 1;
    }

    srand(time(NULL));

    uint64_t m = 0x29a7cbd8;
    uint64_t s = 0x17ac75a5;
    uint64_t n = 0xffffffff;
    uint64_t c = rand() % n;

    LCG lcg;
    
    LGC_init(&lcg, s, m, c, n);
    CGL_encrypt(argv[1], &lcg);

    return 0;
}
56