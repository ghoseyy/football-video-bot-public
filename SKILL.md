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
git clone https://github.com/ghoseyy/football-video-bot-public.git
cd football-video-bot-public  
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
- Place your source images/videos in `data/inputs/`.
- Ensure you have a title/description script in `data/captions/script.txt`.

### Step 4: Run the Bot
Execute the main application script:
```bash
python3 main.py
```
This will:
1. **Download Music**: Fetch a trending track from Jamendo via `core/audio_fetcher.py`.
2. **Edit Video**: Combine assets from `data/inputs/` with music via `core/video_editor.py`.
3. **Upload**: Push the final video from `data/outputs/` to YouTube via `core/youtube_uploader.py`.

---

## 📂 Understanding the Core Scripts

### 1. `audio_fetcher.py` (The DJ)
Located in `core/`. Uses the Jamendo API to find and download copyright-free music. It keeps track of downloaded IDs in `data/audio/downloaded_audio_ids.txt` to avoid duplicates.

### 2. `video_editor.py` (The Editor)
Located in `core/`. Uses `moviepy` and `FFmpeg` to:
- Convert images to video or process existing clips.
- Merge audio and video.
- Manage output storage in `data/outputs/`.

### 3. `youtube_uploader.py` (The Agent)
Located in `core/`. Handles the OAuth2 flow with Google. On the first run, it will open a browser window for you to sign in. After that, it saves a `token_football.pickle` in the root directory for future automated runs.

---

## 🧪 Advanced: Experiments
If you want to try live streaming data/overlays to YouTube or use advanced generation scripts, check out the `experiments/` folder:
- `experiments/live_streamer.py`: RTMP streaming logic.
- `experiments/web_scraper.py`: Captures a web page and streams it via FFmpeg.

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
