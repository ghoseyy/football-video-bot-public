# 🏗 Football Video Bot: Architecture & File Structure

This document provides a detailed breakdown of the project structure and how the different components interact.

---

## 📂 Project Structure

```text
football_video_bot/
│
├── core/                   # The main bot logic
│   ├── audio_fetcher.py    # Fetches music from Jamendo API
│   ├── video_editor.py     # Edits videos and applies overlays
│   └── youtube_uploader.py # Handles YouTube OAuth2 and uploads
│
├── integrations/           # Social media specific uploaders
│   ├── facebook_api.py     # Uploads to Facebook Pages
│   └── tiktok_api.py       # Uploads to TikTok
│
├── experiments/            # Legacy scripts and streaming experiments
│   ├── live_streamer.py    # RTMP streaming logic
│   ├── web_scraper.py      # GUI-based stream capture
│   └── ...                 # Other research scripts
│
├── data/                   # Grouping all dynamic I/O folders
│   ├── inputs/             # Assets, overlays, and logos
│   ├── outputs/            # Final generated videos
│   ├── audio/              # Downloaded mp3s and voiceovers
│   └── captions/           # Text scripts and metadata
│
├── .env.example            # Template for API keys
├── main.py                 # The single, unified entry point
├── README.md               # Overview and installation guide
└── SKILL.md                # Step-by-step user guide
```

---

## 🔄 Component Workflow

1. **Entry Point**: `main.py` is the orchestrator. It runs the core scripts in the correct order.
2. **Audio Fetching**: `core/audio_fetcher.py` downloads royalty-free music into `data/audio/`.
3. **Video Editing**: `core/video_editor.py` takes input assets from `data/inputs/`, combines them with audio, and saves the result in `data/outputs/`.
4. **Uploading**: `core/youtube_uploader.py` reads descriptions from `data/captions/` and uploads the final video from `data/outputs/` to YouTube.

---

## 🌟 Design Principles

1. **Meaningful Names**: Scripts are named based on their actions (e.g., `audio_fetcher.py` instead of `songs.py`).
2. **Consolidation**: All data-related folders are grouped under `data/` for better organization and easier `.gitignore` management.
3. **Separation of Concerns**: Core logic is separated from experimental scripts and third-party integrations (Facebook, TikTok).
