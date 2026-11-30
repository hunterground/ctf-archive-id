import os
import zipfile
from PIL import Image, ImageDraw, ImageFont

img_size = 500
main_img = Image.new('RGB', (img_size, img_size), color=(25, 25, 25))
draw = ImageDraw.Draw(main_img)

message = (
    "GREAT JOB!\n"
    "You solved the puzzle.\n\n"
    "Here is your next step:\n\n"
    "compfest.link/secretAudio\n"
)

draw.text((30, 80), message, fill=(0, 255, 0))
grid_size = 20
tile_size = img_size // grid_size
output_dir = "temp_tiles"
os.makedirs(output_dir, exist_ok=True)

print("Sedang memotong gambar menjadi 400 tile puzzle...")
tile_files = []
for row in range(grid_size):
    for col in range(grid_size):
        box = (col * tile_size, row * tile_size, (col + 1) * tile_size, (row + 1) * tile_size)
        tile = main_img.crop(box)
        
        filename = f"tile_{row:02d}_{col:02d}.png"
        filepath = os.path.join(output_dir, filename)
        tile.save(filepath)
        tile_files.append(filepath)

zip_filename = "tiles.zip"
print(f"Mengemas potongan gambar ke dalam '{zip_filename}'...")
with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for file in tile_files:
        zipf.write(file, os.path.basename(file))

for file in tile_files:
    os.remove(file)
if os.path.exists(output_dir):
    os.rmdir(output_dir)

print(f"Berhasil! Berkas '{zip_filename}' siap disisipkan ke dalam dokumen PDF.")