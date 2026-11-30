FROM ubuntu:22.04

RUN apt update && apt install -y socat

# Create a non-root user `ctf`
RUN useradd -m ctf

# Switch to the new user and set up the working directory
USER ctf
WORKDIR /home/ctf

# Copy the challenge binary, ld, and libc files into the user's home directory
COPY --chown=ctf:ctf ./src/chall ./chall
COPY --chown=ctf:ctf ./src/flag.txt ./flag.txt

# Make sure the challenge binary and ld are executable
RUN chmod +x ./chall

# Expose the port for the challenge
EXPOSE 1339

# Run the challenge with socat to handle connections, specifying the custom loader
CMD ["socat", "TCP-LISTEN:1339,reuseaddr,fork", "EXEC:./chall"]
