import os
import logging
import requests
import time

# --- Configuration ---
PAGE_ID = "688450337687378"
PAGE_ACCESS_TOKEN = "EAAQSNTulAK0BPEItKe8kvyZBZApMtALoRuV9DTbtyOlzoYxdtuSxNsnZBqRwHREUWrMWfiZCI8M0ZCMu3pVaZCBUZCoCwL2oZAftaoV5vxEZCAh5fwkKXdmamFWUXNch5iU7yUVS8EvNZA1xkbsTJ8rUhktdCyWKdGIzIyKtRalYnfVDEQDzwCZCozGCJPsZAeGnOaMHLfbQ"
VIDEO_FOLDER = 'outputs'
CAPTION_FILE = 'captions/script.txt'

# --- Logging Setup ---
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def read_caption(caption_path):
    if not os.path.exists(caption_path):
        logging.error(f"❌ Caption file not found: {caption_path}")
        return None
    with open(caption_path, 'r', encoding='utf-8') as f:
        caption = f.read().strip()
        logging.info(f"📄 Caption read: {caption[:60]}{'...' if len(caption) > 60 else ''}")
        return caption

def upload_video_to_facebook(video_path, caption):
    url = f"https://graph-video.facebook.com/v19.0/{PAGE_ID}/videos"

    logging.info(f"🚀 Uploading video: {video_path}")

    try:
        with open(video_path, 'rb') as video_file:
            files = {
                'source': (os.path.basename(video_path), video_file, 'video/mp4')
            }
            data = {
                'access_token': PAGE_ACCESS_TOKEN,
                'description': caption
            }
            response = requests.post(url, files=files, data=data)

        logging.info(f"Response Status Code: {response.status_code}")
        logging.info(f"Response Body: {response.text}")

        if response.status_code == 200:
            video_id = response.json().get("id")
            logging.info(f"✅ Video uploaded successfully! Video ID: {video_id}")
        else:
            logging.error(f"❌ Upload failed with code {response.status_code}: {response.text}")

    except Exception as e:
        logging.error(f"❌ Exception occurred during upload: {e}")

def main():
    caption_path = os.path.join(CAPTION_FILE)
    caption = read_caption(caption_path)
    if not caption:
        logging.error("No caption found, aborting upload.")
        return

    for filename in os.listdir(VIDEO_FOLDER):
        if filename.endswith(".mp4"):
            video_path = os.path.join(VIDEO_FOLDER, filename)
            upload_video_to_facebook(video_path, caption)
            time.sleep(10)  # To avoid hitting API rate limits

if __name__ == "__main__":
    main()
