# Pico Animation Display

A comprehensive project for displaying animations on a Raspberry Pi Pico with a 128x64 OLED display. This project includes tools for converting Flipper device animations to PBM format and MicroPython code to display them on the Pico.

## Project Overview

This project allows you to:
- Convert bitmap animations from Flipper Zero format to PNG and PBM formats
- Display animations on a 128x64 SSD1306 OLED display connected to a Raspberry Pi Pico
- Manage multiple animations with metadata (frame order, frame rate)
- Navigate between animations with a physical button

## Project Structure

```
pico_animation_display/
├── conversion/    # Animation conversion tools (BM/PNG to PBM format)
├── pico/          # RPi Pico firmware and libraries
└── gifs/          # Reference GIF files and assets
```

## Hardware Requirements

- Raspberry Pi Pico (RP2040)
- SSD1306 128x64 OLED Display
- 1x Push Button (for navigation)
- I2C connections (SCL: GPIO 27, SDA: GPIO 26)
- Button pin (GPIO 8)

## Wiring Diagram

```
SSD1306 OLED Display:
  VCC   → Pico 3V3
  GND   → Pico GND
  SCL   → Pico GPIO 27
  SDA   → Pico GPIO 26

Button (Next Animation):
  One pin  → Pico GPIO 8
  Other pin → Pico GND
```

## Installation & Setup

### 1. Conversion Setup (PC)

Install dependencies for converting animations:

```bash
cd conversion
pip install -r requirements.txt
```

**Requirements:**
- Python 3.10+
- Pillow (image processing)

### 2. Pico Setup

1. Install MicroPython on your Pico
2. Upload the `pico/lib/` directory to the Pico
3. Upload `pico/main.py` to the Pico as `main.py`
4. Create a `manifest.txt` file on the Pico with animation paths
5. Upload animation files (PBM format) to the Pico

## Usage

### Converting Animations

1. Place your animation files in `conversion/input_dir/` (BM or PNG format)
2. Create/update `conversion/manifest.txt` with animation names:
   ```
   Name: AmongUs
   Name: FrankyTheGhost
   Name: HackingCat_inversed
   ```
3. Run the conversion script:
   ```bash
   cd conversion
   python main.py
   ```

### Manifest Format

Create a `manifest.txt` file in the animation directory with:

```
Name: AnimationName
```

Create a `meta.txt` file in each animation directory with:

```
Frames order: 0 1 2 3 4 5
Frame rate: 15
```

### Running on Pico

1. Press the button to load a random animation
2. The animation will loop with the specified frame rate
3. Press button again for a different animation

## Animation File Format

### PBM Format

Portable Bitmap (PBM) files are simple black & white image formats:
- Used for efficient storage on Pico
- 1-bit per pixel (maximum compression)
- Standard P4 format for binary PBM

### Meta File Format

Each animation directory must contain `meta.txt`:
- `Frames order:` - Space-separated frame indices (e.g., `0 1 2 3 4 5`)
- `Frame rate:` - Frames per second (e.g., `15`)

## Included Animations

The project includes a variety of pre-converted animations:
- **Flipper Zero themed**: Dolphin, Among Us, Hacking Cat
- **Games**: Kirby, Pikachu, Pokemon
- **Misc**: Nyan Cat, Pwnagotchi, Tunnel Rain, Infinite Spiral

## Available Libraries

The `pico/lib/` directory includes:
- `ssd1306.py` - OLED display driver (I2C)
- `picozero.py` - Button and GPIO utilities
- `imu.py` - IMU sensor support
- `nrf24l01.py` - NRF24L01 wireless module
- `vector3d.py` - 3D vector mathematics

## Configuration

### Pico Configuration

Edit the constants in `pico/main.py`:
```python
WIDTH = 128          # Display width
HEIGHT = 64          # Display height
ANIMATION_COUNT = 0  # Current animation index
```

### Display Configuration

- **I2C Bus**: Bus 1
- **SCL Pin**: GPIO 27
- **SDA Pin**: GPIO 26
- **I2C Frequency**: 400 kHz
- **Display Size**: 128x64 pixels

## Troubleshooting

### Display not showing animations
- Check I2C connections (SCL/SDA)
- Verify display is SSD1306 compatible
- Try adjusting I2C frequency in `main.py`

### Animations playing too fast/slow
- Adjust `Frame rate:` in `meta.txt`
- Check frame delay calculations in `animation_loop()`

### Button not responding
- Verify GPIO 8 connection
- Check button connection to GND

### Conversion errors
- Ensure PNG images are 128x64 pixels
- Verify Pillow is correctly installed
- Check manifest.txt format

## Optimization Tips

1. **Storage**: PBM format provides ~8x compression vs PNG on Pico
2. **Memory**: Load one frame at a time to minimize RAM usage
3. **Speed**: Use frame skipping for smooth animation on slower displays

## Future Improvements

- [ ] WiFi animation streaming
- [ ] Web interface for animation management
- [ ] Support for different display sizes

## License

This project includes animations from various sources. Please respect original artist attributions when using animations.

## References

- [Flipper Animation Guide](https://flipper.wiki/tutorials/Animation_guide_meta/Meta_settings_guide/)
- [Flipper Animation Manager](https://github.com/Ooggle/FlipperAnimationManager)
- [1-Bit OLED Art Gallery](https://www.moonbench.xyz/projects/1-bit-oled-art-gallery/)
- [Animations for Flipper Zero](https://github.com/Kf637/Animations-for-Flipper-Zero?tab=readme-ov-file)
- [FZ Graphics - Flipper Graphics Resources](https://github.com/Kuronons/FZ_graphics#links-of-interest--flipper-graphics)
- [Flipper Animation Reconstructor](https://github.com/SethPalmer3/FlipperAnimationReconstructor)
