#!/usr/bin/env python3
"""
Quick deployment script for Margelato website
"""

import os
import shutil
import subprocess

def deploy_website():
    """Guide user through deployment process"""

    print("🌐 Margelato Website Deployment")
    print("=" * 40)

    print("\n📋 Current status:")
    print(f"📁 Website directory: {os.getcwd()}")

    # Check for required files
    required_files = [
        "index.html",
        "assets/styles/styles.css",
        "assets/images/processed-images/authentic_gelato.png",
        "assets/images/processed-images/about_shop.png"
    ]

    print("\n✅ Checking required files:")
    all_good = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✓ {file_path}")
        else:
            print(f"❌ {file_path} - MISSING")
            all_good = False

    if not all_good:
        print("\n⚠️  Some files are missing. Please run copy_new_images.py first:")
        print("python3 copy_new_images.py")
        return

    print("\n🎵 Optional: Music file")
    if os.path.exists("assets/audio/monte-carlo-jazz.mp3"):
        print("✓ Background music included")
    else:
        print("⚠️  No music file found (optional)")

    print("\n🚀 Ready for deployment!")
    print("\nChoose your hosting option:")
    print("1. GitHub Pages (FREE, recommended)")
    print("2. Netlify (FREE)")
    print("3. Vercel (FREE)")

    print("\n📖 Follow the DEPLOYMENT_GUIDE.md for step-by-step instructions")

    # Check if git is initialized
    if os.path.exists(".git"):
        print("\n✅ Git repository initialized")
        print("💡 Next steps:")
        print("1. Create a GitHub repository")
        print("2. Run: git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git")
        print("3. Run: git push -u origin main")
        print("4. Enable GitHub Pages in repository settings")
    else:
        print("\n⚠️  Git not initialized")
        print("Run: git init && git add . && git commit -m 'Initial commit'")

    print("
🔗 Once deployed, your website will be live at:"    print("   https://YOUR_USERNAME.github.io/YOUR_REPO_NAME")

if __name__ == "__main__":
    deploy_website()
