FROM ubuntu:24.04

RUN apt-get update -y && apt-get upgrade -y

RUN apt-get install qemu-system-x86 \
                    socat -y

WORKDIR /app

COPY release/bzImage .
COPY release/rootfs.cpio.gz .
COPY release/run.sh .

RUN chown -R root:root /app
RUN chmod 755 /app/run.sh

CMD ["socat",  "TCP-LISTEN:5000,reuseaddr,fork,nodelay", "EXEC:./run.sh,su=nobody"]

