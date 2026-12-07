FROM ubuntu:24.04 AS ubuntu

RUN apt-get update && \
    apt-get install -y lua5.4

WORKDIR /app

COPY src/main.lua /app/main.lua

RUN luac -o main.luac main.lua

ENTRYPOINT [ "/bin/sh" ]