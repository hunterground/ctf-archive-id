#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_WINDOW_SIZE 4096
#define MAX_LOOKAHEAD_BUFFER_SIZE 100
#define BUFFER_SIZE 4096

#define FREE_VERSION_LIMIT 500

#define CHECK_SIZE(x) if (x > FREE_VERSION_LIMIT) { puts("[-] Exceeded free version limit"); exit(1); }

// gcc vuln.c -no-pie -fno-stack-protector -o vuln

void headshot(void) {
    system("echo 'HEADSHOT!'");
    return;
}

int hex_char_to_int(char c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}

void hex_to_bytes(const char *hex_str, char *output) {
    int length = strlen(hex_str);

    for (int i = 0; i < (length / 2); i++) {
        output[i] = (hex_char_to_int(hex_str[2 * i]) << 4) | hex_char_to_int(hex_str[2 * i + 1]);
    }
}

void find_longest_match(const char *window, const char *lookahead, int window_size, int lookahead_size, int *match_offset, int *match_length) {
    *match_offset = 0;
    *match_length = 0;

    for (int i = 1; i <= window_size; i++) {
        int length = 0;

        while (length < lookahead_size && window[window_size - i + length] == lookahead[length]) {
            length++;
        }

        if (length > *match_length) {
            *match_offset = i;
            *match_length = length;
        }
    }
}

int comprezz(const char *input, char *dest) {
    int token_count = 0;
    int position = 0;

    int input_size = strlen(input);

    while (position < input_size) {
        int window_start = (position < MAX_WINDOW_SIZE) ? 0 : position - MAX_WINDOW_SIZE;
        int window_size = position - window_start;
        int lookahead_size = (input_size - position < MAX_LOOKAHEAD_BUFFER_SIZE) ? input_size - position : MAX_LOOKAHEAD_BUFFER_SIZE;

        int match_offset, match_length;
        find_longest_match(input + window_start, input + position, window_size, lookahead_size, &match_offset, &match_length);

        dest[token_count++] = match_offset;
        dest[token_count++] = match_length;
        dest[token_count++] = input[position + match_length];

        position += match_length + 1;
    }
    return token_count;
}

int decomprezz(char *buffer, int token_count, char *output) {
    int out_pos = 0;

    for (int i = 0; i < token_count; i += 3) {
        for (int j = 0; j < buffer[i + 1]; j++) {
            output[out_pos] = output[out_pos - buffer[i]];
            out_pos++;
        }
        output[out_pos] = buffer[i + 2];
        out_pos++;
    }
    output[out_pos] = 0;
    return out_pos;
}

void init_buffering() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);
}


int main(int argc, char *argv[]) {
    int option, output_size = 0;
    char buffer[BUFFER_SIZE] = {0};

    init_buffering();

    printf("[=] Compression/Decompression Service (free version) [=]\n\n");
    printf("Note: The free version is limited to %d bytes\n\n", FREE_VERSION_LIMIT);
    printf("Please select an option:\n");
    printf("[1] Compress\n");
    printf("[2] Decompress\n");
    printf(">> ");

    scanf("%d", &option);

    switch (option) {
        case 1: {
            char *input = malloc(FREE_VERSION_LIMIT);

            printf("Enter the input to compress: ");
            scanf("%s", input);

            CHECK_SIZE(strlen(input));

            output_size = comprezz(input, buffer);

            printf("Compressed (hex): ");
            for (int i = 0; i < output_size; i++)
                printf("%02x", buffer[i]);
            printf("\n");
            printf("Compressed size: %d bytes\n", output_size);

            break;
        }

        case 2: {
            char *input = malloc(FREE_VERSION_LIMIT * 2);

            printf("Enter the input to decompress (hex): ");
            scanf("%s", input);

            CHECK_SIZE(strlen(input));

            char *bytes = malloc(strlen(input));

            hex_to_bytes(input, bytes);
            
            output_size = decomprezz(bytes, strlen(input) / 2, buffer);
            
            printf("Decompressed: %s\n", buffer);
            printf("Decompressed size: %d bytes\n", output_size);

            break;
        }

        default:
            puts("Invalid option!");
            break;
    }

    return 0;
}
 