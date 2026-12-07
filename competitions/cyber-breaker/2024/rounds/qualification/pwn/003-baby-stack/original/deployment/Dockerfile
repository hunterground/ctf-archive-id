FROM ubuntu:24.04 AS ubuntu

WORKDIR /app
COPY vuln /app/run

FROM pwn.red/jail

COPY --from=ubuntu / /srv

COPY flag.txt /srv/app

ENV JAIL_TIME=60


