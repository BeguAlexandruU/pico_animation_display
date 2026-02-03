from converter import convert_bm_to_png
import re
import os
from PIL import Image

def convert_png_to_pbm(directory_path):
    for filename in os.listdir(directory_path):
        if filename.endswith(".png"):
            png2pbm(os.path.join(directory_path, filename))

def png2pbm(input_path):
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

def delete_files_extension(directory_path, extension):
    for filename in os.listdir(directory_path):
        if filename.endswith(extension):
            file_path = os.path.join(directory_path, filename)
            delete_file(file_path)

def delete_file(filename):
    """
    Deletes a file by name if it exists.
    """
    try:
        if os.path.exists(filename):
            os.remove(filename)
            print(f"Deleted file: {filename}")
        else:
            print(f"File not found: {filename}")
    except PermissionError:
        print(f"Permission denied: {filename}")
    except Exception as e:
        print(f"Error deleting file '{filename}': {e}")

if __name__ == "__main__":
    
    manifest_path = "manifest.txt"
    input_dir = "./input_dir/"
    
    
    # Input text (you can also load it from a file)
    with open(manifest_path, "r", encoding="utf-8") as f:
        data = f.read()

    # Use regex to extract all "Name:" fields
    directory_list = re.findall(r'^Name:\s*(.+)$', data, re.MULTILINE)

    # Print the array
    #print(directory_list)

    converted_count = 0
    failed_count = 0

    for directory_path in directory_list:
        directory_path = input_dir + directory_path
        
        # Test if directory exists
        if not os.path.isdir(directory_path):
            print(f"❌ Directory not found: {directory_path}")
            failed_count += 1
            continue
        
        try:
            # convert bm -> png
            convert_bm_to_png(directory_path)
          
            # convert png -> pbm
            convert_png_to_pbm(directory_path)
            
            # delete png files
            delete_files_extension(directory_path, ".png")
        
            # delete bm files
            delete_files_extension(directory_path, ".bm")
            
            converted_count += 1
        except Exception as e:
            print(f"❌ Error processing {directory_path}: {e}")
            failed_count += 1
    
    # Summary
    print("\nConversion Summary:")
    print(f" - Converted: {converted_count}")
    print(f" - Failed: {failed_count}")
    print("All done!")
    
  
  