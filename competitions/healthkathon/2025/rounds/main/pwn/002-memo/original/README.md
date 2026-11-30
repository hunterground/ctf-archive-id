# Memo

by @Lychnobyte

---

## Flag

```
BPJS{dw1fun9s1_r3all0c_1s_t00_d4ng3r0u5_y9y_aef7dce09e}
```

## Description
Yet another memo application

`nc <ip> 20058`

## Difficulty
Tingkat kesulitan soal: hard

## Hints
> Intentionally left empty

## Tags
Heap FengShui, Off-By-Null, Tcache Poisoning, FSOP

## Deployment
- Install docker engine>=19.03.12 and docker-compose>=1.26.2.
- Run the container using:
    ```
    docker-compose up --build --detach
    ```

## Notes
Pakai GLIBC 2.39 milik ubuntu (libc6_2.39-0ubuntu9_amd64)