# video-downloader

Download a video from a URL. One script, no account, no fuss.

Built on [yt-dlp](https://github.com/yt-dlp/yt-dlp) — it supports YouTube and hundreds of other sites. This script is just a friendly wrapper around it: paste a URL, pick a quality, get the file.

## Features

- Download one video by pasting its URL
- Batch mode: download a list of URLs from a text file
- Quality choice: `best`, `1080p`, `720p`, or `audio` (MP3 only)
- Choose your output folder
- Clean progress bar (percent, speed, ETA)
- Friendly error messages — no scary tracebacks

## Install

You need Python 3.9+.

```bash
# 1. Install yt-dlp
pip install yt-dlp

# 2. (Optional, only for MP3 audio) Install ffmpeg
# Ubuntu / Debian:
sudo apt install ffmpeg
# macOS (Homebrew):
brew install ffmpeg
# Windows: download from https://ffmpeg.org/download.html
# and add it to PATH.
```

Then download this repo:

```bash
git clone https://github.com/shrullxander/video-downloader.git
cd video-downloader
```

Or just grab `video_downloader.py` — that single file is the whole tool.

## Usage

```bash
# Download one video, best quality (default)
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ"

# Download in 1080p
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --quality 1080p

# Audio only, saved as MP3 (needs ffmpeg)
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --quality audio

# Save to a different folder
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --output ./my-videos

# Batch mode: one URL per line
python3 video_downloader.py --file urls.txt
python3 video_downloader.py --file urls.txt --quality 720p

# No arguments? It asks you to paste a URL.
python3 video_downloader.py
```

`urls.txt` looks like this:

```text
# lines starting with # are comments, blank lines are ignored
https://www.youtube.com/watch?v=aqz-KE-bpKQ
https://www.youtube.com/watch?v=another-video-id
```

Downloaded files land in `./downloads` by default, named like:

```text
Big Buck Bunny [aqz-KE-bpKQ].mp4
```

## Options

| Option | What it does |
| --- | --- |
| `URL` | Video URL to download |
| `--file, -f FILE` | Text file with one URL per line (batch mode) |
| `--quality, -q` | `best` (default), `1080p`, `720p`, `audio` |
| `--output, -o FOLDER` | Output folder (default: `downloads`) |
| `--version` | Show version |
| `--help` | Show all options |

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `yt-dlp is not installed` | Run `pip install yt-dlp` |
| `ffmpeg was not found` (audio mode) | Install ffmpeg, or use `--quality best` / `1080p` |
| `video is private / unavailable` | The video can't be downloaded without access |
| `sign-in / bot confirmation` | Open the video in your browser first, or try another video |
| `network problem` | Check your internet and try again |

If a download fails in batch mode, the script keeps going with the next URL and lists the failed ones at the end.

## Please use it responsibly

Only download videos you have the right to download — your own videos, public-domain videos, Creative Commons videos, or videos where the creator allows downloading. Respect the terms of the site you're downloading from and the rights of creators.

## License

MIT — see `LICENSE`.
