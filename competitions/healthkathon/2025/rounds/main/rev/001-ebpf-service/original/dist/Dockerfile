# ===== Stage 1: Build =====
FROM ubuntu:24.04 AS builder

# Install build dependencies
RUN apt-get update && \
    apt-get install -y clang llvm gcc libbpf-dev libelf-dev zlib1g-dev make iproute2

RUN ln -s /usr/include/x86_64-linux-gnu/asm /usr/include/asm

WORKDIR /usr/src/app

# Copy sources
COPY src/runner.c .
COPY src/Makefile .
COPY src/service/service.c service/

# Build eBPF loader program
RUN make

# ===== Stage 2: Runtime =====
FROM ubuntu:24.04

# Minimal runtime dependencies
RUN apt-get update && \
    apt-get install -y iproute2

WORKDIR /usr/src/app

# Copy binaries from builder
COPY --from=builder /usr/src/app/runner .
COPY --from=builder /usr/src/app/service/service.o service/

# Copy flags file if needed
COPY src/flag.txt .

# Set entrypoint
ENTRYPOINT ["./runner"]