# Very Simple Overflow

by SeeStarz

---

## Flag

```
COMPFEST18{the_risk_i_took_was_calculated_but_man_am_i_bad_at_math_ed0ea99d31}
```

## Description
A simple one this time. You know the drill.

## Difficulty
Tingkat kesulitan soal: easy

## Hints
- Is it aligned?

## Tags
pwn,stack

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
    cd src
    make
    ```
- Jalankan:
    ```
    ./chall
    ```

## Notes
Tambahan informasi untuk soal, deployment, atau serangan yang mungkin terjadi pada service soal
lfi .env -> forge token -> command injection (gatau ini bekas bang nouxia)
