# 🚀 Margelato Website Deployment Guide

## Option 1: GitHub Pages (Recommended - FREE)

### Step 1: Create GitHub Repository
1. Go to [github.com](https://github.com) and sign in
2. Click the "+" icon → "New repository"
3. Repository name: `margelato-website` (or any name you prefer)
4. Make it **Public** (required for free GitHub Pages)
5. **DO NOT** initialize with README, .gitignore, or license
6. Click "Create repository"

### Step 2: Upload Your Website Files

#### Option A: Upload via GitHub Web Interface
1. On your repository page, click "Add file" → "Upload files"
2. Upload these files/folders from `website/` directory:
   - `index.html`
   - `assets/` folder (all contents)
3. Commit the changes

#### Option B: Use Git (Recommended for updates)
```bash
# Navigate to your website directory
cd /Users/isakzvegelj/Margelato/website

# Initialize git repository
git init

# Add all files
git add .

# Commit files
git commit -m "Initial commit - Margelato website"

# Add your GitHub repository as remote
# Replace YOUR_USERNAME with your actual GitHub username
git remote add origin https://github.com/YOUR_USERNAME/margelato-website.git

# Push to GitHub
git push -u origin main
```

### Step 3: Enable GitHub Pages
1. Go to your repository on GitHub
2. Click "Settings" tab
3. Scroll down to "Pages" section
4. Under "Source", select "Deploy from a branch"
5. Under "Branch", select "main" and "/ (root)"
6. Click "Save"

### Step 4: Get Your Website URL
- Wait 2-3 minutes for deployment
- Your website will be available at: `https://YOUR_USERNAME.github.io/margelato-website`
- Example: `https://johndoe.github.io/margelato-website`

---

## Option 2: Netlify (Also FREE)

### Step 1: Sign Up
1. Go to [netlify.com](https://netlify.com)
2. Sign up with GitHub account

### Step 2: Deploy
1. Click "Add new site" → "Deploy manually"
2. Drag and drop your `website` folder contents
3. Your site will get a random URL like: `https://random-name.netlify.app`
4. You can customize the domain later

---

## Option 3: Vercel (Also FREE)

### Step 1: Sign Up
1. Go to [vercel.com](https://vercel.com)
2. Sign up with GitHub account

### Step 2: Deploy
1. Click "New Project"
2. Import your GitHub repository (after pushing to GitHub)
3. Deploy automatically
4. Get your URL like: `https://margelato-website.vercel.app`

---

## 📁 Your Website Files Structure

Make sure these files are included:

```
margelato-website/
├── index.html
└── assets/
    ├── styles/
    │   └── styles.css
    ├── images/
    │   └── processed-images/
    │       ├── authentic_gelato.png
    │       ├── about_shop.png
    │       ├── wide_variety.png
    │       ├── generous_portions.png
    │       ├── coffee_to_go.png
    │       └── story_image_1.png
    └── audio/
        └── monte-carlo-jazz.mp3 (optional)
```

---

## 🎵 Adding Music (Optional)

If you want background music, add your `monte-carlo-jazz.mp3` file to the `assets/audio/` folder before uploading.

---

## 🔄 Updating Your Website

After making changes:

```bash
# Make your changes to files
# Then commit and push
git add .
git commit -m "Updated website content"
git push origin main
```

GitHub Pages will automatically update within 1-2 minutes.

---

## 🌐 Your Shareable Link

Once deployed, share this link with others:
- **GitHub Pages**: `https://YOUR_USERNAME.github.io/margelato-website`
- **Netlify**: `https://YOUR_PROJECT_NAME.netlify.app`
- **Vercel**: `https://YOUR_PROJECT_NAME.vercel.app`

---

## 📞 Need Help?

If you encounter issues:
1. Make sure all files are uploaded
2. Check that `index.html` is in the root directory
3. Ensure all image paths in HTML are correct
4. Wait a few minutes after enabling Pages

Your Margelato website will look beautiful and professional online! 🍦✨
