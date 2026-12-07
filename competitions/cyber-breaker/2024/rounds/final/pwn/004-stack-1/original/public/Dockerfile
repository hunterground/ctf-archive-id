FROM ubuntu:24.04 AS ubuntu

WORKDIR /app

FROM pwn.red/jail

COPY --from=ubuntu / /srv

COPY vuln /srv/app/run
COPY flag.txt /srv/app/flag.txt

ENV JAIL_TIME=60