# Margelato Website

A simple, minimalistic website for Margelato, an authentic Italian gelato shop located by Lake Bled, Slovenia.

## Features

- **🎨 Enhanced Yellow & White Stripes**: More visible striping pattern (25% opacity), especially in header
- **🏷️ Logo Integration**: Custom Margelato logo with enhancement and hover effects
- **👥 Avatar-Based Reviews**: Clean customer testimonials with attractive gradient avatar circles
- **📁 Professional File Structure**: Organized assets (images/scripts/styles/videos/audio)
- **🧠 Smart Image Processing**: Advanced cropping with content analysis (37+ total images)
- **🎵 Background Music**: Monte Carlo jazz style music with toggle control
- **🎬 Background Video**: Attention-grabbing gelato video/slideshow
- **🌙 Dark Mode**: Complete dark mode toggle with localStorage persistence
- **🎭 Enhanced Animations**: Bounce-in effects, slide animations, and pulsing backgrounds
- **📱 Responsive Design**: Optimized for desktop, tablet, and mobile devices
- **🗺️ Google Maps Integration**: Embedded map showing exact shop location
- **⭐ Customer Reviews**: Authentic testimonials from Google reviews with star ratings
- **🎨 Premium Typography**: Google Fonts (Playfair Display + Inter) for elegant text

## Organized File Structure

```
website/
├── index.html                          # Main website file
├── README.md                           # This documentation
└── assets/
    ├── images/
    │   ├── logo/
    │   │   └── logo.jpg                # Margelato logo
    │   ├── original-screenshots/       # Raw Instagram screenshots (3 files)
    │   ├── processed-images/           # All cropped Instagram images (37 total)
    │   │   ├── gelato_1-3_post_1-6.jpg # Basic cropped images (18 images)
    │   │   └── smart_1-3_post_1-6_*.jpg # Smart cropped with content analysis (18 images)
    │   └── avatars/                    # Placeholder for avatar images
    ├── scripts/
    │   ├── process_screenshots.py      # Basic screenshot processor
    │   ├── smart_crop.py              # Advanced content-aware cropping
    │   └── instagram_scraper.py       # Instagram image scraper (requires requests)
    └── styles/
        └── styles.css                  # Enhanced CSS with visible stripes
```

## Images & Map

### Instagram Images (37 Total)

The website now includes **37 Instagram images** processed from your 3 Slovenian screenshots:

#### Basic Processing (18 images)
- **gelato_1-3_post_1-6.jpg**: Standard grid cropping from each screenshot

#### Smart Processing (18 images)
Advanced content-aware cropping with automatic analysis:
- **smart_1-3_post_1-6_balanced.jpg**: Mixed color content
- **smart_1-3_post_1-6_warm_tones.jpg**: Food/dessert content (red/orange tones)
- **smart_1-3_post_1-6_cool_tones.jpg**: Background/environment content
- **smart_1-3_post_1-6_light_content.jpg**: Text or light backgrounds

#### Current Website Usage

**Hero Section:**
- **gelato_1_post_1.jpg**: Authentic Italian gelato by Lake Bled
- **gelato_2_post_3.jpg**: Wide selection of artisanal flavors
- **gelato_3_post_5.jpg**: Perfect lakeside gelato experience

**About Section:**
- **gelato_1_post_2.jpg**: Shop exterior overlooking Lake Bled

**Menu Section:**
- **gelato_2_post_1.jpg**: Colorful selection of gelato flavors
- **gelato_3_post_2.jpg**: Generous portions in cones or cups
- **gelato_1_post_6.jpg**: Coffee to complement your gelato

**Reviews Section:**
- **Avatar circles**: JM, CD, ZS, LB (Julia Mason, Cayla Davis, Zala Sepic, Lewis Brooke)

**Story Section:**
- **gelato_3_post_1.jpg**: Crafting authentic Italian gelato since day one

#### Image Processing Scripts

