#!/usr/bin/env python3
"""
Prepare the Margelato website for deployment
"""

import os
import shutil

def prepare_deployment():
    """Prepare website for deployment by organizing files properly"""

    print("🚀 Preparing Margelato website for deployment...")

    # Create deployment directory
    deploy_dir = "../margelato-deploy"
    if os.path.exists(deploy_dir):
        shutil.rmtree(deploy_dir)
    os.makedirs(deploy_dir)

    # Copy main HTML file
    print("📄 Copying main files...")
    shutil.copy("index.html", os.path.join(deploy_dir, "index.html"))

    # Copy assets
    assets_dest = os.path.join(deploy_dir, "assets")
    if os.path.exists("assets"):
        shutil.copytree("assets", assets_dest)

    # Remove unnecessary files from deployment
    print("🧹 Cleaning up deployment files...")

    # Remove Python scripts (not needed for web hosting)
    scripts_dir = os.path.join(assets_dest, "scripts")
    if os.path.exists(scripts_dir):
        shutil.rmtree(scripts_dir)

    # Remove original screenshots (not used in website)
    orig_screenshots = os.path.join(assets_dest, "images", "original-screenshots")
    if os.path.exists(orig_screenshots):
        shutil.rmtree(orig_screenshots)

    # Remove logo directory if it exists (we don't use it)
    logo_dir = os.path.join(assets_dest, "images", "logo")
    if os.path.exists(logo_dir):
        shutil.rmtree(logo_dir)

    # Keep only the images that are actually used in the website
    processed_images = os.path.join(assets_dest, "images", "processed-images")
    if os.path.exists(processed_images):
        # List of images actually used in the website
        used_images = [
            "authentic_gelato.png",
            "about_shop.png",
            "wide_variety.png",
            "generous_portions.png",
            "coffee_to_go.png",
            "story_image_1.png"
        ]

        # Remove unused images
        for filename in os.listdir(processed_images):
            if filename not in used_images:
                file_path = os.path.join(processed_images, filename)
                if os.path.isfile(file_path):
                    os.remove(file_path)
                    print(f"🗑️ Removed unused image: {filename}")

    print("📋 Deployment structure:")
    for root, dirs, files in os.walk(deploy_dir):
        level = root.replace(deploy_dir, '').count(os.sep)
        indent = ' ' * 2 * level
        print(f"{indent}{os.path.basename(root)}/")
        subindent = ' ' * 2 * (level + 1)
        for file in files[:5]:  # Show first 5 files
            print(f"{subindent}{file}")
        if len(files) > 5:
            print(f"{subindent}... and {len(files) - 5} more files")

    print(f"\n✅ Deployment ready in: {deploy_dir}")
    print("📦 Total files:", sum([len(files) for r, d, files in os.walk(deploy_dir)]))
    print("📁 Total directories:", sum([len(d) for r, d, files in os.walk(deploy_dir)]))

    return deploy_dir

if __name__ == "__main__":
    prepare_deployment()
