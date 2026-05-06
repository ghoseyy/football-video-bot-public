import os
import requests
import time

# Config
CLIENT_ID = os.getenv('JAMENDO_CLIENT_ID', 'YOUR_CLIENT_ID_HERE')  # Your Jamendo client_id
BASE_API_URL = 'https://api.jamendo.com/v3.0/tracks'
AUDIO_DIR = 'data/audio'
RECORD_FILE = os.path.join(AUDIO_DIR, 'downloaded_audio_ids.txt')
AUDIO_FILE_NAME = 'audio.mp3'  # Always save as this filename

def create_directory(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)

def load_downloaded_audio_ids(record_file):
    if not os.path.exists(record_file):
        return set()
    with open(record_file, 'r') as f:
        return set(line.strip() for line in f.readlines())

def save_audio_id(audio_id, record_file):
    with open(record_file, 'a') as f:
        f.write(f"{audio_id}\n")

def download_audio(url, save_path, max_retries=5):
    headers = {'User-Agent': 'Mozilla/5.0'}
    for attempt in range(max_retries):
        try:
            response = requests.get(url, headers=headers, stream=True, timeout=10)
            response.raise_for_status()
            with open(save_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            print(f"✅ Downloaded audio: {save_path}")
            return True
        except requests.RequestException as e:
            print(f"⚠️ Attempt {attempt + 1} failed: {e}")
            time.sleep(2 ** attempt)
    print(f"❌ Failed to download audio after {max_retries} attempts.")
    return False

def fetch_tracks(client_id, limit=50, offset=0):
    params = {
        'client_id': client_id,
        'format': 'json',
        'limit': limit,
        'offset': offset,
        'order': 'popularity_total',
        'include': 'musicinfo',
    }
    try:
        response = requests.get(BASE_API_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        print(f"🔎 API returned {len(data.get('results', []))} tracks at offset {offset}.")
        return data.get('results', [])
    except requests.RequestException as e:
        print(f"❌ Failed to fetch tracks: {e}")
        return []

def main():
    create_directory(AUDIO_DIR)
    downloaded_ids = load_downloaded_audio_ids(RECORD_FILE)

    print(f"🔍 Fetching tracks from Jamendo API...")
    limit = 50
    offset = 0
    new_track_downloaded = False

    while not new_track_downloaded:
        tracks = fetch_tracks(CLIENT_ID, limit=limit, offset=offset)
        if not tracks:
            print("⚠️ No more tracks found or API limit reached.")
            break

        for track in tracks:
            track_id = str(track['id'])
            if track_id in downloaded_ids:
                print(f"⏭️ Track {track_id} already downloaded. Skipping...")
                continue

            audio_url = track.get('data/audio')
            if not audio_url:
                print(f"⚠️ No audio URL for track {track_id}. Skipping...")
                continue

            save_path = os.path.join(AUDIO_DIR, AUDIO_FILE_NAME)

            print(f"📝 Saving audio to: {save_path}")
            print(f"🔗 Audio URL: {audio_url}")

            if download_audio(audio_url, save_path):
                save_audio_id(track_id, RECORD_FILE)
                print("✅ Downloaded one new track as 'audio.mp3'. Stopping for now.")
                new_track_downloaded = True
                break

        offset += limit

    if not new_track_downloaded:
        print("❌ No new tracks found to download.")

if __name__ == "__main__":
    main()
