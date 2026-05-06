# import subprocess

# # Paste the HLS URL extracted earlier
# live_stream_url = "https://funn-g1163.huibo.tv/DGI/H2102/chunks.m3u8?p=49&cf=1748786398&d=&ip=126.37.212.112&e=1749986998&h=c75748b48e18dcf719cbd2ef19fe946e"
# # Replace this with your YouTube stream key
# stream_key = os.getenv('YOUTUBE_STREAM_KEY', 'YOUR_STREAM_KEY_HERE')
# rtmp_url = f"rtmp://a.rtmp.youtube.com/live2/{stream_key}"

# # FFmpeg command
# ffmpeg_command = [
#     "ffmpeg",
#     "-re",
#     "-i", live_stream_url,
#     "-c:v", "copy",
#     "-c:a", "aac",
#     "-f", "flv",
#     rtmp_url
# ]

# # Run the command
# subprocess.run(ffmpeg_command)

# # https://sportbn.com/
import subprocess
import os

# HLS stream URL
live_stream_url = "https://techcabal.net/clip/s2.html"

# YouTube stream key
stream_key = os.getenv('YOUTUBE_STREAM_KEY', 'YOUR_STREAM_KEY_HERE')
rtmp_url = f"rtmp://a.rtmp.youtube.com/live2/{stream_key}"

# Overlay image or video (e.g., transparent PNG or WEBM)
overlay_path = "face.png"  # use a  transparent image with alpha

# FFmpeg command with scaling and overlay
ffmpeg_command = [
    "ffmpeg",
    "-re",
    "-i", live_stream_url,
    "-i", overlay_path,
    "-i", overlay_path,
    "-filter_complex",
    "[1:v]scale=100:100[ovl1];[2:v]scale=100:100[ovl2];"
    "[0:v][ovl1]overlay=10:10[tmp1];"
    "[tmp1][ovl2]overlay=W-w-10:10",
    "-c:v", "libx264",
    "-preset", "veryfast",
    "-c:a", "aac",
    "-b:a", "128k",
    "-f", "flv",
    rtmp_url
]

# Run the command
subprocess.run(ffmpeg_command)
