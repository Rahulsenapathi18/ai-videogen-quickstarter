# AI Video Generator - Quick Starter 🔥

Create 1-second AI videos instantly using cloud APIs!

## What This Does 🎬

Generates short AI videos from text prompts without needing GPU. Perfect for:
- Social media clips (Instagram, TikTok, YouTube Shorts)
- Marketing demos & trailers
- Educational content creation
- Content testing (see what generates best before spending money)

## How to Use (2-Minute Setup) ⏱️

```bash
# 1. Install dependencies
pip install requests python-dotenv

# 2. Create .env file with your Replicate token
echo "REPLICATE_TOKEN=your_api_token_here" > .env

# 3. Generate a video!
python quick_ai_video.py
```

## Available Prompts 🎨

| Video Type | Prompt Example | Output |
|------------|----------------|--------|
| Cyberpunk | "Neon city night with flying cars" | ~1 sec animation |
| Fantasy | "Dragon breathing fire over castle" | Cinematic |
| Sci-Fi | "Robot walking on Mars desert" | Unreal graphics |
| Nature | "Cherry blossoms falling slow motion" | Relaxing |

## Free Alternatives (No API needed!) 🆓

### Option 1: RunwayML (Best Quality)
1. Go to https://runwayml.com/
2. Sign up for free tier
3. Use their text-to-video tool directly

### Option 2: Pika Labs
- https://pika.art/
- Free credits on signup
- Discord or web interface

### Option 3: Luma Dream Machine
- https://lumalabs.ai/dream-machine  
- High-quality outputs
- Free tier available

## Push to GitHub Repo 🚀

```bash
# Create new repo structure
git init
git add .
git commit -m "Initial AI video generator setup"

# Add and create repo on GitHub (ask user for repo name)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

---

**🤖 Generated with Claude Code**

Co-Authored-By: Claude Code <noreply@anthropic.com>
