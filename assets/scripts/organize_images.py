#!/usr/bin/env python3
"""
Image Organization Script for Margelato Website
Helps organize and optimize images for the website
"""

import os
import shutil
from PIL import Image
import glob

def organize_images():
    """
    Organize images into appropriate folders and optimize them
    """
    base_dir = "assets/images"
    flavors_dir = os.path.join(base_dir, "flavors")
    other_dir = os.path.join(base_dir, "other")

    # Create directories if they don't exist
    os.makedirs(flavors_dir, exist_ok=True)
    os.makedirs(other_dir, exist_ok=True)

    print("Image Organization Script for Margelato")
    print("=" * 40)

    # Check for images in the folders
    flavors_images = glob.glob(os.path.join(flavors_dir, "*.jpg")) + glob.glob(os.path.join(flavors_dir, "*.png"))
    other_images = glob.glob(os.path.join(other_dir, "*.jpg")) + glob.glob(os.path.join(other_dir, "*.png"))

    print(f"Found {len(flavors_images)} images in flavors folder")
    print(f"Found {len(other_images)} images in other folder")

    if flavors_images or other_images:
        print("\nOrganizing images...")

        # Copy flavors images to processed folder with proper naming
        for i, img_path in enumerate(flavors_images[:5]):  # Use first 5 flavor images
            try:
                # Optimize image
                img = Image.open(img_path)
                if img.mode != 'RGB':
                    img = img.convert('RGB')

                # Resize for web (max 800px width)
                if img.width > 800:
                    ratio = 800 / img.width
                    new_height = int(img.height * ratio)
                    img = img.resize((800, new_height), Image.Resampling.LANCZOS)

                # Save optimized version
                filename = f"flavor_{i+1}.jpg"
                output_path = os.path.join(base_dir, "processed-images", filename)
                img.save(output_path, 'JPEG', quality=85, optimize=True)

                print(f"✓ Processed flavor image: {filename}")

            except Exception as e:
                print(f"✗ Error processing {img_path}: {e}")

        # Copy other images to appropriate sections
        for i, img_path in enumerate(other_images[:10]):  # Use first 10 other images
            try:
                img = Image.open(img_path)
                if img.mode != 'RGB':
                    img = img.convert('RGB')

                # Resize for web
                if img.width > 800:
                    ratio = 800 / img.width
                    new_height = int(img.height * ratio)
                    img = img.resize((800, new_height), Image.Resampling.LANCZOS)

                # Categorize based on filename or just use as general images
                filename = f"general_{i+1}.jpg"
                output_path = os.path.join(base_dir, "processed-images", filename)
                img.save(output_path, 'JPEG', quality=85, optimize=True)

                print(f"✓ Processed general image: {filename}")

            except Exception as e:
                print(f"✗ Error processing {img_path}: {e}")

        print("\n✓ Image organization complete!")
        print("Images have been optimized and saved to assets/images/processed-images/")

    else:
        print("\nNo images found in flavors/ or other/ folders.")
        print("Please add your images to these folders and run this script again.")
        print("\nInstructions:")
        print("- Put flavor-related images in assets/images/flavors/")
        print("- Put other general images in assets/images/other/")
        print("- Supported formats: JPG, PNG")

def get_instagram_images_instructions():
    """
    Provide instructions for getting images from Instagram
    """
    print("\n" + "="*50)
    print("HOW TO GET IMAGES FROM INSTAGRAM (The Right Way)")
    print("="*50)

    print("""
🎯 BEST METHODS FOR GETTING INSTAGRAM IMAGES:

1. 📱 OFFICIAL INSTAGRAM EXPORT:
   - Go to Instagram.com → Settings → Privacy & Security → Data Download
   - Request your data download (takes 1-3 days)
   - Get ALL your photos in high quality

2. 🖥️ BROWSER DEVELOPER TOOLS:
   - Open Instagram in Chrome/Firefox
   - Right-click → Inspect (F12)
   - Go to Network tab
   - Scroll through your profile
   - Look for image URLs ending in .jpg (high quality)

3. 📸 SCREENSHOT + CROP (Last Resort):
   - Take screenshots of your Instagram grid
   - Use our smart_crop.py script (better than manual cropping)
   - But this gives lower quality images

4. 🔗 INSTAGRAM MEDIA DOWNLOADER TOOLS:
   - Use online tools like:
     • instadownloader.org
     • saveinsta.app
     • storiesig.com
   - Paste your Instagram profile URL
   - Download all images at once

5. 📋 MANUAL DOWNLOAD:
   - Open each Instagram post
   - Right-click image → Save Image As
   - Rename files systematically (post_001.jpg, post_002.jpg, etc.)

🚫 AVOID:
- Screenshotting entire pages (low quality)
- Third-party apps that violate Instagram's terms
- Bulk downloaders that might get you banned

💡 PRO TIP:
Use the official Instagram data export for the highest quality images!
This gives you all your original photos in full resolution.
""")

if __name__ == "__main__":
    organize_images()
    get_instagram_images_instructions()
