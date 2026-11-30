import os

cover_image_path = "assets/ikut.jpeg"
zip_payload_path = "tiles.zip"
output_dir = "dist"
output_challenge_path = os.path.join(output_dir, "challenge_shattered.jpg")

os.makedirs(output_dir, exist_ok=True)

if not os.path.exists(cover_image_path):
    raise FileNotFoundError(f"File cover tidak ditemukan di: {cover_image_path}")
if not os.path.exists(zip_payload_path):
    raise FileNotFoundError(f"File payload ZIP tidak ditemukan di: {zip_payload_path}")

print("Sedang menggabungkan cover JPEG dengan payload ZIP...")

with open(cover_image_path, "rb") as f_cover:
    cover_bytes = f_cover.read()

with open(zip_payload_path, "rb") as f_zip:
    zip_bytes = f_zip.read()

with open(output_challenge_path, "wb") as f_out:
    f_out.write(cover_bytes)
    f_out.write(zip_bytes)

print(f"Berhasil! Soal final siap dirilis: '{output_challenge_path}'")
print(f"Ukuran file final: {os.path.getsize(output_challenge_path) / 1024:.2f} KB")