#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define ADMIN_UID 1337

// gcc -fno-stack-protector -no-pie vuln.c -o vuln

struct User
{
    char name[0x30];
    int uid;
};

void __helper(void)
{
    __asm__("pop %rdi; ret");
}

void store_secret(void)
{
    char secret[0x30];

    printf("Secret: ");
    gets(&secret);

    puts("Secret stored!");
    return;
}

void login_user(void)
{
    struct User user;
    
    puts("== Welcome to the TurboLike v1.0 login portal ==");
    puts("Tell me your name and I will tell you your uid!");
    puts("Just don't tell me your name is admin, that would be too easy ;)");
    printf("Name: ");

    user.uid = rand();
    
    gets(&user.name);
    
    printf("Hello, %s your uid is %d!\n", user.name, user.uid);

    if (user.uid == ADMIN_UID) {
        puts("Welcome back admin! Tell me your secret and I will store it for you!");
        store_secret();
    } else {
        puts("You are not admin!");
    }
}

int main(void)
{
    // disable buffering
    setvbuf(stdin , NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);

    srand(time(NULL));

    login_user();

    return 0;
}