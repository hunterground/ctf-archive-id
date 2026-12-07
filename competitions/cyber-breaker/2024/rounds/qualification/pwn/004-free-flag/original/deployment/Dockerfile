FROM pwn.red/jail

COPY --from=ubuntu:20.04 / /srv

COPY free-flag /srv/app/run
COPY flag.txt /srv/app
