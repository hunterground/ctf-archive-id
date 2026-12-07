FROM ubuntu:24.04 AS ubuntu

RUN apt-get update && \
    apt-get install -y gcc libseccomp-dev

WORKDIR /app

COPY src/vuln.c /app/vuln.c

RUN gcc vuln.c -fno-stack-protector -no-pie -o vuln

ENTRYPOINT [ "/bin/sh" ]