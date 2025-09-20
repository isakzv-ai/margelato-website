#!/usr/bin/env python3
"""
Logo Enhancement and Cropping Script
Makes the Margelato logo clearer and crops to text only
"""

from PIL import Image, ImageFilter, ImageEnhance
import os

def enhance_logo():
    """
    Enhance the logo by improving contrast, brightness, and cropping to text
    """
    logo_path = "../images/logo/logo.jpg"
    if not os.path.exists(logo_path):
        print("Logo file not found. Please ensure logo.jpg is in assets/images/logo/")
        return

    try:
        # Open the logo
        logo = Image.open(logo_path)
        print(f"Original logo size: {logo.size}")
        print(f"Original logo mode: {logo.mode}")

        # Convert to RGB if necessary
        if logo.mode != 'RGB':
            logo = logo.convert('RGB')

        # Enhance contrast and brightness
        enhancer = ImageEnhance.Contrast(logo)
        logo = enhancer.enhance(1.3)  # Increase contrast by 30%

        enhancer = ImageEnhance.Brightness(logo)
        logo = enhancer.enhance(1.1)  # Increase brightness by 10%

        # Sharpen the image
        logo = logo.filter(ImageFilter.UnsharpMask(radius=1, percent=150, threshold=3))

        # Try to crop to text area (this is a basic approach - may need manual adjustment)
        # Convert to grayscale for edge detection
        gray = logo.convert('L')

        # Get bounding box of non-white areas (assuming white background)
        bbox = gray.getbbox()

        if bbox:
            # Add some padding
            padding = 20
            bbox = (
                max(0, bbox[0] - padding),
                max(0, bbox[1] - padding),
                min(logo.width, bbox[2] + padding),
                min(logo.height, bbox[3] + padding)
            )

            logo = logo.crop(bbox)
            print(f"Cropped logo size: {logo.size}")

        # Save enhanced version
        enhanced_path = "../images/logo/logo_enhanced.jpg"
        logo.save(enhanced_path, 'JPEG', quality=95)
        print(f"✓ Enhanced logo saved as: {enhanced_path}")

        # Also save a version optimized for web
        web_path = "../images/logo/logo_web.jpg"
        if logo.width > 400:
            ratio = 400 / logo.width
            new_height = int(logo.height * ratio)
            web_logo = logo.resize((400, new_height), Image.Resampling.LANCZOS)
        else:
            web_logo = logo

        web_logo.save(web_path, 'JPEG', quality=85, optimize=True)
        print(f"✓ Web-optimized logo saved as: {web_path}")

        print("\nNext steps:")
        print("1. Check the enhanced logo files")
        print("2. If cropping needs adjustment, manually crop the image")
        print("3. Update the HTML to use logo_enhanced.jpg or logo_web.jpg if needed")

    except Exception as e:
        print(f"Error processing logo: {e}")

if __name__ == "__main__":
    print("Margelato Logo Enhancement Tool")
    print("=" * 30)
    enhance_logo()
