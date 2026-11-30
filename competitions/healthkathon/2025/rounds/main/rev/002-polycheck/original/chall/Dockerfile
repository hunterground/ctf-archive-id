FROM ubuntu:22.04

# Install runtime dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    socat \
    && rm -rf /var/lib/apt/lists/*

# Create challenge directory
WORKDIR /challenge

# Copy binary and flag file
COPY polycheck flag.txt .

# Set up user for security and make binary executable
RUN useradd -m -u 1000 ctf && \
    chmod +x polycheck && \
    chown -R ctf:ctf /challenge

# Switch to non-root user
USER ctf

# Expose port
EXPOSE 10037

# Run with socat
CMD ["socat", "TCP-LISTEN:10037,fork,reuseaddr", "EXEC:./polycheck,stderr"]
