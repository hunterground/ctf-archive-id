# Ebpf Service

> by @Lychnobyte

---

## Flag

```
BPJS{1nv1s1bl3_xdp_s3rv1c3_w4tch1n9_u_18007719ec}
```

## Description
Have u heard about ebpf?

`nc <host>`

Notes:
Binary run well in kernel version 6.8.0-85-generic (Ubuntu 24.04 LTS)

## Difficulty
> Medium-Hard

## Hints
> 

## Tags
Modified Luhn Algorithm, Ebpf, XDP

## Deployment
- Install docker engine>=28.5.1 and docker-compose>=2.40.1.
- Run the container using:
    ```
    docker-compose up --build --detach
    ```

## Notes
Binary perlu attach ke host network interface, set nama interface di file `compose.yaml`.

Binary unning lancar pada ubuntu 24.04 (kernel 6.8.0-85-generic)

Cara kerja binary mirip paket filter yang langsung jalan di network interface

## FAQ Peserta (?)
Q: Servicenya jalan di port berapa bang?

A: Service attach langsung ke network interface, jadi semua listen ke semua port. Tapi untuk dapet flag, perlu akses ke port dan protocol yang tepat. Semua ada di binary kok, jadi port termasuk bagian dari soal

Q: Udah kirim payload yang benar ke port yang benar juga, kok ga dapet flag?

A: Coba cek lagi binarynya dia flagnya dikirim ke mana. Bisa coba pastiin jalan di local dulu