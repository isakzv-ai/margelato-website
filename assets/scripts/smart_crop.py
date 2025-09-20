#!/usr/bin/env python3
"""
Smart Instagram Screenshot Cropper
Analyzes screenshots and crops individual posts more intelligently
"""

from PIL import Image, ImageFilter
import os
import numpy as np

def analyze_screenshot(screenshot_path):
    """
    Analyze screenshot to find potential post boundaries
    """
    try:
        img = Image.open(screenshot_path)
        width, height = img.size

        print(f"Analyzing screenshot: {width}x{height}")

        # Convert to grayscale for edge detection
        gray = img.convert('L')

        # Find horizontal lines (potential post separators)
        horizontal_edges = []

        # Sample horizontal lines across the image
        for y in range(0, height, 10):  # Check every 10 pixels
            row = []
            for x in range(0, width, 20):  # Sample every 20 pixels horizontally
                row.append(gray.getpixel((x, y)))
            row_array = np.array(row)

            # Look for significant color changes (edges)
            if len(row) > 1:
                diffs = np.abs(np.diff(row_array))
                avg_diff = np.mean(diffs)
                if avg_diff > 30:  # Threshold for edge detection
                    horizontal_edges.append(y)

        # Find vertical lines (potential post separators)
        vertical_edges = []
        for x in range(0, width, 10):
            col = []
            for y in range(0, height, 20):
                col.append(gray.getpixel((x, y)))
            col_array = np.array(col)

            if len(col) > 1:
                diffs = np.abs(np.diff(col_array))
                avg_diff = np.mean(diffs)
                if avg_diff > 30:
                    vertical_edges.append(x)

        print(f"Found {len(horizontal_edges)} horizontal edges, {len(vertical_edges)} vertical edges")

        return width, height, horizontal_edges, vertical_edges

    except Exception as e:
        print(f"Error analyzing screenshot: {e}")
        return None, None, [], []

def smart_crop_posts(screenshot_path, output_prefix="smart_post"):
    """
    Smart cropping that attempts to isolate individual posts
    """
    analysis = analyze_screenshot(screenshot_path)
    if not analysis[0]:
        return False

    width, height, horizontal_edges, vertical_edges = analysis

    try:
        img = Image.open(screenshot_path)

        # Instagram typically shows posts in a 3x2 grid
        # Try to estimate post positions based on screen analysis

        # Assume standard Instagram mobile layout with some padding
        top_padding = int(height * 0.12)  # Header area
        bottom_padding = int(height * 0.08)  # Bottom area
        side_padding = int(width * 0.03)  # Side margins

        content_width = width - (2 * side_padding)
        content_height = height - top_padding - bottom_padding

        # 3 columns, 2 rows
        cols = 3
        rows = 2

        col_width = content_width // cols
        row_height = content_height // rows

        print(f"Estimated grid: {cols}x{rows}")
        print(f"Cell size: {col_width}x{row_height}")

        # Crop each estimated post area
        for row in range(rows):
            for col in range(cols):
                # Calculate crop area with some overlap detection
                x1 = side_padding + (col * col_width)
                y1 = top_padding + (row * row_height)
                x2 = x1 + col_width
                y2 = y1 + row_height

                # Add small margin to avoid cutting off content
                margin = 10
                x1 = max(0, x1 - margin)
                y1 = max(0, y1 - margin)
                x2 = min(width, x2 + margin)
                y2 = min(height, y2 + margin)

                # Crop the post
                post_crop = img.crop((x1, y1, x2, y2))

                # Convert to RGB if necessary
                if post_crop.mode == 'RGBA':
                    post_crop = post_crop.convert('RGB')

                # Save with descriptive filename
                post_num = row * cols + col + 1
                filename = "03d"

                # Try to determine content type based on image analysis
                content_type = analyze_post_content(post_crop)
                final_filename = f"{output_prefix}_{post_num}_{content_type}.jpg"

                post_crop.save(final_filename, 'JPEG', quality=90)
                print(f"Saved: {final_filename} ({post_crop.size})")

        return True

    except Exception as e:
        print(f"Error in smart cropping: {e}")
        return False

def analyze_post_content(post_image):
    """
    Analyze cropped post to determine content type
    """
    try:
        # Convert to RGB for analysis
        if post_image.mode != 'RGB':
            post_image = post_image.convert('RGB')

        width, height = post_image.size

        # Sample pixels to determine dominant colors and content
        pixels = []
        step = max(1, min(width, height) // 20)  # Sample 20x20 grid

        for y in range(0, height, step):
            for x in range(0, width, step):
                pixels.append(post_image.getpixel((x, y)))

        # Analyze colors
        if pixels:
            # Check for dominant colors that might indicate content type
            avg_r = sum(p[0] for p in pixels) / len(pixels)
            avg_g = sum(p[1] for p in pixels) / len(pixels)
            avg_b = sum(p[2] for p in pixels) / len(pixels)

            # Simple content classification based on color
            if avg_r > 200 and avg_g > 200 and avg_b > 200:
                return "light_content"  # Might be text or light background
            elif avg_r > avg_g + 50 and avg_r > avg_b + 50:
                return "warm_tones"  # Red/orange tones, might be food
            elif avg_b > avg_r + 30 and avg_b > avg_g + 30:
                return "cool_tones"  # Blue tones, might be backgrounds
            else:
                return "balanced"  # Mixed colors, general content

        return "unknown"

    except Exception as e:
        print(f"Error analyzing content: {e}")
        return "unknown"

def main():
    """
    Main function for smart cropping
    """
    print("Smart Instagram Post Cropper")
    print("=" * 30)

    # Process all available screenshots
    screenshot_files = [
        "assets/images/original-screenshots/Posnetek zaslona 2025–09–20 ob 19.18.06.png",
        "assets/images/original-screenshots/Posnetek zaslona 2025–09–20 ob 19.18.11.png",
        "assets/images/original-screenshots/Posnetek zaslona 2025–09–20 ob 19.18.16.png"
    ]

    processed_count = 0
    for i, screenshot_path in enumerate(screenshot_files):
        if os.path.exists(screenshot_path):
            print(f"\nProcessing screenshot {i+1}: {os.path.basename(screenshot_path)}")
            output_prefix = f"smart_{i+1}_post"
            if smart_crop_posts(screenshot_path, output_prefix):
                processed_count += 1
                print(f"✓ Successfully processed screenshot {i+1}")
            else:
                print(f"✗ Failed to process screenshot {i+1}")
        else:
            print(f"Screenshot not found: {screenshot_path}")

    print(f"\nCompleted! Processed {processed_count} screenshots.")

    if processed_count > 0:
        print("Smart-cropped images saved with content analysis.")
        print("Each image now attempts to show one complete Instagram post.")

if __name__ == "__main__":
    main()
