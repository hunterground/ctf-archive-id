FROM ubuntu:24.04

WORKDIR /app

RUN useradd -m -s /bin/bash ctf

COPY hades-gate /app
COPY flag.txt /flag.txt

RUN chown -R ctf:ctf /app
RUN chmod 444 /flag.txt

USER ctf

ENTRYPOINT [ "/app/hades-gate" ]