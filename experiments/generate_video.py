# from moviepy.editor import VideoFileClip, AudioFileClip, ImageClip, TextClip, CompositeVideoClip
# from gtts import gTTS
# from datetime import datetime
# import os
# from moviepy.editor import ColorClip
# import unicodedata
# import re
# from TTS.api import TTS
# import json
# import tempfile
# from moviepy.video.fx import resize

# # --- CONFIGURATION ---
# # Adjust these settings to customize the video generation
# CHUNK_SIZE = 4  # Number of words to display at once (3-4 recommended)
# FONT_SIZE = 70  # Font size for text (reduced for better horizontal fit)
# PAUSE_BETWEEN_CHUNKS = 0.1  # Pause between text chunks in seconds (reduced for better sync)

# # --- CLEAN SCRIPT FUNCTION ---
# def clean_script(text):
#     # 1. Normalize styled/unicode characters to plain ASCII
#     text = unicodedata.normalize("NFKD", text)
#     text = ''.join([c for c in text if not unicodedata.combining(c)])
    
#     # 2. Replace fancy apostrophes with standard ones
#     text = text.replace(''', "'").replace(''', "'")
    
#     # 3. Remove emojis and non-ASCII characters, except for important punctuation
#     # IMPORTANT: We're explicitly including apostrophe (') in the character class
#     text = re.sub(r'[^\x00-\x7F\'\"!.,?;()\-_\s]+', ' ', text)
    
#     # 4. Collapse multiple spaces
#     return ' '.join(text.strip().split())

# # --- FORMAT CAPTION FUNCTION ---
# def format_caption(caption):
#     lines = caption.strip().split('\n')
#     if not lines or all(not line.strip() for line in lines):
#         raise ValueError("[✗] Caption file is empty or invalid.")
#     headline = lines[0].replace("🚨", "").replace("𝐁𝐑𝐄𝐀𝐊𝐈𝐍𝐆:", "BREAKING NEWS:")
#     rest = "\n".join(lines[1:]).replace("❌", "-")
#     return f"{headline.strip()}\n{rest.strip()}"

# def generate_voiceover(script_text, out_path="data/audio/voice.wav"):
#     os.makedirs(os.path.dirname(out_path), exist_ok=True)

#     # You can choose a different model if preferred (see below)
#     tts = TTS(model_name="tts_models/en/ljspeech/vits", progress_bar=False)

#     # Generate and save the speech
#     tts.tts_to_file(text=script_text, file_path=out_path)
#     print(f"[✓] Coqui TTS voiceover saved to {out_path}")

# # --- GET WORD TIMINGS FUNCTION ---
# def get_word_timings(audio_path, script_text, chunk_size=CHUNK_SIZE):
#     """Get word timings based on audio duration and word count"""
#     audio_clip = AudioFileClip(audio_path)
#     total_duration = audio_clip.duration
#     words = script_text.split()
    
#     # Group words into chunks of 3-4 words for better retention
#     word_chunks = []
#     current_chunk = []
    
#     for word in words:
#         current_chunk.append(word)
        
#         # Check if we should end the chunk (punctuation or size limit)
#         if (len(current_chunk) >= chunk_size or 
#             word.endswith(('.', '!', '?', ':', ';')) or
#             (len(current_chunk) >= 2 and word.endswith(','))):
            
#             word_chunks.append(' '.join(current_chunk))
#             current_chunk = []
    
#     # Add any remaining words
#     if current_chunk:
#         word_chunks.append(' '.join(current_chunk))
    
#     # Calculate timing for each chunk
#     chunk_timings = []
#     total_chunks = len(word_chunks)
    
#     # Add small pauses between chunks for natural feel
#     pause_between_chunks = PAUSE_BETWEEN_CHUNKS
#     total_pause_time = (total_chunks - 1) * pause_between_chunks
#     available_time = total_duration - total_pause_time
    
