# Vault

> by @Lychnobyte

---

## Flag

```
BPJS{Wh03v3r_cr3at3_7h1s_pwn4bl3_v4ul7_sh0uld_b3_m3ngundurk4n_d1r1_r1ght?_d41d8cd98f}
```

## Description
Vault should only have a feature to store our passwords, right?

`nc <ip> 20038`

## Difficulty
> medium-hard

## Hints
> Intentionally left empty

## Tags
Array Out-Of-Bound, FSOP

## Deployment
- Install docker engine>=19.03.12 and docker-compose>=1.26.2.
- Run the container using:
    ```
    docker-compose up --build --detach
    ```

## Notes
Pakai GLIBC 2.41 milik ubuntu (libc6_2.41-6ubuntu1.1_amd64)

Peserta cuma dikasih binary aja, versi libc suruh cari sendiri