import requests
import webbrowser
import hashlib
import secrets
import base64
import json

# TikTok App Credentials
CLIENT_KEY = os.getenv('TIKTOK_CLIENT_KEY', 'YOUR_CLIENT_KEY_HERE')
CLIENT_SECRET = os.getenv('TIKTOK_CLIENT_SECRET', 'YOUR_CLIENT_SECRET_HERE')
REDIRECT_URI = "http://localhost:3455/callback/"  # must be whitelisted in TikTok developer portal

# Generate PKCE values
def generate_pkce():
    code_verifier = secrets.token_urlsafe(64)
    code_challenge = base64.urlsafe_b64encode(
        hashlib.sha256(code_verifier.encode()).digest()
    ).rstrip(b'=').decode()
    return code_verifier, code_challenge

# Step 1: Get Authorization Code
def get_auth_code(code_challenge):
    scope = "video.publish" # scope = "video.publish" previous version
    auth_url = (
        "https://www.tiktok.com/v2/auth/authorize/"
        f"?client_key={CLIENT_KEY}"
        f"&response_type=code"
        f"&scope={scope}"
        f"&redirect_uri={REDIRECT_URI}"
        f"&state=1234"
        f"&code_challenge_method=S256"
        f"&code_challenge={code_challenge}"
    )
    print(f"🔗 Open this URL in your browser:\n{auth_url}")
    webbrowser.open(auth_url)
    auth_code = input("📥 Paste the code from the redirected URL: ")
    return auth_code

# Step 2: Exchange Code for Access Token
def get_access_token(auth_code, code_verifier):
    url = "https://open.tiktokapis.com/v2/oauth/token/"
    payload = {
        "client_key": CLIENT_KEY,
        "client_secret": CLIENT_SECRET,
        "code": auth_code,
        "grant_type": "authorization_code",
        "redirect_uri": REDIRECT_URI,
        "code_verifier": code_verifier
    }
    response = requests.post(url, data=payload)
    return response.json()

# Step 3: Upload & Publish Video
def upload_video(access_token, open_id):
    # 3.1: Request upload URL
    init_url = "https://open.tiktokapis.com/v2/post/publish/video/init/"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    post_info = {
        "open_id": open_id,
        "post_info": {
            "title": "Uploading via TikTok API",
            "privacy_level": "PUBLIC_TO_EVERYONE"
        }
    }
    init_res = requests.post(init_url, headers=headers, json=post_info)
    upload_data = init_res.json()
    video_upload_url = upload_data['data']['upload_url']
    video_id = upload_data['data']['video_id']

    # 3.2: Upload video file
    with open("data/outputs/finalvideo.mp4", "rb") as f:
        video_binary = f.read()

    upload_res = requests.post(
        video_upload_url,
        headers={"Content-Type": "video/mp4"},
        data=video_binary
    )
    if upload_res.status_code == 200:
        print("Video uploaded successfully.")
    else:
        print("Upload failed:", upload_res.text)
        return

    # 3.3: Publish the video
    with open("data/captions/script.txt") as f:
        caption = f.read().strip()

    publish_url = "https://open.tiktokapis.com/v2/post/publish/video/"
    publish_res = requests.post(
        publish_url,
        headers={"Authorization": f"Bearer {access_token}"},
        json={
            "video_id": video_id,
            "open_id": open_id,
            "post_info": {
                "title": caption,
                "privacy_level": "PUBLIC_TO_EVERYONE"
            }
        }
    )
    print("📤 Publish response:", publish_res.json())

# Main
if __name__ == "__main__":
    code_verifier, code_challenge = generate_pkce()
    auth_code = get_auth_code(code_challenge)
    tokens = get_access_token(auth_code, code_verifier)
    print("🔑 Token response:", json.dumps(tokens, indent=2))

    if 'data' in tokens and 'access_token' in tokens['data']:
        access_token = tokens['data']['access_token']
        open_id = tokens['data']['open_id']
        upload_video(access_token, open_id)
    else:
        print("❌ Failed to authenticate or missing data:", tokens)