#     if available_time <= 0:
#         # If audio is too short, use uniform timing
#         time_per_chunk = total_duration / total_chunks
#         for i, chunk in enumerate(word_chunks):
#             start_time = i * time_per_chunk
#             end_time = (i + 1) * time_per_chunk
#             chunk_timings.append({
#                 'text': chunk,
#                 'start': start_time,
#                 'end': end_time
#             })
#     else:
#         # Distribute time with pauses
#         time_per_chunk = available_time / total_chunks
#         current_time = 0
        
#         for i, chunk in enumerate(word_chunks):
#             start_time = current_time
#             end_time = current_time + time_per_chunk
#             chunk_timings.append({
#                 'text': chunk,
#                 'start': start_time,
#                 'end': end_time
#             })
#             current_time = end_time + pause_between_chunks
    
#     return chunk_timings

# # --- CREATE ANIMATED WORD CLIP FUNCTION ---
# def create_animated_chunk_clip(text_chunk, start_time, end_time, video_width, video_height, chunk_index=0):
#     """Create a text clip for a chunk of words with timing and dynamic styling"""
#     duration = end_time - start_time
    
#     max_text_width = int(video_width * 0.85)
    
#     text_length = len(text_chunk)
#     if text_length > 30:
#         dynamic_font_size = FONT_SIZE - 10
#     elif text_length > 20:
#         dynamic_font_size = FONT_SIZE - 5
#     else:
#         dynamic_font_size = FONT_SIZE

#     try:
#         text_clip = TextClip(
#             text_chunk,
#             fontsize=dynamic_font_size,
#             color='white',  # Main font color
#             font="poppins-Bold",
#             stroke_width=4,
#             stroke_color='black',  # White stroke (outline)

#             method="caption",
#             size=(max_text_width, None),
#             align='center'
#         )
#     except Exception:
#         text_clip = TextClip(
#             text_chunk,
#             fontsize=dynamic_font_size,
#             color='white',  # Fallback uses white font
#             stroke_width=4,
#             stroke_color='black',
#             bg_color='rgba(255,255,0,0.8)',
#             method="caption",
#             size=(max_text_width, None),
#             align='center'
#         )

#     text_clip = text_clip.set_position(lambda t: ('center', video_height - text_clip.h - 200))
#     return text_clip.set_duration(duration).set_start(start_time)

#     text_clip = TextClip(
#         text_chunk,
#         fontsize=dynamic_font_size,
#         color='black',  # Fallback uses black font
#         stroke_width=4,
#         stroke_color='white',  # White stroke (outline)
#         bg_color='rgba(255,255,0,0.8)',  # Same yellow background
#         method="caption",
#         size=(max_text_width, None),
#         align='center'
#     )

    
#     # Position in center of video
#     text_clip = text_clip.set_position(('center', 'center'))
    
#     # Set duration and timing
#     return text_clip.set_duration(duration).set_start(start_time)

# # --- FIND FIRST MEDIA FILE FUNCTION ---
# def find_media_file(directory="data/inputs"):
#     for fname in os.listdir(directory):
#         if fname.lower().endswith(('.jpg', '.png', '.mp4')):
#             return os.path.join(directory, fname)
#     raise FileNotFoundError("[✗] No image or video file found in assets/")

# # --- CREATE VIDEO WITH WORD-BY-WORD TEXT FUNCTION ---
# def create_video_with_chunk_timing(image_or_video_path, audio_path="data/audio/voice.mp3", out_path="data/outputs/final_output.mp4", script=None, subtitle_y_offset=20):
#     audio = AudioFileClip(audio_path)
#     duration = audio.duration

#     # Media clip (image or video)
#     if image_or_video_path.lower().endswith(('.jpg', '.png')):
#         clip = ImageClip(image_or_video_path).set_duration(duration).set_audio(audio)
#     else:
#         video_clip = VideoFileClip(image_or_video_path)
#         clip = video_clip.subclip(0, min(duration, video_clip.duration)).set_audio(audio)

#     # Get word chunk timings
#     print("[i] Calculating word chunk timings...")
#     chunk_timings = get_word_timings(audio_path, script)
    
