# Writeup Stats

### Main idea
Overwrite _IO_list_all using FSOP to gain shell or call `system("sh\x00")`

### How
#### Phase 1
Program melakukan alokasi heap menggunakan fungsi `calloc`, yang mana fungsi tersebut akan `nullify` alokasi heap. Input pengguna disimpan dalam tipe data `double`. Alokasi heap bukan indexing, jadi hanya bisa mengakses 1 alokasi address dalam 1 waktu. Vulnerability ada pada looping input yang menggunakan `<=`, sehingga jika pengguna melakukan alokasi dalam jumlah ganjil ada overflow 8 bytes (1 angka dalam tipe data `double`)

#### Phase 2
Program akan mengalokasikan heap dengan ukuran 0x30 (fixed) dan dinamis tiap kali pengguna memberikan input. Karena `calloc` ngga menggunakan bins pada `tcache` untuk ekploitasi kita melakukan heap fengshui pada `fastbin`. Alokasikan sedemikian rupa agar ada 2 `fastbin` berurutan, kemudian kita overwrite size chunk `fastbin` kedua untuk enable `IS_MMAPPED` bit agar `calloc` tidak `nullify` chunk saat alokasi, kemudian agar tidak overwrite chunk dengan input `.`. Langsung show data, bisa dapet leak `heap` dan `libc` tinggal sesuaiin aja heap layoutnya. Untuk leak `libc` kita melakukan `fastbin` consolidation dengan cara membuat alokasi chunk  `> 0x400`. Setelah dapet leak, kita buat fake_file buat persiapan FSOP diakhir untuk dapet shell.

#### Phase 3
Atur ulang `fastbin` agar berurutan lagi, buat `barrier chunk` antara `fastbin` berurutan dan `fastbin` ukuran `0x30` yang digunakan untuk menyimpan `data_points` pointer yang menjadi target overwrite. Tambahkan `barrier chunk` diakhir sebelum `top chunk` agar tidak `wilderness chunk`. Lakukan `fastbin` consolidation lagi, alokasi chunk `> 0x400` yang isinya `0x150` yang nantinya digunakan untuk membuat `fake unsorted_bin` yang overlapping ke `fastbin 0x30` yang berisi data_points pointer. Lalu hitung offset ke data_points pointer, isi offset dengan `.` overwrite data_pointer dengan alamat `_IO_list_all - offset` agar index sesuai dengan inputan. Lalu isi `_IO_list_all` dengan alamat fake_file di heap. Kemudian exit

### Reference
- [calloc](https://www.synacktiv.com/publications/heap-tricks-never-get-old-insomnihack-teaser-2022.html)