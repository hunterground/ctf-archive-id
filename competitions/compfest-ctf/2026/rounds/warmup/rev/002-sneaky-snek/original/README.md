# sneaky snek

by kannrisha

---

## Flag

```
COMPFEST18{m4yb3_u_sh0u1d_n0t_d3pend_t0o_much_0n_pyth0n_d3comp1lers_dd235d341a1d5bfe}
```

## Description
Help why is my code corrupted???

## Difficulty
Tingkat kesulitan soal: easy

## Hints
* hint 1
* hint 2
* hint dst.

## Tags
pyc

## Deployment
Penjelasan cara menjalankan service yang dibutuhkan serta requirementsnya.

#### Contoh 1
- Install docker engine>=19.03.12 and docker-compose>=1.26.2.
- Run the container using:
    ```
    docker-compose up --build --detach
    ```

#### Contoh 2
- How to compile:
    ```
    gcc soal.c -o soal -O2 -D\_FORTIFY\_SOURCE=2 -fstack-protector-all -Wl,-z,now,-z,relro -Wall -no-pie
    ```
- Jalankan:
    ```
    ./soal
    ```
- Workdir di `/home/...`
- Gunakan libc 2.31 ketika sudah keluar. Alias Ubuntu 20.04.

## Notes
Tambahan informasi untuk soal, deployment, atau serangan yang mungkin terjadi pada service soal