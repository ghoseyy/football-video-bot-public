import subprocess
import os

# VIDEO_PATH = 'assets/Image.png'
VIDEO_PATH = '/Users/bimalchhetry/Downloads/Image.png'
AUDIO_PATH = 'audio/audio.mp3'
OUTPUT_DIR = 'outputs'
FINAL_VIDEO = 'finalvideo.mp4'
TEMP_VIDEO_PATH = os.path.join(OUTPUT_DIR, '___temp.mp4')
DURATION = 10  # seconds

def image_to_video(image_path, output_path, duration=10):
    """Convert an image to a silent video of specified duration using FFmpeg"""
    print(f"🖼️ Converting image to {duration}s video...")
    cmd = [
        'ffmpeg', '-y',
        '-loop', '1',
        '-i', image_path,
        '-c:v', 'libx264',
        '-t', str(duration),
        '-pix_fmt', 'yuv420p',
        '-vf', 'scale=3840:2160',
        output_path
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def combine_video_audio(video_path, audio_path, output_path):
    """Combine video and audio using FFmpeg"""
    print(f"🎬 Merging {video_path} + {audio_path} → {output_path}")
    cmd = [
        'ffmpeg', '-y',
        '-i', video_path,
        '-i', audio_path,
        '-c:v', 'copy',
        '-c:a', 'aac',
        '-map', '0:v:0',
        '-map', '1:a:0',
        '-shortest',
        output_path
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Determine if it's an image
    is_image = VIDEO_PATH.lower().endswith(('.png', '.jpg', '.jpeg'))

    try:
        if is_image:
            image_to_video(VIDEO_PATH, TEMP_VIDEO_PATH, duration=DURATION)
            video_input_path = TEMP_VIDEO_PATH
        else:
            video_input_path = VIDEO_PATH

        final_path = os.path.join(OUTPUT_DIR, FINAL_VIDEO)
        combine_video_audio(video_input_path, AUDIO_PATH, final_path)
        print(f"✅ Final video saved: {final_path}")
    
    finally:
        # Clean up temporary video
        if os.path.exists(TEMP_VIDEO_PATH):
            os.remove(TEMP_VIDEO_PATH)
            print("🧹 Temp video cleaned up.")
