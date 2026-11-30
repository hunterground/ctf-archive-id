memory_dump.enc → dump RAM terenkripsi (AES-256-CBC, IV di 16 byte awal)
pagefile_fragment.bin → bagian pertama kunci (fragA) yang di-obfuscate melalui zlib compress → reverse → base32
hiber_fragment.bin → bagian kedua kunci (fragB) terbagi menjadi potongan 4 byte yang di-XOR dengan kunci kecil berbeda

Note :
1. Find FragA "grep -aoE 'fragment:[A-Z2-7]+' pagefile_fragment.bin"
2. Find FragB "grep -aoE 'HFRAG[0-9]{2}:[0-9a-fA-F]{2}:[0-9a-fA-F]+' hiber_fragment.bin"
3. Sample untuk decrypt
key = fragA + fragB
from Crypto.Cipher import AES
data = open('memory_dump.enc','rb').read()
iv, ct = data[:16], data[16:]
pt = AES.new(key, AES.MODE_CBC, iv).decrypt(ct)
Hapus PKCS7 padding, lalu cari flag:
strings pt | grep -o 'BPJS{[^}]\+}'


# Hibernate
> by @Ryoh

# Description
My computer is in hibernation mode.

# Flag
```
BPJS{F0r3nsics_1ts_fun_XD}
```
