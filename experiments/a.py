import subprocess
import os
import sys

def main():
    # Direct HLS stream URL (.m3u8)
    live_stream_url = "https://cyclingstreams.live/hls/S1.m3u8"

    # YouTube stream key (replace with your actual key)
    import os
    stream_key = os.getenv('YOUTUBE_STREAM_KEY', 'YOUR_STREAM_KEY_HERE')
    rtmp_url = f"rtmp://a.rtmp.youtube.com/live2/{stream_key}"

    # Overlay image path (transparent PNG)
    overlay_path = "face.png"

    # Check if overlay image exists
    if not os.path.isfile(overlay_path):
        print(f"Error: Overlay image file '{overlay_path}' not found.")
        sys.exit(1)

    # HTTP headers to access the stream
    headers = (
        "Referer: https://cyclingstreams.net/\r\n"
        "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Safari/605.1.15\r\n"
    )

    # Build ffmpeg command
    ffmpeg_command = [
        "ffmpeg",
        "-re",
        "-headers", headers,
        "-i", live_stream_url,
        "-i", overlay_path,
        "-filter_complex", "[1:v]scale=100:100[ovl];[0:v][ovl]overlay=10:10",
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-c:a", "aac",
        "-b:a", "128k",
        "-f", "flv",
        rtmp_url
    ]

    print("Running ffmpeg command...")
    try:
        subprocess.run(ffmpeg_command, check=True)
    except subprocess.CalledProcessError as e:
        print(f"ffmpeg exited with error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
