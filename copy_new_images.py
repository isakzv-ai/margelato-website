#!/usr/bin/env python3
"""
Copy the new images with descriptive names to the website
"""

import shutil
import os

def copy_new_images():
    """Copy images with descriptive names"""

    source_dir = "/Users/isakzvegelj/Documents/sličice/medija/otherimages"
    dest_dir = "assets/images/processed-images"

    # Ensure destination directory exists
    os.makedirs(dest_dir, exist_ok=True)

    # Mapping of source files to destination names
    image_mapping = {
        "Authentic Italian gelato by Lake Bled.png": "authentic_gelato.png",
        "Our charming gelato shop overlooking Lake Bled.png": "about_shop.png",
        "Wide selection of artisanal flavors.png": "wide_variety.png",
        "Generous portions in cones or cups.png": "generous_portions.png",
        "coffeetogo.png": "coffee_to_go.png"
    }

    print("🔄 Copying new images with descriptive names...")

    for source_name, dest_name in image_mapping.items():
        source_path = os.path.join(source_dir, source_name)
        dest_path = os.path.join(dest_dir, dest_name)

        if os.path.exists(source_path):
            shutil.copy2(source_path, dest_path)
            print(f"✓ Copied {source_name} → {dest_name}")
        else:
            print(f"❌ Source file not found: {source_name}")

    print("🎉 Image copying complete!")

if __name__ == "__main__":
    copy_new_images()
