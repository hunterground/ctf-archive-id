#include <stdio.h>
#include <stdlib.h>
 
void __shell()
{
    system("/bin/sh");
}

void entrypoint()
{
    volatile int canary = 0;
    char buf[64];

    puts("I'll say anything you want me to say: ");
    gets(buf);

    printf("You said: %s\n", buf);
}

int main()
{
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);

    entrypoint();

    return 0;
}