# Video Creation Guide

This guide walks you through creating a football highlight video using the **Football Video Bot**. Follow each step exactly; the guide assumes you have already set up the repository, installed dependencies, and configured your environment variables.

---

## 1. Capture a Screenshot

1. Locate the screenshot you want to use (e.g., a screenshot of a match report from **Fabrizio Romano**).
2. The image must be in one of the following aspect ratios:
   - **4:5** (portrait)  
   - **9:16** (vertical video for Stories/Reels)
3. If the original image has a different ratio, crop or resize it using any image editor (e.g., GIMP, Photoshop, or the macOS Preview app). Export the final file **without any watermarks** and **without emojis**.

---

## 2. Place the Image in the Project

Copy the prepared image to the input folder and rename it to `image.png`:

```bash
mkdir -p data/inputs
cp /path/to/your/screenshot.png data/inputs/image.png
```

---

## 3. Add the Border Overlay (Optional)

If you want a decorative border around the video, place a PNG file named `overlay.png` in the same folder:

```bash
cp /path/to/your/border_overlay.png data/inputs/overlay.png
```

The bot will automatically apply this overlay before adding the text.

---

## 4. Prepare the Caption Script (Audio Sync)

Create or edit the caption file at `data/captions/script.txt`. This file contains the text that will appear on screen and the timing information for the audio track. **Do not include any emojis**.

Example `script.txt`:

```
00:00:00,Hello fans! Welcome to today’s match recap.
00:00:05,Goal by Player X at the 23rd minute.
00:00:10,Half‑time analysis.
00:00:15,Final score: 2‑1.
```

Each line follows the format `hh:mm:ss,Caption text`. Adjust the timestamps to match the length of your audio track.

---

## 5. Run the Bot

From the project root, execute the main script:

```bash
python3 main.py
```

The bot will:
- Load `data/inputs/image.png` (and optional `overlay.png`).
- Apply the captions from `data/captions/script.txt`.
- Sync the generated audio.
- Produce a video file at `data/outputs/finalvideo.mp4`.

---

## 6. Review / Edit the Output Video

After the script finishes, you can find the video at:

```
data/outputs/finalvideo.mp4
```

Open the file with any media player to verify that the image, overlay, captions, and audio are correctly synchronized. If you need to make adjustments, edit `script.txt` (timestamps or text) and re‑run `python3 main.py`.

---

## 7. Publish to YouTube

The bot’s uploader (`core/youtube_uploader.py`) will automatically upload the video to the channel specified in your `.env` file. Ensure that:
- `YOUTUBE_CLIENT_SECRET` and `YOUTUBE_API_KEY` are correctly set.
- You have authorized the OAuth flow at least once (the `token_football.pickle` file will be created).

If the upload succeeds, the console will print the YouTube video URL.

---

## 8. Verify the Upload

Open a web browser and navigate to the URL printed in the previous step, or simply go to your YouTube channel’s **Videos** tab and confirm that the new video appears.

---

**Congratulations!** You have created, processed, and published a football highlight video using the Football Video Bot.
