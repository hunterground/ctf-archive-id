# Writeup Vault

### Main idea
Gain shell with overwrite _IO_list_all using FSOP

### How
#### Phase 1
Ada bug array out-of-bound, jadi kita bisa write-what-where sesukanya. Tapi karena semua security settings ON kita perlu leaks semuanya. Ukuran struct 0x10 bytes * 2 jadi perlu adjustment. Input pake `read()` jadi ngga ada nullbyte, gampang buat leak apa aja.

#### Phase 2
Leaks libc dari GOT, lalu leaks PIE somewhere above GOT. Lalu karena loop cuma 5 kali, kita perlu leak STACK untuk overwrite loop_value agar bisa unlimited loop. Leak stack bisa dari `libc('environ')`.

#### Phase 3
Setelah bisa loop sepuasnya, karena program ngga akan return, untuk dapet shell kita bisa bikin fake_file lalu overwrite _IO_list_all.

### Additional Notes
Pendekatan lain, sepertinya bisa juga overwrite `strlen()` di libc GOT jadi `system()` tapi belum coba.