# FlipperAnimationReconstructor

A Python tool that converts bitmap animations ( Flipper format ) to PNG and PBM formats for 128x64 display devices.

## Features

- Convert BM (bitmap) files to PNG
- Convert PNG to PBM (portable bitmap) format
- Batch process multiple animation directories
- Track conversion success/failure statistics
- Validate image dimensions (128x64)
- Automatic cleanup of temporary files

## Prerequisites

- Python 3.10+
- pip or pyenv for environment management

## Installation

### Option 1: Using pyenv (Recommended)

```bash
# Install pyenv (if not already installed)
# On Windows: choco install pyenv-win
# On macOS: brew install pyenv
# On Linux: see https://github.com/pyenv/pyenv#installation

# Install Python 3.10.0
pyenv install 3.10.0

# Set local Python version
pyenv local 3.10.0

# Install dependencies
pip install -r requirements.txt
```

### Option 2: Using pip with virtual environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

1. **Prepare your animation directories** in the `dolphin_selected_min/` folder with BM and metadata files.

2. **Update manifest.txt** with the directories you want to process:
   ```
   Name: AmongUs
   Name: FrankyTheGhost
   Name: HackingCat_inversed
   ```

3. **Run the converter**:
   ```bash
   python main.py
   ```

The script will:
- Read animation directories from `manifest.txt`
- Convert BM files to PNG format
- Convert PNG files to PBM format
- Validate image dimensions (128x64)
- Remove temporary PNG and BM files
- Display conversion statistics

## Configuration

### manifest.txt
List the animation directories you want to process, one per line:
```
Name: DirectoryName1
Name: DirectoryName2
Name: DirectoryName3
```

### Input Format
Each animation directory should contain:
- BM bitmap files (frame_0.bm, frame_1.bm, etc.)
- `meta.txt` metadata file

### Output Format
After conversion, directories will contain:
- PBM files (frame_0.pbm, frame_1.pbm, etc.)
- `meta.txt` metadata file


## Troubleshooting

### ❌ Directory not found
- Check that directory names in `manifest.txt` match exactly (case-sensitive)
- Verify directories exist in `input_dir/`

### ⚠️ Warning: Image size is different
- Images should be 128x64 pixels
- The conversion will still proceed but may not display correctly

## Dependencies

- **Pillow** (PIL) - Image processing library for PNG/PBM conversion
