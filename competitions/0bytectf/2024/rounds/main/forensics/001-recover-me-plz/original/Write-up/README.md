# Write-up

1. Decrypt semua data directory-nya dengan AES 128 ECB (key ada di nakedransom.py)
2. Jika sudah di-decrypt, supaya dapat login ke database tanpa kredensial bisa mengikuti tutorial ini <https://stackoverflow.com/questions/10845998/i-forgot-the-password-i-entered-during-postgresql-installation>
3. Jalanin service PostgreSQL, database diarahkan ke data directory yang sudah di-decrypt (bisa pakai docker)
  ```yaml
  version: '3'

  services:
    postgresql-db:
      image: postgres:16.3
      container_name: postgresql-db
      volumes:
        - ./var/lib/postgresql/data:/var/lib/postgresql/data
      restart: unless-stopped
  ```
4. Ke table `yourelookingfor`
  ```sql
  SELECT * FROM yourelookingfor;
  ```
  ```
  bs64
  ----
  MGJ5dGVDVEZ7VGg0TmtfeTB1X2Ywcl9SM2MwdjNyMW5nX015X1ByM2MxMHU1X0Q0dDRCNHMzX0gzaDNoM30=
  ```
