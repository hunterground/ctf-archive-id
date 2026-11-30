#!/bin/sh
set -eu

: "${FLAG:?FLAG environment variable is required}"

rm -f /home/ctf/flag.txt
umask 022
printf '%s\n' "$FLAG" > /home/ctf/flag.txt
chmod 0444 /home/ctf/flag.txt
unset FLAG

exec socat \
  TCP-LISTEN:1337,reuseaddr,fork,nodelay \
  EXEC:./chall,stderr,su=ctf