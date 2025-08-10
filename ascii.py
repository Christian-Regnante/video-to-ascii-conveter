# python3 pip install numpy opencv-python
import numpy as np
import cv2
import sys

# Constants for terminal dimensions and aspect ratio
import os

# Get terminal size
try:
    terminal_size = os.get_terminal_size()
    WIDTH = terminal_size.columns
    HEIGHT = terminal_size.lines - 2  # Leave some space for status
except:
    WIDTH = 120  # Fallback width
    HEIGHT = 30  # Fallback height

# Character set for ASCII art (from dark to light)
CHARSET = " .:-=+*#%@"


def rgb_to_brightness(r, g, b):
    """Convert RGB to brightness value (0-255)"""
    return int(0.299 * r + 0.587 * g + 0.114 * b)


def convert_img(img):
    """Convert RGB image to text with black and white ASCII art"""
    lines = []

    for row in img:
        line = ""
        for color in row:
            color = np.round(color).astype(int)
            b, g, r = color[0], color[1], color[2]

            # Calculate brightness and map to character
            brightness = rgb_to_brightness(r, g, b)
            char_idx = min(len(CHARSET) - 1, brightness * len(CHARSET) // 256)
            char = CHARSET[char_idx]

            # Simple black and white mapping
            line += char

        line += "\n"
        lines.append(line)

    # Move cursor to top left to prevent rolling effect
    lines.append(f"\u001b[{WIDTH}D\u001b[{HEIGHT + 1}A")
    return "".join(lines)


def main():
    """Main function for video to ASCII conversion"""
    if len(sys.argv) < 2:
        print("Usage: python ascii.py <video_file> [speed_multiplier]")
        print("Example: python ascii.py spongebob.mp4")
        print("Example: python ascii.py spongebob.mp4 2.0  (2x speed)")
        print("Example: python ascii.py spongebob.mp4 0.5  (0.5x speed)")
        return

    # Get speed multiplier (default is 2.0 = normal speed)
    speed_multiplier = 2.0  # Increased speed to match the original video

    # Get speed multiplier from command line argument
    if len(sys.argv) >= 3:
        try:
            speed_multiplier = float(sys.argv[2])
            if speed_multiplier <= 0:
                print("Error: Speed multiplier must be positive")
                return
        except ValueError:
            print("Error: Speed multiplier must be a number")
            return

    video_path = sys.argv[1]

    # Check if video file exists
    if not cv2.os.path.exists(video_path):
        print(f"Error: Video file '{video_path}' not found.")
        return

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print(f"Error: Could not open video file '{video_path}'")
        return

    print(f"Converting video: {video_path}")
    print(f"Terminal size: {WIDTH}x{HEIGHT}")
    print("Press Ctrl+C to stop")
    print("-" * 50)

    try:
        # Get video properties for proper timing
        fps = cap.get(cv2.CAP_PROP_FPS)
        frame_delay = 1.0 / fps if fps > 0 else 0.033  # Default to 30fps if can't detect

        # Apply speed multiplier
        adjusted_delay = frame_delay / speed_multiplier

        print(f"Video FPS: {fps:.2f}")
        print(f"Original frame delay: {frame_delay*1000:.1f}ms")
        print(f"Speed multiplier: {speed_multiplier}x")
        print(f"Adjusted frame delay: {adjusted_delay*1000:.1f}ms")

        while True:
            ret, frame = cap.read()

            if not ret:
                break

            # Resize frame to fit terminal
            img = cv2.resize(frame, (WIDTH, HEIGHT))

            # Convert and display
            ascii_art = convert_img(img)
            print(ascii_art, end='', flush=True)

            # Use adjusted timing for speed control
            if adjusted_delay > 0:
                import time
                time.sleep(adjusted_delay)

    except KeyboardInterrupt:
        print(f"\nConversion stopped by user")
    finally:
        cap.release()
        print(f"\nVideo conversion completed")


if __name__ == "__main__":
    main()
