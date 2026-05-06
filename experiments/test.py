from moviepy.editor import VideoFileClip, AudioFileClip, ImageClip, TextClip, CompositeVideoClip
from gtts import gTTS
from datetime import datetime
import os
from moviepy.editor import ColorClip
import unicodedata
import re
from TTS.api import TTS

# --- CLEAN SCRIPT FUNCTION ---
def clean_script(text):
    import unicodedata
    import re

    # Normalize unicode characters to standard form (e.g., curly quotes)
    text = unicodedata.normalize("NFKC", text)

    # Replace smart quotes/apostrophes with standard
    text = text.replace('“', '"').replace('”', '"')
    text = text.replace("‘", "'").replace("’", "'")

    # Remove emojis (optional)
    text = re.sub(r'[\U00010000-\U0010ffff]', '', text)

    # Allow standard punctuation, remove weird symbols
    text = re.sub(r"[^a-zA-Z0-9\s.,!?;:'\"()\-_]", '', text)

    # Fix spacing around punctuation
    text = re.sub(r'\s{2,}', ' ', text)
    text = re.sub(r'\s+([.,!?;:])', r'\1', text)
    text = re.sub(r'([.,!?;:])([^\s])', r'\1 \2', text)

    # Fix triple/multiple dots
    text = re.sub(r'\.{3,}', '...', text)

    # Clean stray dots
    text = re.sub(r'(?<!\w)\.(?!\w)', '', text)

    return text.strip()

def fix_quotes_and_spacing(text):
    # Fix double spaces after punctuation
    text = re.sub(r'\s{2,}', ' ', text)

    # Fix missing space after punctuation
    text = re.sub(r'([.!?;:])([^\s])', r'\1 \2', text)

    # Standardize quotation marks
    text = text.replace('“', '"').replace('”', '"')
    text = text.replace("‘", "'").replace("’", "'")
    
    return text


# --- FORMAT CAPTION FUNCTION ---
def format_caption(caption):
    # Ensure proper newline separation
    caption = caption.replace('. "', '."\n').replace('!"', '!"\n').replace('? "', '?"\n')

    lines = caption.strip().split('\n')
    if not lines or all(not line.strip() for line in lines):
        raise ValueError("[✗] Caption file is empty or invalid.")
    headline = lines[0].replace("🚨", "").replace("𝐁𝐑𝐄𝐀𝐊𝐈𝐍𝐆:", "BREAKING NEWS:")
    rest = "\n".join(lines[1:]).replace("❌", "-")
    return f"{headline.strip()}\n{rest.strip()}"


def generate_voiceover(script_text, out_path="data/audio/voice.wav"):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    # You can choose a different model if preferred (see below)
    tts = TTS(model_name="tts_models/en/ljspeech/vits", progress_bar=False)

    # Generate and save the speech
    tts.tts_to_file(text=script_text, file_path=out_path)
    print(f"[✓] Coqui TTS voiceover saved to {out_path}")

# --- FIND FIRST MEDIA FILE FUNCTION ---
def find_media_file(directory="data/inputs"):
    for fname in os.listdir(directory):
        if fname.lower().endswith(('.jpg', '.png', '.mp4')):
            return os.path.join(directory, fname)
    raise FileNotFoundError("[✗] No image or video file found in assets/")

# --- CREATE VIDEO WITH SCROLLING TICKER FUNCTION ---
def create_video(image_or_video_path, audio_path="data/audio/voice.mp3", out_path="data/outputs/final_output.mp4", script=None, subtitle_y_offset=20):
    audio = AudioFileClip(audio_path)
    duration = audio.duration

    # Media clip (image or video)
    if image_or_video_path.lower().endswith(('.jpg', '.png')):
        clip = ImageClip(image_or_video_path).set_duration(duration).set_audio(audio)
    else:
        video_clip = VideoFileClip(image_or_video_path)
        clip = video_clip.subclip(0, min(duration, video_clip.duration)).set_audio(audio)

    # Flatten and clean ticker text
    flat_script = " ".join(script.replace('\n', ' ').split())
    ticker_text = f"   {flat_script}   "  # Padding for smooth loop
    char_width_px = 28  # Approximate width per character
    estimated_width = int(len(ticker_text) * char_width_px)

    # Create ticker text
    try:
        ticker_text_clip = TextClip(
            ticker_text,
            fontsize=50,
            color='black',
            font="Roboto-Bold",
            bg_color="yellow",
            stroke_width=1,
            stroke_color='black',
            size=(estimated_width, 100),
            method="caption"
        )
    except Exception:
        print("[!] Roboto-Bold not found. Using default font.")
        ticker_text_clip = TextClip(
            ticker_text,
            fontsize=50,
            color='black',
            bg_color="yellow",
            stroke_width=1,
            stroke_color='black',
            size=(estimated_width, 100),
            method="caption"
        )

    # Create background yellow bar for ticker
    ticker_bar_height = 100
    ticker_bg = ColorClip(size=(clip.w, ticker_bar_height), color=(255, 255, 0)) \
        .set_duration(duration) \
        .set_position(("center", clip.h - ticker_bar_height - subtitle_y_offset))

    # Animate ticker scrolling immediately
    scroll_speed = (ticker_text_clip.w + clip.w) / duration
    ticker_text_scrolling = ticker_text_clip.set_position(
        lambda t: (clip.w - t * scroll_speed, clip.h - ticker_bar_height - subtitle_y_offset)
    ).set_duration(duration)

    # Combine video, background yellow bar, and ticker text
    final = CompositeVideoClip([clip, ticker_bg, ticker_text_scrolling])
    final.write_videofile(out_path, fps=30, codec='libx264', audio_codec='aac')
    print(f"[✓] Final video with scrolling ticker saved to {out_path}")

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    caption_file_path = "data/captions/script.txt"
    if not os.path.exists(caption_file_path):
        raise FileNotFoundError(f"[✗] Caption file not found: {caption_file_path}")

    with open(caption_file_path, "r", encoding="utf-8") as f:
        raw_caption = f.read()

    formatted_script = format_caption(raw_caption)
    cleaned_script = fix_quotes_and_spacing(clean_script(formatted_script))
    print("[i] Script generated:\n", cleaned_script)

    IMAGE_OR_VIDEO = find_media_file()
    VOICE_PATH = "data/audio/voice.mp3"

    output_dir = "data/outputs"
    os.makedirs(output_dir, exist_ok=True)
    safe_headline = re.sub(r'[^\w\-_.]', '', cleaned_script.splitlines()[0][:30].replace(" ", "_"))
    OUTPUT_PATH = os.path.join(output_dir, f"{safe_headline}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4")

    generate_voiceover(cleaned_script, VOICE_PATH)
    create_video(IMAGE_OR_VIDEO, VOICE_PATH, OUTPUT_PATH, cleaned_script, subtitle_y_offset=20)