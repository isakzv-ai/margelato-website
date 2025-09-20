# Manual Website Setup Guide

## 🚨 IMPORTANT: Images Not Loading
The website is currently showing placeholder images. You need to manually copy your images from the folders.

## 📸 Your Image Files
Located in:
- **Other Images**: `/Users/isakzvegelj/Documents/sličice/medija/otherimages/`
  - `Posnetek zaslona 2025–09–20 ob 19.35.54.png`
  - `Posnetek zaslona 2025–09–20 ob 19.36.00.png`

- **Flavor Images**: `/Users/isakzvegelj/Documents/sličice/medija/flavors/`
  - `Posnetek zaslona 2025–09–20 ob 19.36.07.png`
  - `Posnetek zaslona 2025–09–20 ob 19.36.12.png`
  - `Posnetek zaslona 2025–09–20 ob 19.36.26.png`
  - `Posnetek zaslona 2025–09–20 ob 19.53.12.png`
  - `Posnetek zaslona 2025–09–20 ob 19.53.19.png`
  - `Posnetek zaslona 2025–09–20 ob 19.53.29.png`

## 🔄 Manual Image Copy Commands

Run these commands in Terminal:

```bash
# Navigate to the processed images folder
cd "/Users/isakzvegelj/Margelato/website/assets/images/processed-images"

# Copy other images
cp "/Users/isakzvegelj/Documents/sličice/medija/otherimages/Posnetek zaslona 2025–09–20 ob 19.35.54.png" "./hero_image_1.png"
cp "/Users/isakzvegelj/Documents/sličice/medija/otherimages/Posnetek zaslona 2025–09–20 ob 19.36.00.png" "./about_image_1.png"

# Copy flavor images
cp "/Users/isakzvegelj/Documents/sličice/medija/flavors/Posnetek zaslona 2025–09–20 ob 19.36.07.png" "./menu_flavor_1.png"
cp "/Users/isakzvegelj/Documents/sličice/medija/flavors/Posnetek zaslona 2025–09–20 ob 19.36.12.png" "./menu_flavor_2.png"
cp "/Users/isakzvegelj/Documents/sličice/medija/flavors/Posnetek zaslona 2025–09–20 ob 19.36.26.png" "./menu_flavor_3.png"
cp "/Users/isakzvegelj/Documents/sličice/medija/flavors/Posnetek zaslona 2025–09–20 ob 19.53.12.png" "./story_image_1.png"
```

## 🎵 Music Setup
1. Add Monte Carlo jazz music file: `website/assets/audio/monte-carlo-jazz.mp3`
2. Click the red "Play Music" button to start music
3. If it doesn't work, try different formats: .ogg, .wav

## 🎬 Video Setup (Optional)
Add background video: `website/assets/videos/gelato-background.mp4`

## 🛠️ Manual Website Editing

### Edit Text
- Open `website/index.html` in any text editor
- Find and replace any text you want to change

### Change Colors
- Open `website/assets/styles/styles.css`
- Look for color values like `#ffd700` (yellow) or `#000` (black)
- Change them to your preferred colors

### Add New Sections
- Copy an existing section in `index.html`
- Modify the content and classes
- Add corresponding CSS in `styles.css`

### Change Images
- Replace image files in `assets/images/processed-images/`
- Keep the same filenames so HTML doesn't need changes

## 📱 Testing
1. Open `website/index.html` in your browser
2. Test on different screen sizes
3. Try the dark mode toggle
4. Test the music button

## 🆘 Troubleshooting

**Images not showing**: Check file paths and make sure images are copied correctly
**Music not playing**: Add the audio file and try clicking the button
**Styling broken**: Check that `assets/styles/styles.css` is loading
**Text not centered**: Check CSS text-align properties

## 🎯 Current Status
- ✅ Stripes: 90% opacity (very visible)
- ✅ Logo: Black "MARGELATO" text, no shadow
- ✅ Music: Manual play button (red button bottom-right)
- ❌ Images: Need manual copying from your folders
- ✅ Text alignment: Centered where appropriate
