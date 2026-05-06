# Football Video Bot ⚽️🎬

Automate the creation and uploading of football-related videos to YouTube. This bot handles audio generation, video editing, and seamless uploading using the YouTube Data API.

## Features

- **Automated Workflow**: Run a single script to process and upload videos.
- **YouTube Integration**: OAuth2 authentication for secure video uploads.
- **Video Editing**: Powered by `moviepy` for creating engaging content.
- **Scalable**: Easily configurable for different channels and categories.

## Project Structure

- `app.py`: The main entry point that executes the workflow.
- `whoisfav/`: Contains the core logic scripts:
  - `songs.py`: Handles audio/song processing.
  - `edit.py`: Manages video editing and overlays.
  - `upload.py`: Handles YouTube authentication and video uploading.
- `requirements.txt`: Project dependencies.

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/ghoseyy/football_video_bot.git
   cd football_video_bot
   ```

2. **Set up a virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

1. **YouTube API Credentials**:
   - Go to the [Google Cloud Console](https://console.cloud.google.com/).
   - Create a project and enable the **YouTube Data API v3**.
   - Create **OAuth 2.0 Client IDs** and download the `client_secret.json`.
   - Place `client_secret.json` in the root directory of this project.

2. **Pickle Token**:
   - On the first run, the script will prompt you to authenticate in your browser.
   - It will generate a `token_football.pickle` file (saved in `scripts/`) to store your session.

## Usage

To start the automated process, simply run:

```bash
python3 main.py
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