- **process_screenshots.py**: Basic 3x2 grid cropping
- **smart_crop.py**: Advanced edge detection and content analysis
- **instagram_scraper.py**: Direct Instagram API scraping (requires requests library)
- **organize_images.py**: Automatically organizes and optimizes images from flavors/other folders
- **logo_crop.py**: Enhances and crops logo images for better quality

### Missing Assets (Add These!)

The website is missing some media files. Please add them to these locations:

#### 🎵 Background Music
**File:** `assets/audio/monte-carlo-jazz.mp3`
- **Source:** Find Monte Carlo style jazz music (search for "Monte Carlo casino jazz" or "French Riviera jazz")
- **Format:** MP3, ~3-5 MB
- **Alternative:** Any elegant jazz/lounge music

#### 🎬 Background Video
**File:** `assets/videos/gelato-background.mp4`
- **Source:** Create a short video of gelato being made, or find royalty-free gelato/food preparation video
- **Format:** MP4, ~5-10 MB, 10-20 seconds loop
- **Alternative:** Slow-motion gelato pouring, or Italian cafe ambiance

#### 🏷️ Logo Enhancement
**Current:** `assets/images/logo/logo.jpg`
- **Enhancement:** Run `python3 assets/scripts/logo_crop.py` to create enhanced versions
- **Quality:** The script will create `logo_enhanced.jpg` and `logo_web.jpg` with better contrast

### Image Processing Scripts

1. **process_screenshots.py**: Basic 3x2 grid cropping from screenshots
2. **smart_crop.py**: Advanced content-aware cropping with analysis
3. **organize_images.py**: Automatically processes images from `flavors/` and `other/` folders

### How to Get Instagram Images (Best Methods)

🎯 **RECOMMENDED: Official Instagram Data Export**
1. Go to [Instagram.com → Settings → Privacy & Security → Data Download](https://www.instagram.com/download/request/)
2. Request your data download (takes 1-3 days)
3. Get ALL your photos in original high quality

🔗 **Alternative: Instagram Media Downloaders**
- instadownloader.org
- saveinsta.app
- storiesig.com
- Paste your profile URL and download all images

📱 **Browser Method:**
- Open Instagram in Chrome/Firefox
- Press F12 → Network tab
- Scroll through your profile
- Find image URLs ending in .jpg (high quality)

🚫 **Avoid:** Screenshotting (low quality) or apps that violate terms

### Adding Flavor Images

1. Put flavor images in `assets/images/flavors/`
2. Put general images in `assets/images/other/`
3. Run: `python3 assets/scripts/organize_images.py`
4. Images will be automatically optimized and placed in the website

### Google Maps Integration

The website includes an embedded Google Maps showing the exact location of Margelato at:
**Cesta svobode 19, 4260 Bled, Slovenia**

The map is responsive and shows the shop location with a pin for easy navigation.

## Business Information Included

- **Name**: Margelato
- **Location**: Cesta svobode 19, 4260 Bled, Slovenia
- **Description**: Authentic Italian artisanal gelato shop
- **Rating**: 4.4/5 stars (based on 25 reviews)
- **Features**: Wide selection of flavors, generous portions, coffee to-go
- **Instagram**: @_margelato_

## Customization

### Colors
The yellow and white stripes are defined in `styles.css`. You can modify the stripe colors by changing:

```css
background-image: repeating-linear-gradient(
    90deg,
    #fff 0px,    /* White stripes */
    #fff 40px,
    #ffd700 40px, /* Yellow stripes */
    #ffd700 80px
);
```

### Content
Edit the text content in `index.html` to update:
- Business description
- Location information
- Story section
- Menu highlights

### Fonts
The website uses Arial as the default font. You can add Google Fonts by including them in the `<head>` section of `index.html`.

## Viewing the Website

Simply open `index.html` in any web browser to view the website.

## Deployment

To deploy this website:
1. Upload all files to your web hosting service
2. Ensure images are in the same directory or update the image paths
3. The website is ready to go live!

## Browser Support

- Chrome/Edge: Full support
- Firefox: Full support
- Safari: Full support
- Mobile browsers: Responsive design included

## License

This website template is created for Margelato business use.
