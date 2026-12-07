#include <stdio.h>
#include <stdlib.h>

#define EVIL_CANARY 0xdeadbeef

void __shell()
{
    system("/bin/sh");
}

void entrypoint()
{
    volatile int canary = 0;
    char buf[64];

    printf("I'll say anything you want me to say: ");
    gets(buf);

    printf("You said: %s\n", buf);

    if (canary == EVIL_CANARY) {
        printf("You've been pwned!\n");
        __shell();
    }
}

int main()
{
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);

    entrypoint();

    return 0;
}