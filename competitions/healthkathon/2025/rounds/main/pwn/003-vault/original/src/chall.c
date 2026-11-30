#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <unistd.h>
#include <time.h>

typedef struct {
    char service[16];
    char password[16];
} Entry;

Entry vault[5];

void setup() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}

size_t read_int() {
    char buf[16];
    read(STDIN_FILENO, buf, sizeof(buf));
    return atoll(buf);
}

void print_msg(const char *msg) {
    write(STDOUT_FILENO, msg, strlen(msg));
}

int readline(char *buf, size_t n) {
    for (int i = 0; i < n; i++) {
        if(read(0,&buf[i],1) != 1){
            exit(1);
        }
        if(buf[i] == '\n') {
            return i;
        }
    }
    return n;
}

void add_entry() {
    print_msg("\n🔹 Enter new vault entry\n");
    print_msg("──────────────────────────────\n");

    print_msg("🗂  Index (0–4): ");
    size_t index = read_int();

    print_msg("📦  Service name: ");
    readline(vault[index].service, sizeof(vault[index].service));

    print_msg("🔑  Password: ");
    readline(vault[index].password, sizeof(vault[index].password));

    print_msg("✅ Entry added successfully!\n\n");
}

void find_entry() {
    print_msg("\n🔍 View vault entry\n");
    print_msg("──────────────────────────────\n");

    print_msg("🗂  Index (0–4): ");
    size_t index = read_int();

    print_msg("📦  Service: ");
    print_msg(vault[index].service);

    print_msg("\n🔒  Encrypted Password: ");

    srand((unsigned int)time(NULL));
    unsigned char key = rand() % 256;
    size_t len = strlen(vault[index].password);
    for (size_t i = 0; i < len; i++) {
        unsigned char c = vault[index].password[i] ^ key;
        char hexbuf[4];
        snprintf(hexbuf, sizeof(hexbuf), "%02X", c);
        print_msg(hexbuf);
    }

    print_msg("\n\n");
}

void print_banner() {
    print_msg("\n==========================================\n");
    print_msg("              🔐 SIMPLE VAULT              \n");
    print_msg("          Secure Password Manager          \n");
    print_msg("==========================================\n\n");
}

void print_menu() {
    print_msg("──────────────────────────────────────────\n");
    print_msg("                 MAIN MENU                \n");
    print_msg("──────────────────────────────────────────\n");
    print_msg("  [1] ➤ Add new entry\n");
    print_msg("  [2] ➤ View existing entry\n");
    print_msg("  [3] ➤ Exit program\n");
    print_msg("──────────────────────────────────────────\n");
    print_msg("Your choice: ");
}

int main() {
    setup();
    print_banner();

    for (int i = 0; i < 5; i++) {
        print_menu();
        switch (read_int()) {
            case 3:
                print_msg("\n👋 Exiting Simple Vault... Stay safe!\n");
                exit(0);
            case 1:
                add_entry();
                break;
            case 2:
                find_entry();
                break;
            default:
                print_msg("⚠️  Invalid choice, please try again.\n");
                break;
        }
    }
}
