import yt_dlp

def get_live_url(video_url):
    ydl_opts = {
        'quiet': True,
        'skip_download': True,
        'force_generic_extractor': False,
        'format': 'best',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(video_url, download=False)
        return info['url']

video_url = "https://youtu.be/7fV83rqeuok"
live_stream_url = get_live_url(video_url)
print("Stream URL:", live_stream_url)
