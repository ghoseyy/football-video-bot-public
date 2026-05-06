# 🏗 Football Video Bot: Architecture & File Structure

This document provides a detailed breakdown of the **current** project structure, followed by a **proposed ideal structure** that uses simpler, standard naming conventions for future development.

---

## 📂 Current File Structure (As-Is)

### Root Directory
- **`app.py`**: The main entry point. Executes scripts inside `whoisfav/`.
- **`main.py`**: Alternative legacy entry point. Executes scripts in `scripts/`.
- **`tiktok.py`**: Standalone script for uploading to TikTok.
- **`requirements.txt`**: Python dependencies.
- **`.env.example`** & **`client_secret.json.example`**: Credential templates.
- **`README.md`**, **`SKILL.md`**, **`LICENSE`**: Documentation and licensing.

### Core Logic Folders
- **`whoisfav/`**: Contains the active core pipeline scripts.
  - `songs.py` (Downloads music)
  - `edit.py` (Edits video)
  - `upload.py` (Uploads to YouTube)
- **`scripts/`**: Contains legacy/alternative scripts (e.g., `generate_video.py`, `facebook.py`).
- **`stream/`** & **`test_scrap/`**: Experimental folders for live streaming and web scraping to YouTube RTMP.

### Data & Asset Folders
- **`audio/`**: Downloaded music and tracking logs.
- **`outputs/`**: Final generated MP4 videos.
- **`captions/`**: Text files used for video titles and descriptions.
- **`overlay/`**, **`assets/`**, **`football_logos/`**: Static image assets.

---

## 🌟 Proposed Clean Architecture (Future Vision)

To make the open-source project easier to navigate, we propose the following simplified structure with industry-standard naming conventions. **(Note: The code has not been modified to reflect this yet; this is a guide for future refactoring.)**

```text
football_video_bot/
│
├── core/                   # Replacing 'whoisfav/'. The main bot logic.
│   ├── audio_fetcher.py    # (was songs.py)
│   ├── video_editor.py     # (was edit.py)
│   └── youtube_uploader.py # (was upload.py)
│
├── integrations/           # Social media specific uploaders.
│   ├── facebook_api.py     # (was scripts/facebook.py)
│   └── tiktok_api.py       # (was tiktok.py)
│
├── experiments/            # Replacing 'stream/' and 'test_scrap/'.
│   ├── live_streamer.py    # (was stream/restream.py)
│   └── web_scraper.py      # (was test_scrap/teststream.py)
│
├── data/                   # Grouping all dynamic I/O folders.
│   ├── inputs/             # Assets, overlays, and logos.
│   ├── outputs/            # Final generated videos.
│   ├── audio/              # Downloaded mp3s.
│   └── captions/           # Text scripts.
│
├── .env.example
├── requirements.txt
├── main.py                 # (was app.py) The single, unified entry point.
└── README.md
```

### Why this proposed structure is better:
1. **Meaningful Names**: Folders like `whoisfav/` are ambiguous. `core/` instantly tells a developer where the main logic lives.
2. **Action-Oriented Scripts**: Renaming `songs.py` to `audio_fetcher.py` clearly describes what the script *does*, rather than what it handles.
3. **Consolidation**: Grouping all data (inputs, outputs, audio) into a single `data/` folder keeps the root directory clean and makes it easy to set `.gitignore` rules.
4. **Separation of Concerns**: Moving social media uploaders into an `integrations/` folder separates them from the core video generation logic.