#     # Create animated text clips for each chunk
#     text_clips = []
#     for i, timing in enumerate(chunk_timings):
#         print(f"[i] Chunk {i+1}: '{timing['text']}' - Start: {timing['start']:.2f}s, End: {timing['end']:.2f}s")
#         chunk_clip = create_animated_chunk_clip(
#             timing['text'], 
#             timing['start'], 
#             timing['end'], 
#             clip.w, 
#             clip.h,
#             i # Pass chunk_index
#         )
#         text_clips.append(chunk_clip)
    
#     # Combine all clips
#     final = CompositeVideoClip([clip] + text_clips)
#     final.write_videofile(out_path, fps=30, codec='libx264', audio_codec='aac')
#     print(f"[✓] Final video with word chunk text saved to {out_path}")

# # --- MAIN EXECUTION ---
# if __name__ == "__main__":
#     caption_file_path = "data/captions/script.txt"
#     if not os.path.exists(caption_file_path):
#         raise FileNotFoundError(f"[✗] Caption file not found: {caption_file_path}")

#     with open(caption_file_path, "r", encoding="utf-8") as f:
#         raw_caption = f.read()

#     formatted_script = format_caption(raw_caption)
#     cleaned_script = clean_script(formatted_script)
#     print("[i] Script generated:\n", cleaned_script)

#     IMAGE_OR_VIDEO = find_media_file()
#     VOICE_PATH = "data/audio/voice.mp3"

#     output_dir = "data/outputs"
#     os.makedirs(output_dir, exist_ok=True)
#     OUTPUT_PATH = os.path.join(output_dir, f"finalvideo.mp4")

#     generate_voiceover(cleaned_script, VOICE_PATH)
#     create_video_with_chunk_timing(IMAGE_OR_VIDEO, VOICE_PATH, OUTPUT_PATH, cleaned_script, subtitle_y_offset=20)
from moviepy.editor import VideoFileClip, AudioFileClip, ImageClip, TextClip, CompositeVideoClip
from gtts import gTTS
from datetime import datetime
import os
from moviepy.editor import ColorClip
import unicodedata
import re
from TTS.api import TTS
import json
import tempfile
from moviepy.video.fx import resize

# --- CONFIGURATION ---
# Adjust these settings to customize the video generation
CHUNK_SIZE = 4  # Number of words to display at once (3-4 recommended)
FONT_SIZE = 70  # Font size for text (reduced for better horizontal fit)
PAUSE_BETWEEN_CHUNKS = 0.1  # Pause between text chunks in seconds (reduced for better sync)

# --- CLEAN SCRIPT FUNCTION ---
def clean_script(text):
    # 1. Normalize styled/unicode characters to plain ASCII
    text = unicodedata.normalize("NFKD", text)
    text = ''.join([c for c in text if not unicodedata.combining(c)])
    
    # 2. Replace fancy apostrophes with standard ones
    text = text.replace(''', "'").replace(''', "'")
    
    # 3. Remove emojis and non-ASCII characters, except for important punctuation
    # IMPORTANT: We're explicitly including apostrophe (') in the character class
    text = re.sub(r'[^\x00-\x7F\'\"!.,?;()\-_\s]+', ' ', text)
    
    # 4. Collapse multiple spaces
    return ' '.join(text.strip().split())

# --- FORMAT CAPTION FUNCTION ---
def format_caption(caption):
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

