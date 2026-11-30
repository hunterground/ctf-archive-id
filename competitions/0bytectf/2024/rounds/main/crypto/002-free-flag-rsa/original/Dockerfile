FROM python:3.11-slim

# Install socat
RUN apt-get update && \
    apt-get install -y socat && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Set the working directory
WORKDIR /app

# Copy the Python script into the container
COPY src/rsa.py ./src/rsa.py

# Install required Python packages
RUN pip install pycryptodome

# Expose the port socat will listen on
EXPOSE 56217

# Command to run socat
CMD ["socat", "TCP-LISTEN:56217,reuseaddr,fork", "EXEC:python3 ./src/rsa.py"]
