import sys
import subprocess
import numpy as np
from PyQt6.QtWidgets import QApplication
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QImage

import os
# Your YouTube RTMP stream details
STREAM_URL = "rtmp://a.rtmp.youtube.com/live2"
STREAM_KEY = os.getenv('YOUTUBE_STREAM_KEY', 'YOUR_STREAM_KEY_HERE')  # Replace with your actual stream key
RTMP_URL = f"{STREAM_URL}/{STREAM_KEY}"

# The HTML content you want to display and stream
html_content = """
<html>
<body style="background:#000; color:#fff; font-size:40px; text-align:center;">
<div>Man City 1 - 0 Wydad Casablanca</div>
<div id="timer">29:00</div>
<script>
let seconds = 1740;
setInterval(() => {
    seconds++;
    let m = Math.floor(seconds / 60);
    let s = seconds % 60;
    document.getElementById('timer').innerText = m.toString().padStart(2, '0') + ':' + s.toString().padStart(2, '0');
}, 1000);
</script>
</body>
</html>
"""

app = QApplication(sys.argv)

# Create the web engine view and load the HTML content
web = QWebEngineView()
web.setHtml(html_content)
width, height = 640, 360
web.resize(width, height)
web.show()

# FFmpeg command to accept raw RGBA video input from stdin and stream to RTMP
ffmpeg_cmd = [
    'ffmpeg',
    '-f', 'rawvideo',
    '-pix_fmt', 'rgba',
    '-s', f'{width}x{height}',
    '-r', '30',
    '-i', '-',  # Input from stdin
    '-c:v', 'libx264',
    '-pix_fmt', 'yuv420p',
    '-preset', 'veryfast',
    '-f', 'flv',
    RTMP_URL
]

ffmpeg_proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

def capture_and_stream():
    pixmap = web.grab()  # grab widget content as QPixmap
    image = pixmap.toImage().convertToFormat(QImage.Format.Format_RGBA8888)

    # Convert QImage bits to numpy array safely
    ptr = image.constBits()
    ptr.setsize(image.sizeInBytes())
    arr = np.frombuffer(ptr, dtype=np.uint8)

    # Write raw bytes to ffmpeg stdin
    try:
        ffmpeg_proc.stdin.write(arr.tobytes())
    except BrokenPipeError:
        print("FFmpeg pipe broken, stopping timer")
        timer.stop()

def on_load_finished(ok):
    if ok:
        print("Page loaded successfully, starting capture timer...")
        timer.start(33)  # ~30 fps
    else:
        print("Failed to load the page.")

web.loadFinished.connect(on_load_finished)

timer = QTimer()
timer.timeout.connect(capture_and_stream)

sys.exit(app.exec())
