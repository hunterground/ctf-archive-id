// polycheck.c
// Build: gcc -O2 -s -o polycheck polycheck.c
// Tip: strip symbols for release: strip polycheck

#define _GNU_SOURCE
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#include <ctype.h>

/* ========= Small public-domain MD5 ========= */
typedef struct { uint32_t a,b,c,d; uint64_t bytes; uint32_t buf[16]; } MD5_CTX;
static uint32_t F(uint32_t x,uint32_t y,uint32_t z){return (x&y)|(~x&z);}
static uint32_t G(uint32_t x,uint32_t y,uint32_t z){return (x&z)|(y&~z);}
static uint32_t H(uint32_t x,uint32_t y,uint32_t z){return x^y^z;}
static uint32_t I(uint32_t x,uint32_t y,uint32_t z){return y^(x|~z);}
static uint32_t R(uint32_t x,int s){return (x<<s)|(x>>(32-s));}
static void md5_init(MD5_CTX *c){c->a=0x67452301;c->b=0xefcdab89;c->c=0x98badcfe;c->d=0x10325476;c->bytes=0;}
static void md5_block(MD5_CTX *c,const uint32_t *X){
    uint32_t a=c->a,b=c->b,cx=c->c,d=c->d;
    #define OP(f,a,b,c,d,x,s,t) a=b+R(a+f(b,c,d)+x+t,s)
    // Round constants
    static const uint32_t T[] = {
        0xd76aa478,0xe8c7b756,0x242070db,0xc1bdceee,0xf57c0faf,0x4787c62a,0xa8304613,0xfd469501,
        0x698098d8,0x8b44f7af,0xffff5bb1,0x895cd7be,0x6b901122,0xfd987193,0xa679438e,0x49b40821,
        0xf61e2562,0xc040b340,0x265e5a51,0xe9b6c7aa,0xd62f105d,0x02441453,0xd8a1e681,0xe7d3fbc8,
        0x21e1cde6,0xc33707d6,0xf4d50d87,0x455a14ed,0xa9e3e905,0xfcefa3f8,0x676f02d9,0x8d2a4c8a,
        0xfffa3942,0x8771f681,0x6d9d6122,0xfde5380c,0xa4beea44,0x4bdecfa9,0xf6bb4b60,0xbebfbc70,
        0x289b7ec6,0xeaa127fa,0xd4ef3085,0x04881d05,0xd9d4d039,0xe6db99e5,0x1fa27cf8,0xc4ac5665,
        0xf4292244,0x432aff97,0xab9423a7,0xfc93a039,0x655b59c3,0x8f0ccc92,0xffeff47d,0x85845dd1,
        0x6fa87e4f,0xfe2ce6e0,0xa3014314,0x4e0811a1,0xf7537e82,0xbd3af235,0x2ad7d2bb,0xeb86d391 };
    // Round 1
    OP(F,a,b,cx,d,X[ 0], 7,T[ 0]); OP(F,d,a,b,cx,X[ 1],12,T[ 1]); OP(F,cx,d,a,b,X[ 2],17,T[ 2]); OP(F,b,cx,d,a,X[ 3],22,T[ 3]);
    OP(F,a,b,cx,d,X[ 4], 7,T[ 4]); OP(F,d,a,b,cx,X[ 5],12,T[ 5]); OP(F,cx,d,a,b,X[ 6],17,T[ 6]); OP(F,b,cx,d,a,X[ 7],22,T[ 7]);
    OP(F,a,b,cx,d,X[ 8], 7,T[ 8]); OP(F,d,a,b,cx,X[ 9],12,T[ 9]); OP(F,cx,d,a,b,X[10],17,T[10]); OP(F,b,cx,d,a,X[11],22,T[11]);
    OP(F,a,b,cx,d,X[12], 7,T[12]); OP(F,d,a,b,cx,X[13],12,T[13]); OP(F,cx,d,a,b,X[14],17,T[14]); OP(F,b,cx,d,a,X[15],22,T[15]);
    // Round 2
    OP(G,a,b,cx,d,X[ 1], 5,T[16]); OP(G,d,a,b,cx,X[ 6], 9,T[17]); OP(G,cx,d,a,b,X[11],14,T[18]); OP(G,b,cx,d,a,X[ 0],20,T[19]);
    OP(G,a,b,cx,d,X[ 5], 5,T[20]); OP(G,d,a,b,cx,X[10], 9,T[21]); OP(G,cx,d,a,b,X[15],14,T[22]); OP(G,b,cx,d,a,X[ 4],20,T[23]);
    OP(G,a,b,cx,d,X[ 9], 5,T[24]); OP(G,d,a,b,cx,X[14], 9,T[25]); OP(G,cx,d,a,b,X[ 3],14,T[26]); OP(G,b,cx,d,a,X[ 8],20,T[27]);
    OP(G,a,b,cx,d,X[13], 5,T[28]); OP(G,d,a,b,cx,X[ 2], 9,T[29]); OP(G,cx,d,a,b,X[ 7],14,T[30]); OP(G,b,cx,d,a,X[12],20,T[31]);
    // Round 3
    OP(H,a,b,cx,d,X[ 5], 4,T[32]); OP(H,d,a,b,cx,X[ 8],11,T[33]); OP(H,cx,d,a,b,X[11],16,T[34]); OP(H,b,cx,d,a,X[14],23,T[35]);
    OP(H,a,b,cx,d,X[ 1], 4,T[36]); OP(H,d,a,b,cx,X[ 4],11,T[37]); OP(H,cx,d,a,b,X[ 7],16,T[38]); OP(H,b,cx,d,a,X[10],23,T[39]);
    OP(H,a,b,cx,d,X[13], 4,T[40]); OP(H,d,a,b,cx,X[ 0],11,T[41]); OP(H,cx,d,a,b,X[ 3],16,T[42]); OP(H,b,cx,d,a,X[ 6],23,T[43]);
    OP(H,a,b,cx,d,X[ 9], 4,T[44]); OP(H,d,a,b,cx,X[12],11,T[45]); OP(H,cx,d,a,b,X[15],16,T[46]); OP(H,b,cx,d,a,X[ 2],23,T[47]);
    // Round 4
    OP(I,a,b,cx,d,X[ 0], 6,T[48]); OP(I,d,a,b,cx,X[ 7],10,T[49]); OP(I,cx,d,a,b,X[14],15,T[50]); OP(I,b,cx,d,a,X[ 5],21,T[51]);
    OP(I,a,b,cx,d,X[12], 6,T[52]); OP(I,d,a,b,cx,X[ 3],10,T[53]); OP(I,cx,d,a,b,X[10],15,T[54]); OP(I,b,cx,d,a,X[ 1],21,T[55]);
    OP(I,a,b,cx,d,X[ 8], 6,T[56]); OP(I,d,a,b,cx,X[15],10,T[57]); OP(I,cx,d,a,b,X[ 6],15,T[58]); OP(I,b,cx,d,a,X[13],21,T[59]);
    OP(I,a,b,cx,d,X[ 4], 6,T[60]); OP(I,d,a,b,cx,X[11],10,T[61]); OP(I,cx,d,a,b,X[ 2],15,T[62]); OP(I,b,cx,d,a,X[ 9],21,T[63]);
    c->a+=a; c->b+=b; c->c+=cx; c->d+=d;
    #undef OP
}
static void md5_update(MD5_CTX *c,const void *data,size_t len){
    const unsigned char *p=(const unsigned char*)data;
    size_t i = (size_t)(c->bytes & 63);
    c->bytes += len;
    while(len--){
        ((unsigned char*)c->buf)[i++] = *p++;
        if(i==64){ md5_block(c, c->buf); i=0; }
    }
}
static void md5_final(MD5_CTX *c, unsigned char out[16]){
    size_t i = (size_t)(c->bytes & 63);
    ((unsigned char*)c->buf)[i++] = 0x80;
    if(i>56){ while(i<64)((unsigned char*)c->buf)[i++]=0; md5_block(c,c->buf); i=0; }
    while(i<56)((unsigned char*)c->buf)[i++]=0;
    uint64_t bits = c->bytes<<3;
    memcpy(((unsigned char*)c->buf)+56, &bits, 8);
    md5_block(c,c->buf);
    memcpy(out, &c->a, 4); memcpy(out+4,&c->b,4); memcpy(out+8,&c->c,4); memcpy(out+12,&c->d,4);
}

