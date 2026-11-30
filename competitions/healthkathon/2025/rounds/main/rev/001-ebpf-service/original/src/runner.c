#include <bpf/libbpf.h>
#include <bpf/bpf.h>
#include <stdio.h>
#include <stdlib.h>
#include <fcntl.h>
#include <unistd.h>
#include <string.h>
#include <signal.h>
#include <net/if.h>
#include <errno.h>

#define MAX_STR_LEN 50

static volatile int keep_running = 1;

void int_handler(int dummy) { keep_running = 0; }

int main() {
    struct bpf_object *obj;
    struct bpf_program *prog;
    struct bpf_link *link = NULL;
    int map_fd;
    const char *filename = "service/service.o";

    signal(SIGINT, int_handler);
    signal(SIGTERM, int_handler);

    // 1️⃣ Load eBPF object
    obj = bpf_object__open_file(filename, NULL);
    if (!obj) {
        fprintf(stderr, "Failed to open BPF object\n");
        return 1;
    }

    if (bpf_object__load(obj)) {
        fprintf(stderr, "Failed to load BPF object\n");
        return 1;
    }

    // 2️⃣ Get map FD
    map_fd = bpf_object__find_map_fd_by_name(obj, "my_flag");
    if (map_fd < 0) {
        fprintf(stderr, "Failed to find map 'my_flag'\n");
        return 1;
    }

    // 3️⃣ Read strings from file and populate map
    FILE *file = fopen("flag.txt", "r");
    if (!file) {
        perror("fopen");
        return 1;
    }

    char line[MAX_STR_LEN];
    __u32 key = 0;
    while (fgets(line, sizeof(line), file)) {
        size_t len = strlen(line);
        if (len > 0 && line[len-1] == '\n') line[len-1] = 0;

        char value[MAX_STR_LEN] = {0};
        strncpy(value, line, MAX_STR_LEN);

        if (bpf_map_update_elem(map_fd, &key, value, BPF_ANY) != 0) {
            perror("bpf_map_update_elem");
        } else {
            printf("Loaded key=%d value=%s\n", key, value);
        }
        key++;
    }
    fclose(file);

    // 4️⃣ Attach XDP program
    prog = bpf_object__find_program_by_name(obj, "service");
    if (!prog) {
        fprintf(stderr, "No program named service\n");
        return 1;
    }

    const char *iface_env = getenv("INTERFACE");
    if (!iface_env) {
        fprintf(stderr, "INTERFACE environment variable not set\n");
        bpf_object__close(obj);
        return 1;
    }

    int ifindex = if_nametoindex(iface_env);
    if (!ifindex) {
        perror("if_nametoindex");
        bpf_object__close(obj);
        return 1;
    }

    link = bpf_program__attach_xdp(prog, ifindex);
    if (!link) {
        fprintf(stderr, "Failed to attach program\n");
        bpf_object__close(obj);
        return 1;
    }

    printf("BPF program attached! Reading trace_pipe...\n");

    // 5️⃣ Read trace_pipe
    int trace_fd = open("/sys/kernel/debug/tracing/trace_pipe", O_RDONLY);
    if (trace_fd < 0) {
        perror("open trace_pipe");
        bpf_link__destroy(link);
        bpf_object__close(obj);
        return 1;
    }

    char buf[512];
    while (keep_running) {
        ssize_t n = read(trace_fd, buf, sizeof(buf)-1);
        if (n > 0) {
            buf[n] = 0;
            printf("%s", buf);
        }
    }

    close(trace_fd);
    bpf_link__destroy(link);
    bpf_object__close(obj);
    printf("Exiting...\n");
    return 0;
}
