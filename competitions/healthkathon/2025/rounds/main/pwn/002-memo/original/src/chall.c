// gcc -o chall chall.c -fstack-protector-strong -D_FORTIFY_SOURCE=2 -Wformat -Wformat-security -pie -fPIE -Wl,-z,relro,-z,now
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <fcntl.h>
#include <stdint.h>
#include <syscall.h>
#include <sys/prctl.h>
#include <linux/audit.h>
#include <linux/filter.h>
#include <stddef.h>
#include <seccomp.h>

typedef struct Memo {
    char title[48];
    char *content;
    struct Memo *next;
    int id;
    int content_size;
} Memo;

Memo *head = NULL; 

void setup() {
    setvbuf(stdout, NULL, _IONBF, 0);
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stderr, NULL, _IONBF, 0);

        struct sock_filter filter[] = {
        BPF_STMT(BPF_LD | BPF_W | BPF_ABS, (offsetof(struct seccomp_data, nr))),

        BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, __NR_execveat, 3, 0),
        BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, __NR_execve, 2, 0),
        BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, __NR_fork, 1, 0),

        BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_ALLOW),

        BPF_STMT(BPF_RET | BPF_K, SECCOMP_RET_KILL),
    };

    struct sock_fprog prog = {
        .len = sizeof(filter) / sizeof(struct sock_filter),
        .filter = filter,
    };

    if (prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0)) {
        perror("prctl(PR_SET_NO_NEW_PRIVS)");
        exit(-1);
    }

    if (syscall(SYS_seccomp, SECCOMP_SET_MODE_FILTER, 0, &prog)) {
        perror("seccomp");
        exit(-1);
    }
}

void memoBanner() {
    printf("==============================================\n");
    printf("||      📝 Welcome to Memo Manager 📝         ||\n");
    printf("||    Organize your thoughts and ideas!     ||\n");
    printf("==============================================\n\n");
}

void addMemo() {
    Memo *newMemo = (Memo *)realloc(NULL, sizeof(Memo));
    if (!newMemo) {
        printf("Failed to allocate memory for new memo.\n");
        return;
    }
    
    printf("🔧 Set content size for this memo: ");
    scanf("%d", &newMemo->content_size);
    
    if (newMemo->content_size < 1) {
        printf("❌ Invalid size! Content size must be positive.\n");
        free(newMemo);
        return;
    } else if (newMemo->content_size > 0x2000) {
        printf("❌ No one creates a memo that big!\n");
        free(newMemo);
        return;
    }
    
    printf("✅ Content size set to %d characters for this memo!\n", newMemo->content_size);
    
    // Allocate memory for content based on this memo's content size
    newMemo->content = (char *)realloc(newMemo->content, newMemo->content_size + 1);
    if (!newMemo->content) {
        printf("Failed to allocate memory for memo content.\n");
        free(newMemo);
        return;
    }
    
    printf("📝 Enter memo title: ");
    getchar(); // Clear the buffer
    scanf("%47s", newMemo->title);

    printf("📄 Enter memo content (max %d chars): ", newMemo->content_size);
    getchar(); // Clear the buffer
    fgets(newMemo->content, newMemo->content_size + 1, stdin);
    // Remove newline character if present
    size_t len = strlen(newMemo->content);
    if (len > 0 && newMemo->content[len-1] == '\n') {
        newMemo->content[len-1] = '\0';
    }

    // Assign ID and insert into linked list
    newMemo->id = (head == NULL) ? 1 : head->id + 1;
    newMemo->next = head;
    head = newMemo;

    printf("✅ Memo added successfully!\n");
}

void displayMemos() {
    if (head == NULL) {
        printf("📭 No memos to show! Time to create some!\n");
        return;
    }

    printf("\n📋 Your Current Memos:\n");
    printf("==============================================\n");
    Memo *current = head;
    while (current != NULL) {
        printf("📌 Memo ID: %d\n", current->id);
        printf("🏷️ Title: %s\n", current->title);
        printf("📄 Content: %s\n", current->content);
        printf("📏 Content Size Limit: %d characters\n", current->content_size);
        printf("==============================================\n");
        current = current->next;
    }
}

void deleteMemo() {
    printf("🚧 The delete function is not implemented yet!\n");
}

void modifyMemo() {
    if (head == NULL) {
        printf("📭 No memos to modify!\n");
        return;
    }

    int memoId;
    printf("📝 Enter the Memo ID you want to modify: ");
    scanf("%d", &memoId);

    Memo *current = head;

    while (current != NULL && current->id != memoId) {
        current = current->next;
    }

    if (current == NULL) {
        printf("❌ Memo ID not found!\n");
        return;
    }

    printf("📏 Current content size for this memo: %d characters\n", current->content_size);
    printf("🔧 Set new content size for this memo: ");
    int new_size;
    scanf("%d", &new_size);
    
    if (new_size < 1) {
        printf("❌ Invalid size! Content size must be positive.\n");
        return;
    } else if (new_size > 0x2000) {
        printf("❌ No one creates a memo that big!\n");
        return;
    }
    
    current->content_size = new_size;
    printf("✅ Content size updated to %d characters for this memo!\n", new_size);
    
    // Reallocate content memory with new size
    char *new_content = (char *)realloc(current->content, current->content_size);
    if (!new_content) {
        printf("Failed to allocate memory for new content.\n");
        return;
    }
    
    current->content = new_content;

    printf("📝 Enter new memo title: ");
    getchar(); // Clear the buffer
    scanf("%47s", current->title);

    printf("🔧 Do you want to edit the content? (Y/N): ");
    char content_choice;
    scanf(" %c", &content_choice);
    
    if (content_choice == 'Y' || content_choice == 'y') {
        printf("📄 Enter new memo content (max %d chars): ", current->content_size);
        getchar(); // Clear the buffer

        fgets(current->content, current->content_size + 1, stdin);
        // Remove newline character if present
        size_t len = strlen(current->content);
        if (len > 0 && current->content[len-1] == '\n') {
            current->content[len-1] = '\0';
        }
        printf("✅ Content updated!\n");
    } else {
        printf("✅ Content kept unchanged!\n");
    }
}

void menu() {
    int choice;

    do {
        printf("\n==== 📝 Main Menu 📝 ====\n");
        printf("1. Add Memo\n");
        printf("2. Display Memos\n");
        printf("3. Delete Memo\n");
        printf("4. Modify Memo\n");
        printf("5. Exit\n");
        printf("=========================\n");
        printf("Choose your option: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1:
                addMemo();
                break;
            case 2:
                displayMemos();
                break;
            case 3:
                deleteMemo();
                break;
            case 4:
                modifyMemo();
                break;
            case 5:
                printf("👋 Thank you for using Memo Manager!\n");
                break;
            default:
                printf("❌ Invalid choice, try again!\n");
        }
    } while (choice != 5);
}

int main() {
    setup();
    memoBanner();
    menu();
    return 0;
}