import os
import time
from multiprocessing import Pool
from PIL import Image

os.makedirs("inputs", exist_ok=True)
os.makedirs("processed", exist_ok=True)

for i in range(10):
    Image.new("RGB", (1200, 1200), "pink").save(f"inputs/img_{i}.jpg")

files = [f for f in os.listdir("inputs") if f.endswith(".jpg")]

def process_image(f):
    img = Image.open(f"inputs/{f}")
    img = img.transpose(Image.Transpose.ROTATE_90)
    img = img.resize((800, 600), Image.Resampling.LANCZOS)
    img = img.convert("L")
    img.save(f"processed/out_{f}")

if __name__ == "__main__":
    start = time.time()
    for file in files:
        process_image(file)
    print(f"Последовательная обработка: {time.time() - start:.4f} сек")
    
    start = time.time()
    with Pool() as pool:
        pool.map(process_image, files)
    print(f"Параллельная обработка: {time.time() - start:.4f} сек")