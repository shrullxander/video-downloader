# video-downloader

Download a video from a URL. One script, no account, no fuss.

Built on [yt-dlp](https://github.com/yt-dlp/yt-dlp) — it supports YouTube and hundreds of other sites. This script is just a friendly wrapper around it: paste a URL, pick a quality, get the file.

## Features

- Download one video by pasting its URL
- Batch mode: download a list of URLs from a text file
- Quality choice: `best`, `1080p`, `720p`, or `audio` (MP3 only)
- Subtitles: `--subtitles` (pick a language with `--subtitle-lang`, default `en`), plus `--auto-subtitles` for auto-generated subtitles
- Thumbnails: `--thumbnail` downloads the video's thumbnail image next to the video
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

# Download subtitles too (English by default)
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --subtitles

# Subtitles in another language
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --subtitles --subtitle-lang id

# Also accept auto-generated subtitles when the video has no manual ones
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --subtitles --auto-subtitles

# Download the thumbnail image too (saved next to the video)
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --thumbnail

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
| `--subtitles` | Also download subtitles (default language: `en`) |
| `--subtitle-lang LANG` | Subtitle language, e.g. `en`, `id`, `es` (default: `en`) |
| `--auto-subtitles` | Also accept auto-generated subtitles |
| `--thumbnail` | Also download the video's thumbnail image |
| `--version` | Show version |
| `--help` | Show all options |

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `yt-dlp is not installed` | Run `pip install yt-dlp` |
| `ffmpeg was not found` (audio mode) | Install ffmpeg, or use `--quality best` / `1080p` |
| `no subtitles available in 'en'` | That video has no subtitles in that language — try another language, add `--auto-subtitles`, or download without subtitles |
| `no thumbnail available` | That video has no thumbnail (common for direct file links) — the video itself still downloads normally |
| `video is private / unavailable` | The video can't be downloaded without access |
| `sign-in / bot confirmation` | Open the video in your browser first, or try another video |
| `network problem` | Check your internet and try again |

If a download fails in batch mode, the script keeps going with the next URL and lists the failed ones at the end.

## Honest limits

- **YouTube often blocks downloads from servers and datacenters.** YouTube may answer with a sign-in / bot confirmation instead of the video. This script does not bypass that — open the video in your browser first, or try another video.
- **Quality is a cap, not a guarantee.** `--quality 720p` picks the best format up to 720p when the site offers a choice. If a video only has one format (for example a direct mp4 link), that format is downloaded as-is, whatever its resolution.
- **MP3 needs an audio track.** A video with no audio track can't be saved as MP3; the script will tell you so.
- **Not every video has subtitles.** Subtitles only exist when the uploader (or the site) provides them. If a video has none in your language, the script downloads the video normally and tells you so.
- **Not every video has a thumbnail.** Direct file links (for example a plain `.mp4` URL) usually have no thumbnail, so `--thumbnail` saves nothing for them — the video itself still downloads normally.
- **One video per URL.** A playlist link downloads only that single video, not the whole playlist.

## Please use it responsibly

Only download videos you have the right to download — your own videos, public-domain videos, Creative Commons videos, or videos where the creator allows downloading. Respect the terms of the site you're downloading from and the rights of creators.

## License

MIT — see `LICENSE`.
