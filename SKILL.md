# 🎓 Football Video Bot: Step-by-Step Guide

Learn how to use and contribute to the Football Video Bot. This guide will take you from zero to uploading your first automated football video.

## 🛠 Prerequisites

Before you start, ensure you have the following installed:
- [Python 3.10+](https://www.python.org/downloads/)
- [FFmpeg](https://ffmpeg.org/download.html) (Essential for video editing)
- A Google account (for YouTube)
- A Jamendo Developer account (optional, for custom music)

---

## 🚀 Getting Started

### Step 1: Clone and Setup
```bash
git clone https://github.com/ghoseyy/football_video_bot.git
cd football_video_bot
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2: Configure Environment Variables
1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` and fill in your details.
3. Place your `client_secret.json` (from Google Cloud Console) in the root directory.

### Step 3: Prepare Your Assets
- Place your source videos in the `overlay/` or `stream/` folders as needed by the scripts.
- Ensure you have a `captions/` folder with text files for video descriptions.

### Step 4: Run the Bot
Execute the main application script:
```bash
python3 main.py
```
This will:
1. **Download Music**: Fetch a trending track from Jamendo.
2. **Edit Video**: Combine video assets with music and overlays.
3. **Upload**: Push the final video to your YouTube channel.

---

## 📂 Understanding the Scripts

### 1. `songs.py` (The DJ)
Uses the Jamendo API to find and download copyright-free music. It keeps track of downloaded IDs in `audio/downloaded_audio_ids.txt` to avoid duplicates.

### 2. `edit.py` (The Editor)
The heavy lifter. Uses `moviepy` and `ffmpeg` to:
- Resize videos to 9:16 (Shorts/TikTok format).
- Add text overlays or watermarks.
- Sync audio with the video duration.

### 3. `upload.py` (The Agent)
Handles the OAuth2 flow with Google. On the first run, it will open a browser window for you to sign in. After that, it saves a `token_football.pickle` for future automated runs.

---

## 🧪 Advanced: Live Streaming
If you want to try live streaming data/overlays to YouTube, check out `test_scrap/teststream.py`. It uses `PyQt6` to render a web page and stream it in real-time via FFmpeg.

---

## 🤝 Contributing
1. Fork the repo.
2. Create your feature branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

---

## 📜 License
Distributed under the MIT License. See `LICENSE` for more information.
