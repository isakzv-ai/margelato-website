# Manual Image Replacement Instructions

Since the automated script had issues with your Slovenian filenames, here's how to manually replace the images:

## Your Provided Images

**Flavors folder** (`/Users/isakzvegelj/Documents/sličice/medija/flavors/`):
- Posnetek zaslona 2025–09–20 ob 19.36.07.png
- Posnetek zaslona 2025–09–20 ob 19.36.12.png
- Posnetek zaslona 2025–09–20 ob 19.36.26.png
- Posnetek zaslona 2025–09–20 ob 19.53.12.png
- Posnetek zaslona 2025–09–20 ob 19.53.19.png
- Posnetek zaslona 2025–09–20 ob 19.53.29.png

**Other images folder** (`/Users/isakzvegelj/Documents/sličice/medija/otherimages/`):
- Posnetek zaslona 2025–09–20 ob 19.35.54.png
- Posnetek zaslona 2025–09–20 ob 19.36.00.png

## Current Website Images to Replace

The website currently uses smart-cropped images. Replace these with your images:

### Hero Section (3 images):
```
website/assets/images/processed-images/
├── smart_1_post_1_balanced.jpg  ← Replace with flavor image 1
├── smart_2_post_3_balanced.jpg  ← Replace with flavor image 2
└── smart_3_post_5_warm_tones.jpg ← Replace with other image 1
```

### About Section (1 image):
```
website/assets/images/processed-images/smart_1_post_2_balanced.jpg ← Replace with other image 2
```

### Menu Section (3 images):
```
website/assets/images/processed-images/
├── smart_2_post_1_balanced.jpg  ← Replace with flavor image 3
├── smart_3_post_2_balanced.jpg  ← Replace with flavor image 4
└── smart_1_post_6_balanced.jpg  ← Replace with flavor image 5
```

### Story Section (1 image):
```
website/assets/images/processed-images/smart_3_post_1_balanced.jpg ← Replace with flavor image 6
```

## How to Replace:

1. Copy your images to `website/assets/images/processed-images/`
2. Rename them to match the filenames above (e.g., `smart_1_post_1_balanced.jpg`)
3. Or edit the HTML file to point to your renamed images

## Quick Terminal Commands:

```bash
# Copy and rename (adjust paths as needed)
cp "/Users/isakzvegelj/Documents/sličice/medija/flavors/Posnetek zaslona 2025–09–20 ob 19.36.07.png" "website/assets/images/processed-images/smart_1_post_1_balanced.jpg"
cp "/Users/isakzvegelj/Documents/sličice/medija/flavors/Posnetek zaslona 2025–09–20 ob 19.36.12.png" "website/assets/images/processed-images/smart_2_post_3_balanced.jpg"
# ... continue for other images
```

## Alternative: Use Your Original Filenames

You can also just copy your images with their original names and update the HTML references:

```html
<!-- Change this: -->
<img src="assets/images/processed-images/smart_1_post_1_balanced.jpg">

<!-- To this: -->
<img src="assets/images/processed-images/Posnetek zaslona 2025–09–20 ob 19.36.07.png">
```

The website will work either way!
