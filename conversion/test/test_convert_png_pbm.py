from PIL import Image
import sys
import os

def png_to_pbm(input_path):
    # Open the PNG image
    img = Image.open(input_path).convert("1")  # Convert to 1-bit black & white

    # Check size
    if img.size != (128, 64):
        print(f"⚠️ Warning: Image size is {img.size}, expected 128x64")

    # Default output path if not specified
    
    output_path = os.path.splitext(input_path)[0] + ".pbm"

    # Save as PBM
    img.save(output_path, format="PPM")  # Pillow uses "PPM" but saves PBM automatically for 1-bit
    print(f"✅ Saved PBM: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python png_to_pbm.py <input.png> [output.pbm]")
        sys.exit(1)

    input_file = sys.argv[1]

    png_to_pbm(input_file)
