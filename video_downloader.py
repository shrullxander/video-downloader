#!/usr/bin/env python3
"""
video-downloader — download a video from a URL with yt-dlp.

Simple, dependency-light: Python 3.9+ standard library + yt-dlp.
No account, no credentials, nothing personal is stored.

Usage:
    python3 video_downloader.py "https://www.youtube.com/watch?v=..."
    python3 video_downloader.py "https://..." --quality 1080p
    python3 video_downloader.py "https://..." --quality audio
    python3 video_downloader.py --file urls.txt
    python3 video_downloader.py --file urls.txt --quality 1080p --output ./my-videos

    # No arguments? It will ask you to paste a URL.
    python3 video_downloader.py

Quality:
    best    best video + best audio available (default)
    1080p   best video up to 1080p + best audio
    720p    best video up to 720p + best audio
    audio   audio only, saved as MP3 (needs ffmpeg)

Only download videos you have the right to download.
See README.md for details.
"""

import argparse
import os
import shutil
import sys

try:
    import yt_dlp
    from yt_dlp.utils import DownloadError
except ImportError:  # Friendly error instead of a traceback.
    print("Error: yt-dlp is not installed.")
    print("Install it first:")
    print("    pip install yt-dlp")
    print("Or see README.md for the full install steps.")
    sys.exit(1)

VERSION = "1.0.0"

QUALITY_FORMATS = {
    "best": "bestvideo+bestaudio/best",
    "1080p": "bestvideo[height<=1080]+bestaudio/best[height<=1080]",
    "720p": "bestvideo[height<=720]+bestaudio/best[height<=720]",
    "audio": "bestaudio/best",
}


def progress_hook(d):
    """Show a clean one-line progress bar."""
    if d["status"] == "downloading":
        total = d.get("total_bytes") or d.get("total_bytes_estimate")
        downloaded = d.get("downloaded_bytes", 0)
        if total:
            percent = downloaded / total * 100
            speed = d.get("speed")
            eta = d.get("eta")
            speed_text = f"{speed / 1024 / 1024:.1f} MB/s" if speed else "? MB/s"
            eta_text = f"{eta}s" if eta is not None else "?s"
            bar = "#" * int(percent // 5) + "-" * (20 - int(percent // 5))
            sys.stdout.write(
                f"\r[{bar}] {percent:5.1f}%  {speed_text}  ETA {eta_text}  "
                f"{d.get('filename', '').split('/')[-1][:60]}"
            )
            sys.stdout.flush()
        else:
            sys.stdout.write(f"\rDownloading... {downloaded / 1024 / 1024:.1f} MB")
            sys.stdout.flush()
    elif d["status"] == "finished":
        sys.stdout.write("\nDone downloading, processing...\n")
        sys.stdout.flush()


def friendly_error(url, error):
    """Turn yt-dlp errors into plain-language messages."""
    message = str(error).lower()
    print(f"\nFailed: {url}")
    if "private" in message:
        print("  Reason: this video is private. You need access to download it.")
    elif "unavailable" in message or "removed" in message or "not available" in message:
        print("  Reason: this video is unavailable or has been removed.")
    elif "geo" in message or "blocked in your country" in message:
        print("  Reason: this video is blocked in your country/region.")
    elif "unsupported url" in message or "no video" in message:
        print("  Reason: this link is not supported. Check the URL and try again.")
    elif "sign in" in message or "login" in message or "confirm you" in message:
        print("  Reason: the site asked for sign-in / bot confirmation.")
        print("  Try opening the video in your browser first, or try another video.")
    elif "network" in message or "timed out" in message or "connection" in message:
        print("  Reason: network problem. Check your internet and try again.")
    elif "ffmpeg" in message:
        print("  Reason: ffmpeg is missing (needed for MP3 / merging).")
        print("  Install ffmpeg, then try again. See README.md.")
    else:
        print(f"  Reason: {error}")


def build_options(quality, output_dir):
    """yt-dlp options for the chosen quality."""
    options = {
        "format": QUALITY_FORMATS[quality],
        "outtmpl": os.path.join(output_dir, "%(title)s [%(id)s].%(ext)s"),
        "progress_hooks": [progress_hook],
        "noprogress": True,
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "restrictfilenames": False,
    }
    if quality == "audio":
        options["postprocessors"] = [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ]
    return options


def download_one(url, quality, output_dir):
    """Download one URL. Returns True on success, False on failure."""
    print(f"\nDownloading: {url}")
    print(f"Quality: {quality}  |  Folder: {output_dir}")
    try:
        with yt_dlp.YoutubeDL(build_options(quality, output_dir)) as ydl:
            ydl.download([url])
    except DownloadError as e:
        friendly_error(url, e)
        return False
    except Exception as e:  # Anything else, still friendly.
        friendly_error(url, e)
        return False
    print("Saved!")
    return True


def read_url_file(path):
    """Read URLs from a text file: one URL per line, # = comment."""
    urls = []
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if line not in urls:  # Skip duplicates, keep order.
                    urls.append(line)
    except FileNotFoundError:
        print(f"Error: file not found: {path}")
        sys.exit(1)
    except OSError as e:
        print(f"Error: cannot read {path}: {e}")
        sys.exit(1)
    if not urls:
        print(f"Error: no URLs found in {path}")
        sys.exit(1)
    return urls


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Download a video from a URL (yt-dlp).",
        epilog="Example: python3 video_downloader.py \"https://www.youtube.com/watch?v=...\" --quality 1080p",
    )
    parser.add_argument("url", nargs="?", help="Video URL to download")
    parser.add_argument("--file", "-f", metavar="FILE",
                        help="Text file with one URL per line (batch mode)")
    parser.add_argument("--quality", "-q", choices=list(QUALITY_FORMATS),
                        default="best",
                        help="best (default), 1080p, 720p, or audio (MP3)")
    parser.add_argument("--output", "-o", metavar="FOLDER", default="downloads",
                        help="Output folder (default: downloads)")
    parser.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    args = parser.parse_args(argv)

    if args.quality == "audio" and not shutil.which("ffmpeg"):
        print("Error: --quality audio needs ffmpeg, but ffmpeg was not found.")
        print("Install ffmpeg first (see README.md), or use --quality best / 1080p.")
        return 1

    os.makedirs(args.output, exist_ok=True)

    if args.file:
        urls = read_url_file(args.file)
    elif args.url:
        urls = [args.url]
    else:
        # Interactive mode: just paste a URL.
        try:
            pasted = input("Paste a video URL (or Ctrl+C to quit): ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nCancelled.")
            return 0
        if not pasted:
            print("No URL given. Nothing to download.")
            return 1
        urls = [pasted]

    print(f"\n{len(urls)} video(s) to download.")

    ok, failed = 0, []
    for url in urls:
        if download_one(url, args.quality, args.output):
            ok += 1
        else:
            failed.append(url)

    print(f"\nFinished: {ok} succeeded, {len(failed)} failed.")
    if failed:
        print("Failed URLs:")
        for url in failed:
            print(f"  - {url}")
        return 1
    print(f"Files are in: {os.path.abspath(args.output)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
