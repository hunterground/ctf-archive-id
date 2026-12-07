FROM ubuntu:24.04 AS ubuntu

RUN apt-get update && \
    apt-get install -y gcc

WORKDIR /app

COPY src/main.c /app/main.c

RUN gcc main.c -o main

ENTRYPOINT [ "/bin/sh" ]