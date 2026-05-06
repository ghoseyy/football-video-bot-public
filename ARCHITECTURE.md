# 🏗 Football Video Bot: Architecture & File Structure

This document provides a detailed breakdown of every file and directory in the project, explaining their specific roles and how they connect with one another.

---

## 📂 Root Directory Files

- **`app.py`**
  The main entry point of the project. Running this script executes the primary video creation and upload pipeline by sequentially triggering the scripts inside the `whoisfav/` directory.

- **`main.py`**
  An alternative or legacy entry point. Similar to `app.py`, but it executes the pipeline defined in the `scripts/` folder (e.g., `generate_video.py` and `upload.py`).

- **`tiktok.py`**
  A standalone script for uploading videos to TikTok. It handles TikTok's PKCE OAuth2 authorization flow and video publishing API.

- **`requirements.txt`**
  Contains all the Python dependencies (like `google-api-python-client`, `moviepy`, `requests`) required to run the bot.

- **`.env.example`**
  A template for environment variables. You must copy this to `.env` and fill it with your own API keys, stream keys, and client secrets.

- **`client_secret.json.example`**
  A template representing the format expected for Google/YouTube OAuth2 client secrets.

- **`README.md`** & **`SKILL.md`**
  Documentation files. `README.md` provides an overview, while `SKILL.md` offers a step-by-step setup guide.

---

## 📁 Core Logic Folders

### 1. `whoisfav/` (Primary Pipeline)
This folder contains the core scripts executed by `app.py`.
- **`songs.py`**: Connects to the Jamendo API to find and download copyright-free background music. Keeps track of downloaded tracks to avoid repetition.
- **`edit.py`**: The video editor. It takes background images/videos, overlays logos or text, and merges them with the audio fetched by `songs.py` using FFmpeg and `moviepy`.
- **`upload.py`**: The YouTube uploader. Authenticates using your `.env` or `client_secret.json` credentials and uploads the final video to your YouTube channel.

### 2. `scripts/` (Alternative Pipeline & Extras)
Contains alternative scripts and social media integrations.
- **`generate_video.py`**: A complex version of the video editor using `moviepy` to assemble text clips, audio, and background images.
- **`upload.py`**: Another YouTube upload script, functioning similarly to the one in `whoisfav/`.
- **`facebook.py`**: A script designed to upload the generated videos directly to a Facebook Page using the Facebook Graph API.
- **`test.py`**: A playground script for testing minor Python functions or API calls.

### 3. `stream/` (Live Streaming Experiments)
Contains scripts designed for live restreaming or manipulating active streams.
- **`a.py` & `restream.py`**: Scripts that take an active HLS stream (`.m3u8`), apply visual overlays (like `face.png`), and restream them to a YouTube RTMP endpoint using FFmpeg.
- **`id.py`**: A utility script (using `yt-dlp` logic) to extract the raw live stream URL from a YouTube video URL.

### 4. `test_scrap/` (Web Scraping & GUI Rendering)
- **`teststream.py`**: A highly advanced experimental script that uses `PyQt6` to render HTML (like a live scoreboard) into a headless browser window, captures the frames, and pipes them directly to FFmpeg to stream live to YouTube.

---

## 📁 Data & Asset Folders

- **`audio/`**
  Stores downloaded MP3 files (like `audio.mp3`) and tracks which songs have already been used via `downloaded_audio_ids.txt`.
- **`outputs/`**
  The destination folder for the final, edited MP4 videos ready for upload.
- **`captions/`**
  Contains text files (like `script.txt`). The first line is typically used as the video title, the body as the description, and comma-separated tags at the bottom.
- **`football_logos/`**
  A repository of PNG logos for various football clubs. Contains scripts (`logos.py`, `organize_logos.py`) to manage, download, or sort these images.
- **`overlay/`** & **`assets/`**
  Directories storing static graphical assets (PNGs, JPEGs) that are superimposed over the videos during the editing phase.

---

## 🔄 How It All Connects

If you run `python3 app.py`, the flow looks like this:
1. `app.py` calls `whoisfav/songs.py` ➔ Saves `audio.mp3` to `audio/`.
2. `app.py` calls `whoisfav/edit.py` ➔ Combines `audio/audio.mp3` with assets from `overlay/` and saves `outputs/finalvideo.mp4`.
3. `app.py` calls `whoisfav/upload.py` ➔ Reads `captions/script.txt`, logs into YouTube using `.env`/`client_secret.json`, and uploads `outputs/finalvideo.mp4`.
