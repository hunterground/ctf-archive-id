FROM ubuntu:24.04 AS ubuntu

RUN apt-get update && \
    apt-get install -y gcc

WORKDIR /app

COPY src/main.c /app/main.c

RUN gcc -o encryptor main.c

ENTRYPOINT [ "/bin/sh" ]