static inline uint32_t rotl32(uint32_t x, int r){ return (x<<r)|(x>>(32-r)); }

static uint32_t poly_mba(const unsigned char s[8]){
    uint32_t h = 0x13579BDFu;
    for(int i=0;i<8;i++){
        uint32_t x = (uint32_t)s[i];
        uint32_t t1 = (h | 0xDEADBEEFu) + (h & 0xDEADBEEFu);
        uint32_t t2 = (x * 0x045D9F3Bu) ^ (h ^ 0xA5A5A5A5u);
        uint32_t mix= (h ^ x) | (h & x); // MBA: a OR b == (a ^ b) | (a & b)
        h = rotl32(t1, 5) ^ (t2 + mix);
    }
    h ^= 0xC3EF5A7Bu;
    h = (h ^ (h>>16)) * 0x7FEB352Du;
    h ^= (h>>13);
    h *= 0x846CA68Bu;
    h ^= 0xA5A5A5A5u;
    return h;
}

/* Target polynomial hash constant - computed from secret serial */
static const uint32_t TARGET_CONST = 0x456bde51u;

static int is_hex8_lower(const char *s){
    for(int i=0;i<8;i++){
        if(!s[i]) return 0;
        char c = s[i];
        if(!((c>='0'&&c<='9')||(c>='a'&&c<='f'))) return 0;
    }
    return s[8]==0 || s[8]=='\n';
}

