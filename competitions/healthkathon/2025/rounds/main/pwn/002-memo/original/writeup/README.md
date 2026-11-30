# Writeup Memo

### Main idea
Overwrite return address using ROP chain to read `flag-4a8d947013aa14abd68fb42b06f656b2.txt` file

### How
#### Phase 1
Untuk alokasi memo dan modifikasi memo program menggunakan fungsi `realloc()` yang mana fungsi tersebut memiliki 3 karakteristik dalam mengalokasikan heap (lebih lengkap cek referensi). Pada fungsi `modify` ada `off-by-null` yang bisa digunakan untuk overwrite next chunk size. Pastikan next chunk size freed (nibble 0x00 bukan 0x01) agar tidak error double free().

#### Phase 2
Untuk leaks address, kita perlu memanfaatkan `memcpy()` yang akan dipanggil oleh `realloc()` karena input menggunakan fungsi `fgets()` yang selalu menambah `null` jadi mustahil untuk melakukan leaks. Untuk membuat heap chunk menyimpan address `heap` atau `libc`, pertama kita perlu membuat chunk besar (> 0x500), kemudian free chunk itu dengan cara `realloc()` dengan ukuran lebih besar agar tercipt unsorted bin yang menyimpan address. Itung jarak ke address yang mau kita leak, pastikan ukurannya kelipatan 0x00-0x8 (misal 0x100, 0x200) karena actual heap chunk size allocated-0x8 (8 bytes untuk header size).

Buat 2 heap chunk berurutan, chunk-1 akan digunakan untuk overwrite size chunk-2. Ukuran size chunk-2 gampangnya jarak address yang mau dileak +0x38 kemudian isi dengan `A` atau `0x41` sebanyak jarak address yang mau dileak +1

Setelah overwrite size chunk-2, free chunk-2 agar allocated ke unsorted bin yang memilki address heap/libc.

#### Phase 3
Setelah dapet heap dan libc leaks, kita masih perlu leak stack address. Caranya kita buat `fake_file` fungsi `environ` di libc ke `stdout`. Setelah dapet leak stack hitung offset ke return address. Untuk bisa overwrite return address dengan ROP chain kita perlu melakukan tcache poisoning. Untuk membuat tcache poisoning kita bisa buat chunk seukuran Task struct (0x50) lalu isi `A*48` + `target address` karena pada fungsi `addMemo` melakukan `realloc(content-address,ukuran)` yang mana jika addressnya tidak `null` maka old address yaitu `target address` yang sudah kita buat. Karena program ada mitigasi seccomp yang membatasi syscall `execve` dan `fork` untuk spawning shell, kita perlu membuat ROP chain ORW. ROP chain pertama untuk mengetahui nama file `flag` menggunakan syscall `open`,`getdents`, `write`. Lalu ROP chain kedua menggunakan syscall `open`,`read`,`write` untuk membaca isi file `flag`.

### Reference
- [once upon a realloc](http://tukan.farm/2016/11/03/once-upon-a-realloc/)