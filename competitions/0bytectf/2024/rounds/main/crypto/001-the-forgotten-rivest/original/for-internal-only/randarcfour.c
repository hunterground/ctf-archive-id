#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static const char base64_chars[] =
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    "abcdefghijklmnopqrstuvwxyz"
    "0123456789+/";

void base64_encode(const unsigned char *input, int len, char *output) {
    int i = 0, j = 0;
    unsigned char char_array_3[3], char_array_4[4];

    while (len--) {
        char_array_3[i++] = *(input++);
        if (i == 3) {
            char_array_4[0] = (char_array_3[0] & 0xfc) >> 2;
            char_array_4[1] = ((char_array_3[0] & 0x03) << 4) + ((char_array_3[1] & 0xf0) >> 4);
            char_array_4[2] = ((char_array_3[1] & 0x0f) << 2) + ((char_array_3[2] & 0xc0) >> 6);
            char_array_4[3] = char_array_3[2] & 0x3f;

            for (i = 0; (i < 4); i++)
                output[j++] = base64_chars[char_array_4[i]];
            i = 0;
        }
    }

    if (i) {
        for (int k = i; k < 3; k++)
            char_array_3[k] = '\0';

        char_array_4[0] = (char_array_3[0] & 0xfc) >> 2;
        char_array_4[1] = ((char_array_3[0] & 0x03) << 4) + ((char_array_3[1] & 0xf0) >> 4);
        char_array_4[2] = ((char_array_3[1] & 0x0f) << 2) + ((char_array_3[2] & 0xc0) >> 6);
        char_array_4[3] = char_array_3[2] & 0x3f;

        for (int k = 0; (k < i + 1); k++)
            output[j++] = base64_chars[char_array_4[k]];

        while ((i++ < 3))
            output[j++] = '=';
    }

    output[j] = '\0';
}

void _rc4(unsigned char *key, int key_len, unsigned char *data, int data_len, unsigned char *output) {
    int S[256];
    int i, j = 0;

    for (i = 0; i < 256; i++) {
        S[i] = i;
    }

    for (i = 0; i < 256; i++) {
        j = (j + S[i] + key[i % key_len]) % 256;
        int temp = S[i];
        S[i] = S[j];
        S[j] = temp;
    }

    i = j = 0;
    for (int k = 0; k < data_len; k++) {
        i = (i + 1) % 256;
        j = (j + S[i]) % 256;
        int temp = S[i];
        S[i] = S[j];
        S[j] = temp;
        output[k] = data[k] ^ S[(S[i] + S[j]) % 256];
    }
}

int main() {
    unsigned char key[32];
    srand(time(NULL));
    for (int i = 0; i < 32; i++) {
        key[i] = rand() % 256;
    }

    const char *the_missing_text[] = {
        "Sometimes, what you have been tirelessly searching for, ",
        "that elusive and significant thing, is right in front of",
        " you. It might be something important that holds the key",
        "                                                        ",
        "                                                        ",
        "                                                        "
    };

    unsigned char ciphertext[256];
    char base64_output[512];

    for (int i = 0; i < 6; i++) {
        const char *text = the_missing_text[i];
        int text_len = strlen(text);

        _rc4(key, 32, (unsigned char *)text, text_len, ciphertext);
        base64_encode(ciphertext, text_len, base64_output);

        printf("%s\n", base64_output);
    }

    return 0;
}
