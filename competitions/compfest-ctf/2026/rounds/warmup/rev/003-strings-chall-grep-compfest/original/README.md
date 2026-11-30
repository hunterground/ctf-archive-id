# strings chall | grep -a "COMPFEST18"

by kannrisha

---

## Flag

```
COMPFEST18{sur3ly_y0u_gu7s_d1dn7_str1ng5_gr3p_th15_g0_5tr1ngs_ch4lls_r1gh7???_anyw4y_h3r3s_s0me_l0ng_h4sh_c0z1_kn0w_y0u_d3fin3tely_used_4_scr1p7_bd433066e53ec3de10a6032fc6f1db48712ae92af39eef49d79268d29d1534042536072a53f3bcfe64a2e158bf3b3236a9165b230fd2c06adbdfde2701cded8a}
```

## Description
where did my null terminators **Go**??

## Hints
* hint 1
* hint 2
* hint dst.

## Tags
Tags dari soal pisahkan koma (e.g: tags1, tags2, tags3)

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
Adapted from [The ACE Undip 2024](https://github.com/adzkyyy/ace-ctf-2024/tree/main/quals/reverse/alpha_lang)