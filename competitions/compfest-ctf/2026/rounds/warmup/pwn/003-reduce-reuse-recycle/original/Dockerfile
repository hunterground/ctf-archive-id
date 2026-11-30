FROM ubuntu:24.04

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        libstdc++6 \
        socat \
    && rm -rf /var/lib/apt/lists/*

RUN useradd --create-home --shell /usr/sbin/nologin ctf \
    && chown root:root /home/ctf \
    && chmod 0755 /home/ctf

WORKDIR /home/ctf

COPY --chown=root:root ./src/chall ./chall
COPY --chown=root:root ./entrypoint.sh /entrypoint.sh

RUN chmod 0555 ./chall /entrypoint.sh

EXPOSE 1337

ENTRYPOINT ["/entrypoint.sh"]