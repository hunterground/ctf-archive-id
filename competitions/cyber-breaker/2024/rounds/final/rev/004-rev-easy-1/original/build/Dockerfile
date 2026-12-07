FROM ubuntu:24.04 AS ubuntu

RUN apt-get update && \
    apt-get install -y g++ libcrypto++-dev

WORKDIR /app

COPY src/main.cc /app/main.cc

RUN g++ -o main main.cc -lcryptopp

ENTRYPOINT [ "/bin/sh" ]