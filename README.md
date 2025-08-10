# Video to ASCII Art Converter

Convert videos into high-quality ASCII art for terminal display using Python and OpenCV.

## Description

This project provides a Python script that takes a video file as input and converts each frame into clear, black and white ASCII art. The resulting ASCII art frames are displayed in real-time in your terminal, creating a unique retro-style visual experience. The conversion automatically adjusts to your terminal size and maintains the original video's frame rate for smooth playback.

## Features

- **Real-time video conversion** to ASCII art with proper timing
- **Full terminal width utilization** - automatically detects and uses your terminal dimensions
- **Speed control** - play videos faster or slower than original speed
- **High contrast black and white** ASCII characters for optimal clarity
- **Automatic frame rate detection** - maintains original video timing
- **Cross-platform compatibility** - works on Windows, macOS, and Linux
- **Keyboard interrupt support** - stop playback anytime with Ctrl+C

## Installation

1. Install the required dependencies:
   ```bash
   python3 -m pip install numpy opencv-python
   ```

2. Download the `ascii.py` script to your project directory.

## Usage

### Basic Usage
Convert a video to ASCII art at normal speed:
```bash
python ascii.py path_to_video.mp4
```

### Speed Control
Control playback speed using a multiplier:

- **2x speed** (twice as fast):
  ```bash
  python ascii.py path_to_video.mp4 2.0
  ```

- **0.5x speed** (half speed):
  ```bash
  python ascii.py path_to_video.mp4 0.5
  ```

- **5x speed** (5 times faster):
  ```bash
  python ascii.py path_to_video.mp4 5.0
  ```

### Examples
>###### For testing use the auroFarming.mp4 video in the current directory
```bash
# Convert Spongebob video at normal speed
python ascii.py auroFarming.mp4

# Convert with 3x speed
python ascii.py auroFarming.mp4 3.0

# Convert with 0.25x speed (slow motion)
python ascii.py auroFarming.mp4 0.25
```

## How It Works

1. **Terminal Detection**: Automatically detects your terminal dimensions for optimal display
2. **Frame Processing**: Converts each video frame to grayscale and maps brightness to ASCII characters
3. **Character Mapping**: Uses a carefully selected character set `" .:-=+*#%@"` from dark to light
4. **Real-time Display**: Outputs ASCII art directly to terminal with proper cursor positioning
5. **Timing Control**: Maintains original video frame rate or applies speed multiplier for custom playback

## Character Set

The ASCII conversion uses this character set, ordered from darkest to lightest:
```
" .:-=+*#%@"
```

- ` ` (space) = darkest areas
- `.` = very dark areas  
- `:` = dark areas
- `-` = medium-dark areas
- `=` = medium areas
- `+` = medium-light areas
- `*` = light areas
- `#` = very light areas
- `%` = bright areas
- `@` = brightest areas

## Technical Details

- **Dependencies**: NumPy for array operations, OpenCV for video processing
- **Terminal Support**: Full ANSI escape sequence support for cursor positioning
- **Memory Efficient**: Processes frames one at a time without storing the entire video
- **Error Handling**: Graceful handling of missing files, invalid video formats, and user interrupts

## Troubleshooting

- **Video not playing**: Ensure the video file exists and is in a supported format (MP4, AVI, MOV, etc.)
- **Slow performance**: Try reducing the speed multiplier or check if your terminal supports the required features
- **Display issues**: Ensure your terminal supports ANSI escape sequences and has sufficient dimensions

## Contributing

Contributions are welcome! Feel free to fork this repository, make improvements, and submit a pull request. Some areas for enhancement:
- Additional character sets for different visual styles
- Audio support or synchronization
- Export to text files
- Web interface

---

**Note**: This tool works best in terminals with good Unicode support and sufficient dimensions. For optimal results, use a modern terminal emulator with at least 80x24 character dimensions.