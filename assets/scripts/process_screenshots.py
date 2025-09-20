#!/usr/bin/env python3
from PIL import Image
import os

def crop_instagram_grid(screenshot_path, output_prefix):
    """Crop a screenshot of Instagram grid into individual post images"""
    try:
        # Open the screenshot
        img = Image.open(screenshot_path)
        width, height = img.size

        print(f"Image size: {width}x{height}")

        # Instagram typically shows posts in a grid
        # Assuming a 3x2 grid (6 posts) for mobile view
        # We'll estimate the grid layout - this may need adjustment based on actual screenshot

        # Calculate approximate grid positions (these are estimates)
        # Typical Instagram mobile grid has some padding around edges
        padding_left = int(width * 0.05)  # 5% padding left
        padding_right = int(width * 0.05)  # 5% padding right
        padding_top = int(height * 0.15)   # 15% padding top (for header)
        padding_bottom = int(height * 0.1) # 10% padding bottom

        content_width = width - padding_left - padding_right
        content_height = height - padding_top - padding_bottom

        # 3 columns, 2 rows
        cols = 3
        rows = 2

        cell_width = content_width // cols
        cell_height = content_height // rows

        print(f"Grid: {cols}x{rows}, Cell size: {cell_width}x{cell_height}")

        # Crop each cell
        for row in range(rows):
            for col in range(cols):
                # Calculate crop box
                left = padding_left + (col * cell_width)
                top = padding_top + (row * cell_height)
                right = left + cell_width
                bottom = top + cell_height

                # Crop the image
                cropped = img.crop((left, top, right, bottom))

                # Convert to RGB if necessary (for JPEG saving)
                if cropped.mode == 'RGBA':
                    cropped = cropped.convert('RGB')

                # Save the cropped image
                output_filename = f"{output_prefix}_{row*cols + col + 1}.jpg"
                cropped.save(output_filename, 'JPEG', quality=95)
                print(f"Saved: {output_filename}")

        return True

    except Exception as e:
        print(f"Error processing image: {e}")
        return False

if __name__ == "__main__":
    # Process all available screenshots
    screenshot_files = [
        "Posnetek zaslona 2025–09–20 ob 19.18.06.png",
        "Posnetek zaslona 2025–09–20 ob 19.18.11.png",
        "Posnetek zaslona 2025–09–20 ob 19.18.16.png"
    ]

    processed_count = 0
    for i, screenshot_path in enumerate(screenshot_files):
        if os.path.exists(screenshot_path):
            prefix = f"gelato_{i+1}_post"
            crop_instagram_grid(screenshot_path, prefix)
            processed_count += 1
            print(f"Processed {screenshot_path} -> {prefix}_*.jpg")
        else:
            print(f"Screenshot not found: {screenshot_path}")

    print(f"Processing complete! Processed {processed_count} screenshots.")
