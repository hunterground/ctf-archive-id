#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>

#define STDIN 0

#define MAXSIZE 0x1000
#define SHELLCODE_SIZE 10

// gcc chall.c -o app/chall -lseccomp

int main(void)
{
    // disable buffering
    setvbuf(stdin , NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);

    char *ptr = mmap(NULL, MAXSIZE, PROT_READ | PROT_WRITE | PROT_EXEC, MAP_PRIVATE | MAP_ANONYMOUS, 0, 0);

    if (!ptr)
    {
        perror("mmap");
        exit(1);
    }

    puts("== Shellcode Tester ==");
    puts("Enter your shellcode (max: 10 bytes)");

    printf(">> "); read(STDIN, ptr, SHELLCODE_SIZE);

    puts("Executing shellcode...");
    ((void (*)(void))ptr)();

    return 0;
}