static int read_flag_from_system(char *flag, size_t flag_size){
    FILE *fp;
    char cmd[256];
    // Obfuscated command: read flag from system
    // You can change this command to read from a file or execute a script
    snprintf(cmd, sizeof(cmd), "cat flag.txt 2>/dev/null || echo 'BPJS{flag_not_found}'");
    
    fp = popen(cmd, "r");
    if(fp == NULL) return 0;
    
    if(fgets(flag, flag_size, fp) == NULL){
        pclose(fp);
        return 0;
    }
    
    // Remove trailing newline if present
    size_t len = strlen(flag);
    if(len > 0 && flag[len-1] == '\n') flag[len-1] = '\0';
    
    pclose(fp);
    return 1;
}

int main(void){
    uint32_t CONST = TARGET_CONST;

    char buf[256]={0};
    printf("[>] Serial: "); fflush(stdout);
    if(!fgets(buf, sizeof(buf), stdin)){ puts("err"); return 1; }
    // trim newline
    for(int i=0;i<256;i++){ if(buf[i]=='\n'||buf[i]=='\r'){ buf[i]=0; break; } }
    if(!is_hex8_lower(buf)){ puts("[!] invalid format"); return 1; }

    // compute over raw bytes (not hex-decoded) to force RE of exact behavior
    unsigned char sbytes[8];
    for(int i=0;i<8;i++) sbytes[i] = (unsigned char)buf[i];

    uint32_t v = poly_mba(sbytes);
    if(v == CONST){
        char flag[256] = {0};
        if(read_flag_from_system(flag, sizeof(flag))){
            printf("[+] OK\n[*] Flag: %s\n", flag);
        } else {
            printf("[+] OK\n[!] Error reading flag: Flag not found\n");
        }
        return 0;
    } else {
        puts("[!] Wrong");
        return 1;
    }
}