# --- GET WORD TIMINGS FUNCTION ---
def get_word_timings(audio_path, script_text, chunk_size=CHUNK_SIZE):
    """Get word timings based on audio duration and word count"""
    audio_clip = AudioFileClip(audio_path)
    total_duration = audio_clip.duration
    words = script_text.split()
    
    # Group words into chunks of 3-4 words for better retention
    word_chunks = []
    current_chunk = []
    
    for word in words:
        current_chunk.append(word)
        
        # Check if we should end the chunk (punctuation or size limit)
        if (len(current_chunk) >= chunk_size or 
            word.endswith(('.', '!', '?', ':', ';')) or
            (len(current_chunk) >= 2 and word.endswith(','))):
            
            word_chunks.append(' '.join(current_chunk))
            current_chunk = []
    
    # Add any remaining words
    if current_chunk:
        word_chunks.append(' '.join(current_chunk))
    
    # Calculate timing for each chunk
    chunk_timings = []
    total_chunks = len(word_chunks)
    
    # Add small pauses between chunks for natural feel
    pause_between_chunks = PAUSE_BETWEEN_CHUNKS
    total_pause_time = (total_chunks - 1) * pause_between_chunks
    available_time = total_duration - total_pause_time
    
    if available_time <= 0:
        # If audio is too short, use uniform timing
        time_per_chunk = total_duration / total_chunks
        for i, chunk in enumerate(word_chunks):
            start_time = i * time_per_chunk
            end_time = (i + 1) * time_per_chunk
            chunk_timings.append({
                'text': chunk,
                'start': start_time,
                'end': end_time
            })
    else:
        # Distribute time with pauses
        time_per_chunk = available_time / total_chunks
        current_time = 0
        
        for i, chunk in enumerate(word_chunks):
            start_time = current_time
            end_time = current_time + time_per_chunk
            chunk_timings.append({
                'text': chunk,
                'start': start_time,
                'end': end_time
            })
            current_time = end_time + pause_between_chunks
    
    return chunk_timings

# --- CREATE ANIMATED WORD CLIP FUNCTION ---
def create_animated_chunk_clip(text_chunk, start_time, end_time, video_width, video_height, chunk_index=0):
    """Create a text clip for a chunk of words with timing and dynamic styling"""
    duration = end_time - start_time
    
    # Convert text to uppercase
    text_chunk = text_chunk.upper()
    
    max_text_width = int(video_width * 0.85)
    
    text_length = len(text_chunk)
    if text_length > 30:
        dynamic_font_size = FONT_SIZE - 10
    elif text_length > 20:
        dynamic_font_size = FONT_SIZE - 5
    else:
        dynamic_font_size = FONT_SIZE

    try:
        text_clip = TextClip(
            text_chunk,
            fontsize=dynamic_font_size,
            color='black',  # Main font color
            font="poppins-Bold",
            stroke_width=4,
            stroke_color='black',  # Black stroke (outline)
            method="caption",
            size=(max_text_width, None),
            align='center'
            
        )
    except Exception:
        text_clip = TextClip(
            text_chunk,
            fontsize=dynamic_font_size,
            color='black',  # Fallback uses white font
            stroke_width=4,
            stroke_color='black',
            bg_color='rgba(255,255,0,0.8)',
            method="caption",
            size=(max_text_width, None),
            align='center'
        )

    # Position text at the bottom of the video
    text_clip = text_clip.set_position(lambda t: ('center', video_height - text_clip.h - 200))
    return text_clip.set_duration(duration).set_start(start_time)

# --- FIND FIRST MEDIA FILE FUNCTION ---
def find_media_file(directory="data/inputs"):
    for fname in os.listdir(directory):
        if fname.lower().endswith(('.jpg', '.png', '.mp4')):
            return os.path.join(directory, fname)
    raise FileNotFoundError("[✗] No image or video file found in assets/")

# --- FIND OVERLAY IMAGE FUNCTION ---
def find_overlay_image(overlay_path="data/inputs/overlay.png"):
    """Find overlay image at the specified path"""
    
    # First, try the specific path provided
    if os.path.exists(overlay_path):
        return overlay_path
    
    # If the specific path doesn't exist, try to find it in the overlay directory
    overlay_dir = "data/inputs"
    if os.path.exists(overlay_dir):
        for fname in os.listdir(overlay_dir):
            if fname.lower().endswith(('.jpg', '.png')):
                return os.path.join(overlay_dir, fname)
    
    # Also check in assets directory as fallback
    assets_dir = "data/inputs"
    if os.path.exists(assets_dir):
        for fname in os.listdir(assets_dir):
            if 'data/inputs' in fname.lower() and fname.lower().endswith(('.jpg', '.png')):
                return os.path.join(assets_dir, fname)
    
    # Return None if no overlay found (optional overlay)
    return None

