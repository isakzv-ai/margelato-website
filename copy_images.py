#!/usr/bin/env python3
"""
Simple script to copy user's images to the website
"""

import shutil
import os

def copy_user_images():
    """Copy images from user's folders to website"""

    # Define source and destination paths
    source_other = "/Users/isakzvegelj/Documents/sličice/medija/otherimages"
    source_flavors = "/Users/isakzvegelj/Documents/sličice/medija/flavors"
    dest_dir = "assets/images/processed-images"

    print("🔄 Copying your images to the website...")
    print(f"📁 Source otherimages: {source_other}")
    print(f"📁 Source flavors: {source_flavors}")
    print(f"📁 Destination: {dest_dir}")
    print()

    # Check if destination exists
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir, exist_ok=True)
        print(f"✓ Created destination directory: {dest_dir}")

    # Copy other images
    if os.path.exists(source_other):
        other_files = [f for f in os.listdir(source_other) if f.endswith('.png')]
        print(f"📸 Found {len(other_files)} images in otherimages folder")

        if len(other_files) >= 1:
            # Copy first image as hero
            src = os.path.join(source_other, other_files[0])
            dest = os.path.join(dest_dir, "hero_image_1.png")
            shutil.copy2(src, dest)
            print(f"✓ Copied {other_files[0]} → hero_image_1.png")

        if len(other_files) >= 2:
            # Copy second image as about
            src = os.path.join(source_other, other_files[1])
            dest = os.path.join(dest_dir, "about_image_1.png")
            shutil.copy2(src, dest)
            print(f"✓ Copied {other_files[1]} → about_image_1.png")
    else:
        print("❌ otherimages folder not found")

    # Copy flavor images
    if os.path.exists(source_flavors):
        flavor_files = [f for f in os.listdir(source_flavors) if f.endswith('.png')]
        print(f"🍦 Found {len(flavor_files)} images in flavors folder")

        for i in range(min(4, len(flavor_files))):
            src = os.path.join(source_flavors, flavor_files[i])
            if i == 0:
                dest_name = "menu_flavor_1.png"
            elif i == 1:
                dest_name = "menu_flavor_2.png"
            elif i == 2:
                dest_name = "menu_flavor_3.png"
            elif i == 3:
                dest_name = "story_image_1.png"

            dest = os.path.join(dest_dir, dest_name)
            shutil.copy2(src, dest)
            print(f"✓ Copied {flavor_files[i]} → {dest_name}")
    else:
        print("❌ flavors folder not found")

    print()
    print("🎉 Image copying complete!")
    print("📋 Summary:")
    print("   - hero_image_1.png (from otherimages)")
    print("   - about_image_1.png (from otherimages)")
    print("   - menu_flavor_1.png, menu_flavor_2.png, menu_flavor_3.png (from flavors)")
    print("   - story_image_1.png (from flavors)")
    print()
    print("🌐 Now open website/index.html in your browser!")
    print("🎵 Click the red 'Play Music' button to start music")

if __name__ == "__main__":
    copy_user_images()
