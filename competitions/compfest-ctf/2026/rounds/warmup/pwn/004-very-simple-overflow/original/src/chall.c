#include <stdio.h>
#include <unistd.h>

void win() {
    char buf[256];
    FILE *flag = fopen("flag.txt", "r");
    int bytes_read = fread(buf, 1, sizeof(buf), flag);
    write(1, buf, bytes_read);
    fclose(flag);
}

void vuln() {
    char buf[16];
    printf("You know the drill\n>> ");
    read(0, buf, 32);
}

int main() {
    setbuf(stdin, NULL);
    setbuf(stdout, NULL);
    setbuf(stderr, NULL);
    vuln();
    return 0;
}
