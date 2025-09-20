#!/usr/bin/env python3
"""
Instagram Image Scraper for Margelato
Attempts to extract images from Instagram profile
"""

import requests
import json
import re
import os
from urllib.parse import urljoin, urlparse
import time

def scrape_instagram_profile(username="margelato"):
    """
    Attempt to scrape Instagram profile images
    Note: This is a basic scraper and may not work due to Instagram's anti-scraping measures
    """
    try:
        # Instagram profile URL
        profile_url = f"https://www.instagram.com/{username}/"

        # Set up headers to mimic a browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }

        print(f"Attempting to scrape Instagram profile: {username}")

        # Make request to profile
        response = requests.get(profile_url, headers=headers, timeout=10)

        if response.status_code != 200:
            print(f"Failed to access profile. Status code: {response.status_code}")
            return []

        # Look for JSON data in the HTML
        html_content = response.text

        # Try to find image URLs in the HTML
        image_urls = []

        # Look for img tags with Instagram CDN URLs
        img_pattern = r'<img[^>]+src="([^"]*instagram[^"]*)"[^>]*>'
        matches = re.findall(img_pattern, html_content, re.IGNORECASE)

        for match in matches:
            if match and 'cdninstagram' in match:
                # Convert relative URLs to absolute
                if match.startswith('//'):
                    match = 'https:' + match
                elif match.startswith('/'):
                    match = 'https://www.instagram.com' + match

                if match not in image_urls:
                    image_urls.append(match)

        print(f"Found {len(image_urls)} potential image URLs")

        # Also try to find JSON data
        json_pattern = r'window\._sharedData\s*=\s*({.+?});'
        json_match = re.search(json_pattern, html_content)

        if json_match:
            try:
                data = json.loads(json_match.group(1))
                if 'entry_data' in data and 'ProfilePage' in data['entry_data']:
                    profile_data = data['entry_data']['ProfilePage'][0]['graphql']['user']
                    print(f"Profile: {profile_data.get('full_name', 'Unknown')}")
                    print(f"Followers: {profile_data.get('edge_followed_by', {}).get('count', 0)}")

                    # Try to get media edges
                    if 'edge_owner_to_timeline_media' in profile_data:
                        edges = profile_data['edge_owner_to_timeline_media']['edges']
                        print(f"Found {len(edges)} posts in JSON data")

                        for edge in edges[:10]:  # Get first 10 posts
                            node = edge['node']
                            if 'display_url' in node:
                                image_urls.append(node['display_url'])
                                print(f"Added post image: {node['display_url'][:50]}...")

            except json.JSONDecodeError as e:
                print(f"Failed to parse JSON data: {e}")

        # Filter and deduplicate URLs
        filtered_urls = []
        for url in image_urls:
            if url and 'cdninstagram' in url and url not in filtered_urls:
                filtered_urls.append(url)

        print(f"Filtered to {len(filtered_urls)} unique Instagram image URLs")
        return filtered_urls[:20]  # Return first 20 images

    except Exception as e:
        print(f"Error scraping Instagram: {e}")
        return []

def download_image(url, filename, output_dir="assets/images/instagram"):
    """
    Download an image from URL
    """
    try:
        os.makedirs(output_dir, exist_ok=True)

        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
            'Referer': 'https://www.instagram.com/'
        }

        response = requests.get(url, headers=headers, timeout=10, stream=True)

        if response.status_code == 200:
            filepath = os.path.join(output_dir, filename)
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(1024):
                    f.write(chunk)
            print(f"Downloaded: {filename}")
            return filepath
        else:
            print(f"Failed to download {filename}: HTTP {response.status_code}")
            return None

    except Exception as e:
        print(f"Error downloading {filename}: {e}")
        return None

def main():
    """
    Main function to scrape and download Instagram images
    """
    print("Instagram Image Scraper for Margelato")
    print("=" * 40)

    # Try different possible usernames
    usernames = ["_margelato_", "margelato", "margelato.bled"]

    all_images = []
    for username in usernames:
        print(f"\nTrying username: {username}")
        images = scrape_instagram_profile(username)
        if images:
            all_images.extend(images)
            break  # Stop at first successful scrape

    if not all_images:
        print("No images found. Instagram scraping may be blocked or username incorrect.")
        print("You may need to manually download images from Instagram.")
        return

    print(f"\nFound {len(all_images)} images. Downloading first 10...")

    # Create output directory
    output_dir = "assets/images/instagram"
    os.makedirs(output_dir, exist_ok=True)

    # Download images
    downloaded_files = []
    for i, url in enumerate(all_images[:10]):
        filename = "04d"
        filepath = download_image(url, filename, output_dir)
        if filepath:
            downloaded_files.append(filepath)
        time.sleep(1)  # Be respectful to Instagram's servers

    print(f"\nDownloaded {len(downloaded_files)} images to {output_dir}/")
    print("You can now use these images in your website!")

if __name__ == "__main__":
    main()
