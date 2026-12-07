#!/bin/sh

gunzip rootfs.cpio.gz

mkdir rootfs && cd rootfs

cat ../rootfs.cpio | cpio -idmv
cp ../flag.txt root/flag.txt
# cp ../perisai-gate.ko .
find . | cpio -H newc --owner root -o | gzip > ../rootfs.cpio.gz

cd ..

rm -rf rootfs
rm rootfs.cpio
