# Variables
DOCKER_IMAGE=pwn-builder
DOCKER_TAG=latest
DOCKER_CONTAINER=pwn-builder
DOCKERFILE=Dockerfile
DOCKER_CONTEXT=.
TARGET_FILE=/app/vuln
LIBC_FILE=/lib/x86_64-linux-gnu/libc.so.6
OUTPUT_DIR=$(CURDIR)/../deployment

# Default rule
all: build copy clean

# Build Docker image
build:
	docker build -t $(DOCKER_IMAGE):$(DOCKER_TAG) -f $(DOCKERFILE) $(DOCKER_CONTEXT)

# Run Docker container to compile the file
run:
	docker run --name $(DOCKER_CONTAINER) $(DOCKER_IMAGE):$(DOCKER_TAG)

# Copy compiled file from container to host and then clean up
copy: run
	@mkdir -p $(OUTPUT_DIR)
	docker cp $(DOCKER_CONTAINER):$(TARGET_FILE) $(OUTPUT_DIR)
	docker cp $(DOCKER_CONTAINER):$(LIBC_FILE) $(OUTPUT_DIR)

# Clean up the container
clean:
	docker container rm -f $(DOCKER_CONTAINER)

# Phony targets
.PHONY: all build run copy clean