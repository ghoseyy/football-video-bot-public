# import logging
# import os
# import pickle
# from google.auth.transport.requests import Request
# from google_auth_oauthlib.flow import InstalledAppFlow
# from googleapiclient.discovery import build
# from googleapiclient.http import MediaFileUpload
# from googleapiclient.errors import HttpError
# import time

# # Setup logging
# logging.basicConfig(level=logging.INFO)

# # Constants
# SCOPES = ['https://www.googleapis.com/auth/youtube.upload']
# CLIENT_SECRET_FILE = 'client_secret.json'
# video_football = 'token_football.pickle'
# football_video = 'data/outputs'
# DESCRIPTIONS_FOLDER = 'data/captions'
# footballbyte = os.getenv('YOUTUBE_CHANNEL_ID', 'YOUR_CHANNEL_ID_HERE')

# def authenticate_youtube(client_secret_file, token_pickle_file):
#     logging.info(f"Authenticating using: {token_pickle_file}")
#     creds = None

#     if os.path.exists(token_pickle_file):
#         with open(token_pickle_file, 'rb') as token:
#             creds = pickle.load(token)

#     if not creds or not creds.valid:
#         if creds and creds.expired and creds.refresh_token:
#             logging.info("Refreshing expired credentials...")
#             creds.refresh(Request())
#         else:
#             logging.info("Initiating new OAuth flow...")
#             flow = InstalledAppFlow.from_client_secrets_file(
#                 client_secret_file,
#                 SCOPES
#             )
#             creds = flow.run_local_server(port=0, access_type='offline', prompt='consent')
#             with open(token_pickle_file, 'wb') as token:
#                 pickle.dump(creds, token)
#             logging.info(f"New token saved: {token_pickle_file}")
#     else:
#         logging.info("Credentials loaded and valid.")
    
#     return build('youtube', 'v3', credentials=creds)

# def read_description(channel):
#     description_file = os.path.join(DESCRIPTIONS_FOLDER, f"{channel}.txt")
#     if not os.path.exists(description_file):
#         logging.error(f"Description file for {channel} not found!")
#         return None, None, None

#     with open(description_file, 'r', encoding='utf-8') as file:
#         lines = file.readlines()
#         full_text = ''.join(lines).strip()
#         title = lines[0].strip()[:100] if lines else 'Untitled'
#         tags = [tag.strip() for tag in lines[7].strip().split(',')] if len(lines) >= 8 else []

#     return title, full_text, tags

# def upload_video(youtube, file_path, title, description, tags, channel_id):
#     logging.info(f"Uploading video: {file_path} to channel: {channel_id}")

#     if len(','.join(tags)) > 500:
#         tags = tags[:500 // len(tags)]  # Truncate tags safely

#     body = {
#         'snippet': {
#             'title': title,
#             'description': description,
#             'tags': tags,
#             'categoryId': '17', # changed 15 to 17 for sports category
#             'channelId': channel_id
#         },
#         'status': {
#             'privacyStatus': 'public'
#         }
#     }

#     media = MediaFileUpload(file_path, chunksize=-1, resumable=True)
#     request = youtube.videos().insert(part='snippet,status', body=body, media_body=media)

#     response = None
#     retries = 0
#     while response is None:
#         try:
#             status, response = request.next_chunk()
#             if status:
#                 logging.info(f"Uploaded {int(status.progress() * 100)}%")
#         except HttpError as e:
#             logging.error(f"HttpError occurred: {e}")
#             retries += 1
#             if retries > 5:
#                 logging.error("Max retries exceeded. Giving up.")
#                 return
#             time.sleep(retries)

#     if response:
#         logging.info(f"Upload complete! Video ID: {response['id']}")
#     else:
#         logging.error("Upload failed.")

# def process_videos(youtube, upload_folder, channel_id, channel_name):
#     for file_name in os.listdir(upload_folder):
#         if file_name.endswith('.mp4'):
#             file_path = os.path.join(upload_folder, file_name)
#             title, description, tags = read_description(channel_name)
#             if title and description and tags is not None:
#                 upload_video(youtube, file_path, title, description, tags, channel_id)

# def main():
#     football_video_1 = authenticate_youtube(CLIENT_SECRET_FILE, video_football)

#     logging.info("Uploading videos...")
#     process_videos(football_video_1, football_video, footballbyte, 'script')

#     logging.info("All videos processed!")

# if __name__ == '__main__':
#     main()
