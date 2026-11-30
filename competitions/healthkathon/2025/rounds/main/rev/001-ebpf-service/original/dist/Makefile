# Sources
EBPF_SRC = service/service.c
RUNNER_SRC = runner.c

# Targets
EBPF_OBJ = service/service.o
RUNNER_BIN = runner

# Compiler flags
CLANG = clang
GCC = gcc
CFLAGS_EBPF = -O2 -g -target bpf -Wall -fno-inline -fno-unroll-loops
CFLAGS_RUNNER = -Wall -s

# Libraries for runner
LIBS = -lbpf -lelf -lz

.PHONY: all clean

all: $(EBPF_OBJ) $(RUNNER_BIN)

# Compile eBPF program
$(EBPF_OBJ): $(EBPF_SRC)
	$(CLANG) $(CFLAGS_EBPF) -c $< -o $@

# Compile runner.c
$(RUNNER_BIN): $(RUNNER_SRC)
	$(GCC) $(CFLAGS_RUNNER) $< -o $@ $(LIBS)

clean:
	rm -f $(EBPF_OBJ) $(RUNNER_BIN)
