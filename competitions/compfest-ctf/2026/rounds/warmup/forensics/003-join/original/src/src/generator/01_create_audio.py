import numpy as np
from scipy.io.wavfile import write
from PIL import Image, ImageDraw, ImageFont

flag_text = "compfest.link/wokkkkkk"
width, height = 400, 100
image = Image.new('L', (width, height), 0)
draw = ImageDraw.Draw(image)
draw.text((10, 35), flag_text, fill=255)

sample_rate = 44100
duration = 10.0
time = np.linspace(0, duration, int(sample_rate * duration))
audio_data = np.zeros_like(time)

min_freq, max_freq = 1000, 8000
img_array = np.array(image)

for y in range(height):
    freq = min_freq + (height - 1 - y) * (max_freq - min_freq) / height
    for x in range(width):
        if img_array[y, x] > 128:
            start_idx = int((x / width) * len(time))
            end_idx = int(((x + 1) / width) * len(time))
            audio_data[start_idx:end_idx] += np.sin(2 * np.pi * freq * time[start_idx:end_idx])

audio_data = audio_data / np.max(np.abs(audio_data)) * 32767
write("joined.wav", sample_rate, audio_data.astype(np.int16))