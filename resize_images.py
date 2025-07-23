# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "pillow",
# ]
# ///

import io
import os

from PIL import Image

# Config
TARGET_DIR = "./files"  # Change this to your target directory
TARGET_SIZE_KB = 800
SUPPORTED_EXTENSIONS = ('.jpg', '.jpeg', '.png')

def get_image_files(directory):
    """Yield full paths to supported image files in the directory tree recursively."""
    for root, _, files in os.walk(directory):
        for filename in files:
            if filename.lower().endswith(SUPPORTED_EXTENSIONS):
                yield os.path.join(root, filename)

def get_file_size_kb(path):
    return os.path.getsize(path) / 1024

def compress_image_to_target(input_path, output_path, target_kb):
    with Image.open(input_path) as img:
        img = img.convert("RGB")  # Ensures compatibility
        quality = 95
        width, height = img.size
        attempt = 0

        while True:
            buffer = io.BytesIO()
            img.save(buffer, format="JPEG", quality=quality, optimize=True)
            size_kb = len(buffer.getvalue()) / 1024

            if size_kb <= target_kb or (quality <= 10 and width < 100 and height < 100):
                with open(output_path, "wb") as f:
                    f.write(buffer.getvalue())
                break

            # Decrease quality and scale down image
            quality -= 5
            width = int(width * 0.9)
            height = int(height * 0.9)
            img = img.resize((width, height), Image.LANCZOS)
            attempt += 1

            if attempt > 20:
                print(f"⚠️  Giving up on {input_path} after too many attempts")
                break

def main():
    for path in get_image_files(TARGET_DIR):
        size_kb = get_file_size_kb(path)
        if size_kb <= TARGET_SIZE_KB:
            print(f"✅ {os.path.relpath(path, TARGET_DIR)} is already under {TARGET_SIZE_KB} KB")
            continue

        print(f"🔧 Compressing {os.path.relpath(path, TARGET_DIR)} ({int(size_kb)} KB)...")
        compress_image_to_target(path, path, TARGET_SIZE_KB)
        new_size = get_file_size_kb(path)
        print(f"   ➤ New size: {int(new_size)} KB")

if __name__ == "__main__":
    main()