# --- CREATE VIDEO WITH OVERLAY AND CHUNK TIMING FUNCTION ---
def create_video_with_overlay_and_chunk_timing(image_or_video_path, overlay_path, audio_path="data/audio/voice.mp3", out_path="data/outputs/final_output.mp4", script=None, subtitle_y_offset=20):
    audio = AudioFileClip(audio_path)
    duration = audio.duration

    # Background media clip (image or video)
    if image_or_video_path.lower().endswith(('.jpg', '.png')):
        background_clip = ImageClip(image_or_video_path).set_duration(duration)
    else:
        video_clip = VideoFileClip(image_or_video_path)
        background_clip = video_clip.subclip(0, min(duration, video_clip.duration))

    # Get dimensions from background
    video_width, video_height = background_clip.w, background_clip.h
    
    # Create the composition layers list starting with background
    composition_clips = [background_clip]

    # Add overlay image if provided
    if overlay_path and os.path.exists(overlay_path):
        print(f"[i] Adding overlay image: {overlay_path}")
        
        try:
            # Create overlay clip at original dimensions
            overlay_clip = ImageClip(overlay_path).set_duration(duration)
            
            # Get original overlay dimensions
            overlay_width, overlay_height = overlay_clip.w, overlay_clip.h
            
            # Use original dimensions - no scaling
            # Position the overlay to cover the entire background (centered)
            overlay_clip = overlay_clip.set_position('center')
            
            composition_clips.append(overlay_clip)
            print(f"[✓] Overlay image added at original dimensions: {overlay_width}x{overlay_height}")
            print(f"[✓] Overlay positioned at center with no scaling")
            
        except Exception as e:
            print(f"[!] Error processing overlay image: {e}")
            print("[i] Proceeding without overlay")
    else:
        print("[i] No overlay image found or provided, proceeding without overlay")

    # Get word chunk timings
    print("[i] Calculating word chunk timings...")
    chunk_timings = get_word_timings(audio_path, script)
    
    # Create animated text clips for each chunk
    text_clips = []
    for i, timing in enumerate(chunk_timings):
        print(f"[i] Chunk {i+1}: '{timing['text']}' - Start: {timing['start']:.2f}s, End: {timing['end']:.2f}s")
        chunk_clip = create_animated_chunk_clip(
            timing['text'], 
            timing['start'], 
            timing['end'], 
            video_width, 
            video_height,
            i # Pass chunk_index
        )
        text_clips.append(chunk_clip)
    
    # Add text clips to composition (they will appear on top)
    composition_clips.extend(text_clips)
    
    # Combine all clips in order: background -> overlay -> text
    final = CompositeVideoClip(composition_clips)
    
    # Set audio to the final composition
    final = final.set_audio(audio)
    
    # Write the final video
    final.write_videofile(out_path, fps=30, codec='libx264', audio_codec='aac')
    print(f"[✓] Final video with overlay and word chunk text saved to {out_path}")

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    caption_file_path = "data/captions/script.txt"
    if not os.path.exists(caption_file_path):
        raise FileNotFoundError(f"[✗] Caption file not found: {caption_file_path}")

    with open(caption_file_path, "r", encoding="utf-8") as f:
        raw_caption = f.read()

    formatted_script = format_caption(raw_caption)
    cleaned_script = clean_script(formatted_script)
    print("[i] Script generated:\n", cleaned_script)

    # Find background image/video and overlay image
    IMAGE_OR_VIDEO = find_media_file()
    OVERLAY_IMAGE = find_overlay_image()  # This will return None if no overlay is found
    VOICE_PATH = "data/audio/voice.mp3"

    output_dir = "data/outputs"
    os.makedirs(output_dir, exist_ok=True)
    OUTPUT_PATH = os.path.join(output_dir, f"finalvideo.mp4")

    print(f"[i] Background media: {IMAGE_OR_VIDEO}")
    if OVERLAY_IMAGE:
        print(f"[i] Overlay image: {OVERLAY_IMAGE}")
    else:
        print("[i] No overlay image found")

    # Generate voiceover
    generate_voiceover(cleaned_script, VOICE_PATH)
    
    # Create video with overlay and chunk timing
    create_video_with_overlay_and_chunk_timing(IMAGE_OR_VIDEO, OVERLAY_IMAGE, VOICE_PATH, OUTPUT_PATH, cleaned_script, subtitle_y_offset=20)