#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_DOCUMENTS 100
#define MAX_DOCUMENT_SIZE 120
#define TITLE_SIZE 12

typedef struct {
    char content[MAX_DOCUMENT_SIZE];
    char title[TITLE_SIZE];
    unsigned int size;
} document_t;

document_t *documents[MAX_DOCUMENTS] = { NULL };

int find_empty_slot() {
    for (int i = 0; i < MAX_DOCUMENTS; i++) {
        if (documents[i] == NULL) {
            return i;
        }
    }
    return -1;
}

void create_document() {
    int idx = find_empty_slot();
    if (idx == -1) {
        printf("\n[!] Library is full. Cannot add more documents.\n");
        return;
    }

    documents[idx] = malloc(sizeof(document_t));
    if (!documents[idx]) {
        printf("\n[!] Memory allocation failed. Try again later.\n");
        return;
    }

    printf("\n[+] Enter document content: ");
    int n = read(0, documents[idx]->content, MAX_DOCUMENT_SIZE - 1);
    documents[idx]->content[n] = '\0';

    documents[idx]->size = n + TITLE_SIZE;

    printf("[+] Enter document title (cannot be changed): ");
    n = read(0, documents[idx]->title, TITLE_SIZE - 1);
    documents[idx]->title[n] = '\0';

    printf("\n[✔] Document '%s' created successfully.\n", documents[idx]->title);
}

void delete_document() {
    int idx;
    printf("\n[-] Enter the index of the document to delete: ");
    scanf("%d", &idx);

    if (idx < 0 || idx >= MAX_DOCUMENTS || documents[idx] == NULL) {
        printf("\n[!] Invalid index or document not found.\n");
        return;
    }

    printf("\n[-] Deleting document '%s'...\n", documents[idx]->title);
    free(documents[idx]);
    documents[idx] = NULL;

    printf("[✔] Document deleted successfully.\n");
}

void view_document() {
    int idx;
    printf("\n[*] Enter the index of the document to view: ");
    scanf("%d", &idx);

    if (idx < 0 || idx >= MAX_DOCUMENTS || documents[idx] == NULL) {
        printf("\n[!] Invalid index or document not found.\n");
        return;
    }

    printf("\n[*] Document Title: %s\n", documents[idx]->title);
    printf("[*] Document Content:\n%s\n", documents[idx]->content);
}

void edit_document() {
    int idx;
    printf("\n[~] Enter the index of the document to edit: ");
    scanf("%d", &idx);

    if (idx < 0 || idx >= MAX_DOCUMENTS || documents[idx] == NULL) {
        printf("\n[!] Invalid index or document not found.\n");
        return;
    }

    printf("\n[~] Enter new content for document '%s': ", documents[idx]->title);
    int n = read(0, documents[idx]->content, documents[idx]->size - TITLE_SIZE - 1);
    documents[idx]->content[n] = '\0';

    printf("\n[✔] Document '%s' updated successfully.\n", documents[idx]->title);
}

int main() {
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);

    printf("\n=====================\n");
    printf(" Library Management\n");
    printf("=====================\n");

    while (1) {
        int choice;
        printf("\nPlease choose an option:\n");
        printf("[1] Create a new document\n");
        printf("[2] Delete a document\n");
        printf("[3] View a document\n");
        printf("[4] Edit a document\n");
        printf("[5] Exit\n");
        printf("Your choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1: create_document(); break;
            case 2: delete_document(); break;
            case 3: view_document(); break;
            case 4: edit_document(); break;
            case 5: 
                printf("\nThank you for using the Library Management System. Goodbye!\n");
                return 0;
            default: 
                printf("\n[!] Invalid choice. Please try again.\n");
        }
    }
    return 0;
}
