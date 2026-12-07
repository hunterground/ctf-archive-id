FROM ubuntu:24.04 AS ubuntu

RUN apt-get update && \
    apt-get install -y gcc libseccomp-dev

WORKDIR /app

COPY src/vuln.c /app/vuln.c

RUN gcc -fno-stack-protector -no-pie vuln.c -o vuln

ENTRYPOINT [ "/bin/sh" ]