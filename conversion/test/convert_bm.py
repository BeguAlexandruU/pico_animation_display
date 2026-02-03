# convert_flipper_bm.py
# Usage: put your .bm frames in a folder and run this script.
# Output: raw 128x64 frames in 'output/' folder.

import os

# --- Configuration ---
INPUT_FOLDER = "animation3"   # folder with .bm files
OUTPUT_FOLDER = "output"        # folder to save raw 128x64 files
WIDTH = 128
HEIGHT = 64
EXPECTED_BYTES = WIDTH * HEIGHT // 8  # 1024

# Flipper Zero .bm decompression function (bit-level RLE)
def decompress_flipper_bm(data):
    """
    Decompress Flipper Zero 128x64 .bm file to 1024-byte raw frame.
    The .bm format is a Flipper-specific bit-RLE format.
    """
    out = bytearray()
    i = 0
    n = len(data)

    while i < n and len(out) < EXPECTED_BYTES:
        control = data[i]
        i += 1
        if control & 0x80:
            # high bit set -> repeated byte
            count = (control & 0x7F) + 1
            val = data[i]
            i += 1
            out.extend([val] * count)
        else:
            # high bit clear -> literal run
            count = (control & 0x7F) + 1
            out.extend(data[i:i+count])
            i += count

    if len(out) != EXPECTED_BYTES:
        raise ValueError(f"Decompressed length mismatch: got {len(out)}, expected {EXPECTED_BYTES}")

    # Convert MSB-left to LSB-left per byte for SSD1306/framebuf
    def reverse_byte(b):
        b = ((b & 0xF0) >> 4) | ((b & 0x0F) << 4)
        b = ((b & 0xCC) >> 2) | ((b & 0x33) << 2)
        b = ((b & 0xAA) >> 1) | ((b & 0x55) << 1)
        return b

    for j in range(len(out)):
        out[j] = reverse_byte(out[j])

    return out

# --- Prepare output folder ---
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# --- Process all .bm files ---
files = sorted([f for f in os.listdir(INPUT_FOLDER) if f.endswith(".bm")])
for idx, fname in enumerate(files):
    path = os.path.join(INPUT_FOLDER, fname)
    with open(path, "rb") as f:
        data = f.read()

    raw_frame = decompress_flipper_bm(data)

    # Save as raw 128x64 file
    out_name = f"frame{idx:03d}.raw"
    out_path = os.path.join(OUTPUT_FOLDER, out_name)
    with open(out_path, "wb") as f:
        f.write(raw_frame)

    print(f"Converted {fname} -> {out_name}")

print("All frames converted successfully.")
