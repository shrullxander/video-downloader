# video-downloader

Download a video from a URL. One script, no account, no fuss.

Built on [yt-dlp](https://github.com/yt-dlp/yt-dlp) — it supports YouTube and hundreds of other sites. This script is just a friendly wrapper around it: paste a URL, pick a quality, get the file.

## Features

- Download one video by pasting its URL
- Batch mode: download a list of URLs from a text file
- Quality choice: `best`, `1080p`, `720p`, or `audio` (MP3 by default — pick `wav`, `opus` or `m4a` with `--audio-format`)
- Subtitles: `--subtitles` (pick a language with `--subtitle-lang`, default `en`, and a file format with `--subtitle-format srt / vtt / best`), plus `--auto-subtitles` for auto-generated subtitles
- Thumbnails: `--thumbnail` downloads the video's thumbnail image next to the video
- Description: `--description` saves the video's description as a `.txt` file next to the video (videos without a description get no file — never an empty one)
- Metadata JSON: `--info-json` saves the video's full metadata as a `.info.json` file next to the video (raw metadata from the site, format list included)
- Embedded metadata: `--embed-metadata` writes title/uploader/date into the file itself (needs ffmpeg); with `--thumbnail` the thumbnail is embedded as cover art too
- Embedded subtitles: `--embed-subtitles` puts the subtitles inside the video file as a subtitle track (needs ffmpeg; language from `--subtitle-lang`, `--auto-subtitles` also accepts auto-generated ones; add `--subtitles` to keep the separate subtitle file too)
- Playlists: `--playlist` downloads every video in a playlist URL, with `--playlist-items` to pick which entries (e.g. `1-3`)
- Container choice: `--container mp4 / mkv / webm` saves the video in that container (re-muxed with ffmpeg, no re-encoding)
- Custom filename template: `--output-template "%(uploader)s - %(title)s"` names the file your way (extension added automatically)
- Resume: an interrupted download continues where it stopped (`.part` file); `--no-resume` starts from scratch instead
- Skip already-downloaded videos: a history file (`.downloaded`) in the output folder records every download, so re-running a URL or batch file only downloads what's new; `--no-skip` downloads again anyway
- Rate limit: `--limit-rate 500K` / `1M` caps the download speed so one download doesn't eat all the bandwidth
- Max file size: `--max-filesize 100M` skips videos whose selected format is larger than the limit (checked before downloading; in a playlist or batch each video is checked on its own, oversized ones are skipped and the rest still download)
- Retries: `--retries 3` retries a download that fails with a network error up to 3 more times (the same count applies to stream fragments, e.g. HLS/DASH pieces; `--retries 0` turns retrying off)
- Concurrent fragments: `--concurrent-fragments 4` downloads up to 4 HLS/DASH stream fragments at the same time instead of one after another (only helps fragmented streams; a plain MP4 file is unaffected)
- Sleep interval: `--sleep-interval 5` waits 5 seconds before each download, spacing out a playlist or batch so a site is less likely to rate-limit it (decimals allowed, `0` means no wait)
- Video info: `--info` shows title, uploader, duration, upload date and every available format without downloading anything (works with a URL, `--file` batch and `--playlist`)
- Specific format: `--format-id 137+140` downloads exact formats by the IDs `--info` lists (video+audio merged, single ID as-is, `137+140/18` fallback); IDs are checked against the video before downloading
- Clip: `--clip 0:10-0:20` downloads only that part of the video (also `10-20`, `1:02:03-1:02:30`, `-0:20` from the start, `0:10-` to the end; needs ffmpeg)
- SponsorBlock: `--sponsorblock` cuts sponsor/intro/outro/self-promo/interaction segments out of YouTube videos using the community SponsorBlock database (needs ffmpeg); `--sponsorblock-categories` picks other categories
- Update check: `--check-update` compares your yt-dlp version with the latest release on PyPI and tells you how to update (downloads nothing)
- Choose your output folder
- Clean progress bar (percent, speed, ETA)
- Friendly error messages — no scary tracebacks

## Install

You need Python 3.9+.

```bash
# 1. Install yt-dlp
pip install yt-dlp

# 2. (Optional, only for audio downloads, --container, --clip, --embed-metadata, --embed-subtitles and --sponsorblock) Install ffmpeg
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

# Audio only, saved as Opus (small file, good sound) instead of MP3
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --quality audio --audio-format opus

# Audio only, lossless WAV (bigger file, no quality loss)
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --quality audio --audio-format wav

# Audio only, saved as M4A (AAC)
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --quality audio --audio-format m4a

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

# Subtitles as WebVTT instead of the default SRT preference
# (--subtitle-format best takes whatever format the site rates highest;
# if the site does not offer the format asked for, the best available
# format is saved instead and the script says so):
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --subtitles --subtitle-format vtt

# Download the thumbnail image too (saved next to the video)
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --thumbnail

# Save the video's description as a .txt file next to the video
# (in a playlist or batch, each video gets its own .txt file):
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --description
python3 video_downloader.py --file urls.txt --description

# Save the video's full metadata as a .info.json file next to the video
# (raw metadata from the site, format list included; in a playlist or
# batch, each video gets its own .info.json file):
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --info-json
python3 video_downloader.py --file urls.txt --info-json

# Embed title/uploader/date into the file (and the thumbnail as cover art)
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --embed-metadata --thumbnail

# Embed the subtitles into the video file as a subtitle track
# (language follows --subtitle-lang; no separate subtitle file is kept)
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --embed-subtitles
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --embed-subtitles --subtitle-lang id

# Also accept auto-generated subtitles for embedding:
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --embed-subtitles --auto-subtitles

# Embed, and keep the separate subtitle file next to the video too:
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --embed-subtitles --subtitles

# Download a whole playlist (all videos in it)
python3 video_downloader.py "https://www.youtube.com/playlist?list=PL..." --playlist

# Only entries 1 to 3 of a playlist
python3 video_downloader.py "https://www.youtube.com/playlist?list=PL..." --playlist --playlist-items 1-3

# Save the video as MKV instead of the site's default container
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --container mkv

# Save as WebM (only works if the video's codecs fit WebM, see below)
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --container webm

# Resume an interrupted download: just run the same command again —
# it continues where it stopped instead of starting over.
# To throw the partial file away and download from scratch:
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --no-resume

# Cap the download speed (e.g. on a slow or shared connection):
# 500K = 500 kilobytes per second, 1M = 1 megabyte per second
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --limit-rate 500K

# Skip videos larger than 100 MB (the selected format's size is
# checked before downloading; merged video+audio counts together).
# In a playlist or batch, oversized videos are skipped and the
# rest still download:
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --max-filesize 100M
python3 video_downloader.py --file urls.txt --max-filesize 500K

# Retry network failures up to 3 more times (fragments too).
# --retries 0 turns retrying off; without the option, yt-dlp's
# own default retry behaviour applies:
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --retries 3
python3 video_downloader.py --file urls.txt --retries 5

# Download HLS/DASH fragments in parallel (4 at once). Only helps
# fragmented streams; a plain MP4 file is one download either way:
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --concurrent-fragments 4

# Wait 5 seconds before each download, so a playlist or batch is
# spaced out and less likely to be rate-limited (HTTP 429).
# Decimals are allowed; 0 means no wait:
python3 video_downloader.py --file urls.txt --sleep-interval 5
python3 video_downloader.py "https://www.youtube.com/playlist?list=PL..." --playlist --sleep-interval 2.5

# Name the file your way (extension is added automatically):
# "%(uploader)s - %(title)s" saves e.g. "Big Buck Bunny - Big Buck Bunny.mp4"
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --output-template "%(uploader)s - %(title)s"

# Re-running the same URL skips videos that are already downloaded
# (recorded in .downloaded in the output folder). To download one again:
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --no-skip

# Put the upload date in the filename:
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --output-template "%(upload_date)s %(title)s"

# See what a video is before downloading it (downloads nothing):
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --info

# Info for a whole batch file, or for every video in a playlist:
python3 video_downloader.py --file urls.txt --info
python3 video_downloader.py "https://www.youtube.com/playlist?list=PL..." --info --playlist

# Download exact formats by ID (see --info for the IDs a video offers):
# 137 = a video-only format, 140 = an audio-only format, merged into one file
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --format-id 137+140

# A single format as-is, or with a fallback if the first choice is missing:
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --format-id 18
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --format-id 137+140/18

# Download only part of a video (needs ffmpeg). Times can be plain
# seconds, m:ss or h:mm:ss; the file gets a " [clip 10s-20s]" suffix:
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --clip 0:10-0:20
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --clip 1:02:03-1:02:30

# From the start to 0:20, or from 0:10 to the end:
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --clip=-0:20
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --clip 0:10-

# Cut sponsor/intro/outro segments out of a YouTube video (SponsorBlock):
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --sponsorblock

# Pick which SponsorBlock categories to remove (implies --sponsorblock):
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --sponsorblock-categories sponsor,intro,outro,preview,filler
python3 video_downloader.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --sponsorblock-categories all,-preview

# Check whether a newer yt-dlp is available (downloads nothing):
python3 video_downloader.py --check-update

# No arguments? It asks you to paste a URL.
python3 video_downloader.py
```

Filename templates use yt-dlp's `%(field)s` placeholders. Useful fields: `title`, `id`, `uploader`, `channel`, `upload_date`, `release_date`, `duration`, `width`, `height`, `playlist`, `playlist_index`, `format_id`, `ext`. You can also use alternatives (`%(uploader,channel)s`), a date format (`%(upload_date>%Y-%m-%d)s`), or a width (`%(title).50s`). The extension (`.mp4`, `.mp3`, …) is added automatically — include `%(ext)s` yourself only if you want it somewhere specific. The template must stay a filename inside the output folder (no absolute paths, no `..`), and needs at least one `%(field)s` placeholder.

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
| `--audio-format FORMAT` | Audio format for `--quality audio`: `mp3` (default), `wav` (lossless), `opus` or `m4a` (needs ffmpeg; no effect without `--quality audio`) |
| `--output, -o FOLDER` | Output folder (default: `downloads`) |
| `--subtitles` | Also download subtitles (default language: `en`) |
| `--subtitle-lang LANG` | Subtitle language, e.g. `en`, `id`, `es` (default: `en`) |
| `--auto-subtitles` | Also accept auto-generated subtitles |
| `--subtitle-format FORMAT` | Subtitle file format: `srt`, `vtt`, or `best` (whatever format the site rates highest). Without it, `srt` is preferred for a separate file and `vtt` when embedding. If the site does not offer the format asked for, the best available format is used instead and the script says so. Only takes effect with `--subtitles`, `--auto-subtitles` or `--embed-subtitles` |
| `--thumbnail` | Also download the video's thumbnail image |
| `--description` | Also save the video's description as a `.txt` file next to the video (named after the video file; videos without a description get no file, and an already-downloaded video's description is not written again — use `--no-skip` for that) |
| `--info-json` | Also save the video's full metadata as a `.info.json` file next to the video (named after the video file; raw metadata from the site, format list included; an already-downloaded video's metadata is not written again — use `--no-skip` for that) |
| `--embed-metadata` | Embed title/uploader/date into the downloaded file (needs ffmpeg); with `--thumbnail`, embed the thumbnail as cover art too (mp4/mkv, mp3/opus/m4a — not WebM/WAV) |
| `--embed-subtitles` | Embed the subtitles into the video file as a subtitle track (needs ffmpeg; language from `--subtitle-lang`, `--auto-subtitles` also accepts auto-generated ones; add `--subtitles` to keep the separate subtitle file too; only mp4/mov/m4a/webm/mkv/mka can hold a subtitle track, and it cannot be combined with `--clip`) |
| `--playlist` | Download all videos from a playlist URL |
| `--playlist-items ITEMS` | Which playlist entries, e.g. `1-3` or `1,3,5` (needs `--playlist`) |
| `--container FORMAT` | Save the video as `mp4`, `mkv`, or `webm` (re-muxed with ffmpeg; needs ffmpeg; no effect with `--quality audio`) |
| `--no-resume` | Start from scratch: delete any partial (`.part`) file and re-download instead of resuming it |
| `--limit-rate RATE` | Cap the download speed, e.g. `500K`, `1M`, `2.5M` or a plain byte count like `1000000` (K / M / G are 1024-based) |
| `--max-filesize SIZE` | Skip videos larger than this size, e.g. `500K`, `100M`, `2.5M` or a plain byte count like `1000000` (K / M / G are 1024-based). The selected format's size is checked before downloading (merged video+audio counted together); each playlist/batch video is checked on its own, and a skipped video is not a failure |
| `--retries N` | Retry a download that fails with a network error up to `N` more times (the same count applies to stream fragments, e.g. HLS/DASH pieces; `0` turns retrying off). Without it, yt-dlp's own default retry behaviour applies. Private videos, 404s and sign-in walls are not fixed by retrying |
| `--concurrent-fragments N` | Download up to `N` stream fragments (HLS/DASH pieces) at the same time instead of one after another, e.g. `--concurrent-fragments 4`. Only helps fragmented streams; a plain MP4 file is unaffected. Without it, yt-dlp's own default applies |
| `--sleep-interval SECONDS` | Wait `SECONDS` before each download, e.g. `--sleep-interval 5` (decimals allowed, `0` means no wait). Spaces out a playlist or batch so a site is less likely to rate-limit it. The wait is before every download, including the first video and each part of a merged video+audio download, so it slows the total time |
| `--output-template TEMPLATE` | Custom filename template, e.g. `%(uploader)s - %(title)s` or `%(upload_date)s %(title)s` (extension added automatically; default: `%(title)s [%(id)s]`) |
| `--no-skip` | Download again even if the video is already recorded in `.downloaded` (by default such videos are skipped) |
| `--info` | Show video info without downloading: title, uploader, duration, upload date, views/likes when available, and every format the site offers (works with a URL, `--file` and `--playlist`; download options have no effect) |
| `--format-id FORMAT_ID` | Download exact format(s) by ID from `--info`: `137+140` merges video+audio (needs ffmpeg), `18` saves that format as-is, `137+140/18` falls back to `18`. Overrides `--quality`; IDs are checked against the video first |
| `--clip START-END` | Download only part of the video: `0:10-0:20`, `10-20` or `1:02:03-1:02:30` (`-0:20` = from the start, `0:10-` = to the end; needs ffmpeg). The filename gets a ` [clip 10s-20s]` suffix |
| `--sponsorblock` | Remove sponsor/intro/outro/self-promo/interaction segments from a YouTube video using the SponsorBlock database (needs ffmpeg; other sites download as-is) |
| `--sponsorblock-categories CATS` | Which SponsorBlock categories to remove, e.g. `sponsor,intro,outro,preview,filler,hook,music_offtopic`, or `all` / `all,-preview` (implies `--sponsorblock`) |
| `--check-update` | Check whether a newer yt-dlp is available on PyPI, then exit (downloads nothing) |
| `--version` | Show version |
| `--help` | Show all options |

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `yt-dlp is not installed` | Run `pip install yt-dlp` |
| `ffmpeg was not found` (audio mode) | Install ffmpeg, or use `--quality best` / `1080p` |
| `--audio-format: invalid choice` | Pick one of `mp3`, `wav`, `opus` or `m4a` — other formats aren't supported |
| `--container needs ffmpeg` | Install ffmpeg, or download without `--container` |
| `this video's codecs don't fit a WebM container` | WebM only takes VP8/VP9/AV1 video and Opus/Vorbis audio — use `--container mkv` instead, or download without `--container` |
| `no subtitles available in 'en'` | That video has no subtitles in that language — try another language, add `--auto-subtitles`, or download without subtitles |
| `--subtitle-format must be srt, vtt or best` | That format name wasn't understood — pick `srt`, `vtt`, or `best` (whatever format the site rates highest) |
| `the site did not provide vtt subtitles, so the best available format (srt) was used instead` | The site offers subtitles, but not in the format you asked for — the best available format was saved instead, so the download did not fail |
| `no thumbnail available` | That video has no thumbnail (common for direct file links) — the video itself still downloads normally |
| `no description available for this video` | That video has no description (common for direct file links), so no `.txt` file was saved — the video itself still downloads normally |
| `already downloaded, so the description was not written again` | The video is in the download history (`.downloaded`), so it was skipped and its description was not written — use `--no-skip` to download it again with the description |
| `already downloaded, so the metadata was not written again` | The video is in the download history (`.downloaded`), so it was skipped and its `.info.json` was not written — use `--no-skip` to download it again with the metadata |
| `--output is empty` / `--file is empty` | The folder or file name was empty (or only spaces) — give a real name, e.g. `--output downloads` or `--file urls.txt` |
| `no videos were downloaded from this playlist` | The playlist was empty or every video in it failed — check the link and try again |
| `no new video file appeared in the folder` | That video was already downloaded — the file is already in the folder, so nothing was re-downloaded |
| `Skipped: already downloaded (recorded in .downloaded)` | That video is in the download history (`.downloaded` in the output folder) — use `--no-skip` to download it again |
| `--limit-rate must look like 500K, 1M or 1000000` | The rate wasn't understood — use a number with an optional `K`, `M` or `G` suffix, e.g. `500K` or `1.5M` |
| `--max-filesize must look like 500K, 100M or 1000000` | The size wasn't understood — use a number with an optional `K`, `M` or `G` suffix, e.g. `500K` or `100M` |
| `Skipped: "…" is ~… , larger than --max-filesize` | That video's selected format is over your limit, so it was not downloaded (this is a skip, not a failure) — raise `--max-filesize`, pick a lower `--quality`, or download without the limit |
| `the site did not report a size … --max-filesize could not be checked before downloading` | The site gave no size for the chosen format, so the pre-download check could not decide; the download is still stopped if the server itself reports a length over the limit |
| `--output-template unknown field(s)` | The template uses a field yt-dlp doesn't know — the error lists the supported fields, pick one of those |
| `--output-template … needs at least one %(field)s` | The template has no placeholder — add one, e.g. `%(title)s`, otherwise every video would get the same name |
| `--output-template … absolute path / '..'` | The template must be a plain filename inside the output folder — it can't point elsewhere |
| `cannot read …: it is not a UTF-8 text file` | The `--file` list was saved in another encoding — re-save it as UTF-8 (in Notepad: Save As → Encoding: UTF-8) |
| `video is private / unavailable` | The video can't be downloaded without access |
| `sign-in / bot confirmation` | Open the video in your browser first, or try another video |
| `network problem` | Check your internet and try again — or add `--retries 3` so a flaky connection is retried automatically |
| `the site's server answered with an error (HTTP 5xx)` | The server had a temporary hiccup — try again in a little while, or add `--retries 3` |
| `--retries must be a whole number of extra attempts` | The value wasn't a whole number — use e.g. `--retries 3`, or `--retries 0` to turn retrying off |
| `--concurrent-fragments must be a whole number … at least 1` | The value wasn't a whole number of 1 or more — use e.g. `--concurrent-fragments 4` (4–8 is plenty; very large numbers can overload the server or your connection) |
| `--sleep-interval must be a number of seconds … 0 or more` | The value wasn't a number — use e.g. `--sleep-interval 5` or `--sleep-interval 2.5` (`0` means no wait) |
| `the site is rate-limiting downloads (HTTP 429 …)` | The site answered "too many requests" — wait a while and try again; for a playlist or batch, add `--sleep-interval 5` to space the downloads out |
| `--info` shows `unknown` for uploader / duration | The site doesn't provide those fields (common for direct `.mp4` links) — the formats list still shows what can be downloaded |
| `--clip … does not look like a clip range` | The range wasn't understood — use `START-END` with times like `0:10-0:20`, `10-20` or `1:02:03-1:02:30`, with the end after the start |
| `--clip needs ffmpeg` | Install ffmpeg, or download without `--clip` |
| `--embed-metadata needs ffmpeg` | Install ffmpeg, or download without `--embed-metadata` |
| `--embed-subtitles needs ffmpeg` | Install ffmpeg, or download without `--embed-subtitles` |
| `MP3/WAV/OPUS cannot hold an embedded subtitle track` | Those audio formats have no subtitle track — use `--audio-format m4a`, download the video, or use `--subtitles` for a separate subtitle file |
| `--embed-subtitles cannot be combined with --clip` | Subtitle timings belong to the full video and would play at the wrong moments in a clip — download the full video with `--embed-subtitles`, or the clip without it |
| `no subtitles available in 'en' … nothing was embedded` | That video has no subtitles in that language — the video still downloads as-is; try another language or add `--auto-subtitles` |
| `subtitles cannot be embedded in this file type` | Only mp4/mov/m4a/webm/mkv/mka can hold a subtitle track — the subtitle file is kept next to the video instead |
| `--sponsorblock needs ffmpeg` | Install ffmpeg, or download without `--sponsorblock` |
| `--sponsorblock-categories unknown category` | That category doesn't exist — the error lists the available ones; `poi_highlight`/`chapter` are marks, not removable segments |
| `no matching segments in the SponsorBlock database` | Nobody has submitted segments for that video (or not in the chosen categories) — the video downloads as-is |
| `SponsorBlock only covers YouTube` | The database only has YouTube segments — other sites download as-is |
| `WebM/WAV cannot hold embedded cover art` | Cover art doesn't fit that container — use `--container mkv`/`mp4` or `--audio-format mp3`/`opus`/`m4a`, or drop `--thumbnail` to embed metadata only |
| `the clip range … produced an empty file` | The range starts after the video ends — check the duration with `--info` and pick a range inside the video |
| `format ID(s) … are not available for this video` | That ID doesn't exist for this video — the error lists the available IDs; run `--info` to see what each one is and pick from that list (IDs differ per video and per site) |
| `Note: N playlist video(s) failed to download` | Part of the playlist failed (the rest are saved) — the run exits with an error so scripts notice; re-run to retry just the missing ones (already-downloaded videos are skipped) |
| `Could not check for updates` | `--check-update` couldn't reach PyPI — check your internet connection and try again |
| A site that used to work suddenly fails | Run `--check-update` first: sites change often, and updating yt-dlp (`pip install -U yt-dlp`) fixes most of it |

If a download fails in batch mode, the script keeps going with the next URL and lists the failed ones at the end.

## Honest limits

- **YouTube often blocks downloads from servers and datacenters.** YouTube may answer with a sign-in / bot confirmation instead of the video. This script does not bypass that — open the video in your browser first, or try another video.
- **Quality is a cap, not a guarantee.** `--quality 720p` picks the best format up to 720p when the site offers a choice. If a video only has one format (for example a direct mp4 link), that format is downloaded as-is, whatever its resolution.
- **Audio extraction needs an audio track.** A video with no audio track can't be saved as audio; the script will tell you so. `wav` is lossless (bigger file), `opus` is the smallest at good quality, `m4a` (AAC) plays everywhere Apple does.
- **Not every video has subtitles.** Subtitles only exist when the uploader (or the site) provides them. If a video has none in your language, the script downloads the video normally and tells you so. `--subtitle-format srt / vtt / best` picks the subtitle file format (without it, SRT is preferred for a separate file and WebVTT when embedding, since WebVTT embeds into mp4, mkv and webm alike); it is a preference, not a hard requirement — when the site does not offer the format asked for, the best available format is saved instead and the script says so. `best` can be a format many players cannot open (for example YouTube's `json3`), so `srt`/`vtt` are the safer picks for a separate file. With `--embed-subtitles` the container still has the last word: WebM only embeds WebVTT, so `--subtitle-format srt` with a WebM file embeds nothing and keeps the SRT as a separate file instead — the script says so rather than silently dropping it.
- **Not every video has a thumbnail.** Direct file links (for example a plain `.mp4` URL) usually have no thumbnail, so `--thumbnail` saves nothing for them — the video itself still downloads normally. If a download is stopped for exceeding `--max-filesize`, or a `--clip` range turns out empty, the thumbnail and subtitle files created for that video are removed again so no orphan files are left without a video.
- **Not every video has a description.** `--description` saves whatever description text the site provides as a `.txt` file named after the video file (in a playlist or batch, one per video; the playlist's own description is not saved). A video with no description — or an empty one — gets no `.txt` file, never an empty file, and the script says so. A video skipped as already downloaded (`.downloaded`) does not get its description written again; use `--no-skip` to download it again with the description. If a download is stopped for exceeding `--max-filesize`, or a `--clip` range turns out empty, the description file created for that video is removed again so no orphan `.txt` is left without a video.
- **--info-json saves raw metadata.** `--info-json` writes whatever metadata the site provides — title, uploader, description, the full format list and more — as a `.info.json` file named after the video file (in a playlist or batch, one per video; the playlist's own metadata file is not saved). The exact contents depend on the site, and the file can be large for videos with many formats. A video skipped as already downloaded (`.downloaded`) does not get its metadata written again; use `--no-skip` to download it again with the metadata. If a download is stopped for exceeding `--max-filesize`, or a `--clip` range turns out empty, the metadata file created for that video is removed again so no orphan `.info.json` is left without a video.
- **Playlists download one video by default.** A playlist link downloads only its first video unless you add `--playlist`. If one video in a playlist fails, the rest still download.
- **--container re-muxes, it does not re-encode.** The video and audio streams are copied as-is into the new container, so it is fast and lossless — but the codecs must be allowed in that container. A typical h264 video cannot go into WebM (WebM only takes VP8/VP9/AV1 video and Opus/Vorbis audio); use `mkv` for those, it accepts almost everything. `--container` has no effect with `--quality audio` (audio is saved in the format picked with `--audio-format`, MP3 by default).
- **Resume needs a site that supports it.** Resuming works when the site accepts range requests (most video hosts do). If a site doesn't, the download restarts from the beginning instead — the video still downloads, just not faster. A `.part` file left by an interrupted download is picked up automatically the next time you run the same command; `--no-resume` deletes it and starts over.
- **--limit-rate is a cap, not a guarantee.** It limits how fast the download runs, but a slow server or connection can still be slower than the cap. The limit applies per download — in batch mode each video is capped separately.
- **The download history (`.downloaded`) lives in the output folder.** A video is skipped only when that folder's history knows it — the same video in a different output folder downloads again. If you delete `.downloaded`, the next run re-records every video whose file is already in the folder (yt-dlp writes the entry when it sees the existing file), so the history rebuilds itself. Use `--no-skip` to download a video again without touching the history.
- **--max-filesize checks the download size, as the site reports it.** The size checked is the selected format's reported size (`filesize`, or the site's estimate when that is all it gives — marked `~` in the skip message), with merged video+audio counted together. It is checked before downloading, so a skipped video costs no bandwidth, and skipping is not a failure: the run still exits successfully, with the video counted as skipped. The limit applies before clipping, SponsorBlock cutting, container re-muxing and audio conversion, so the file you end up with can be smaller (a clip, an MP3) or slightly different in size. When a site reports no size at all (common for direct file links), the script says the size could not be checked before downloading; the download is still stopped if the server itself reports a length over the limit, but a stream with no reported length at all (some HLS/live streams) can still come through larger than the limit. The same goes for `--clip` with an unknown size: ffmpeg fetches only the clip range, so no length check applies there (a known full-video size is still checked before clipping).
- **--retries only helps with network and fragment failures.** `--retries N` retries the download (and each HLS/DASH fragment) up to `N` extra times when the network or the server hiccups — a dropped connection, a timeout, an HTTP 5xx. It does not fix a private video, a 404 or a sign-in wall: those fail the same way every time. `--retries 0` turns retrying off so a network failure fails at once; without the option, yt-dlp's own default retry behaviour applies. If a download still fails after the retries, the script says so (including that the retries already happened) instead of claiming success. Each retry can take a while on a dead connection, so a large `N` on a broken network means a long wait before the failure is reported.
- **--sleep-interval waits before every download, including the first.** `--sleep-interval 5` waits 5 seconds before each download in a playlist or batch — also before the first (or only) video, and before each part of a merged video+audio download — so it slows the total time down. It only spaces downloads out (which makes a site's rate limit, HTTP 429, less likely); it does not pause in the middle of a download or between stream fragments, and a video that is skipped (already downloaded, or larger than `--max-filesize`) is not waited for. `--sleep-interval 0` means no wait, the same as leaving it out.
- **--concurrent-fragments only helps fragmented streams.** `--concurrent-fragments N` downloads up to `N` HLS/DASH fragments at once instead of one after another, which helps when a single connection is slow. A plain file (a direct `.mp4` link, most simple downloads) has no fragments, so nothing changes there. Without the option, yt-dlp's own default applies. A very large `N` can overload the server or your connection and end up slower, or refused — 4–8 is plenty.
- **--info only reads metadata.** It asks the site what the video is and which formats exist, and downloads nothing — no output folder is created and no `.downloaded` history is touched. Fields the site doesn't provide (a direct file link has no uploader or duration, for example) are shown as `unknown`, and format sizes marked `~` are the site's estimate. Download options (`--quality`, `--output`, `--thumbnail`, …) have no effect with `--info`; the script says so when you pass them.
- **--format-id IDs are per video.** Format IDs come from the site, so `137+140` on one video is not the same quality (or even present) on another — check with `--info` first. `--format-id` overrides `--quality`, including `--quality audio` (no MP3 extraction; the chosen format is saved as provided, so an audio-only ID stays e.g. `.m4a`). Merging with `+` needs ffmpeg. In a playlist the IDs must exist in each entry; entries without them fail while the rest download.
- **--clip re-encodes for an exact cut.** The clip is re-encoded so it starts and ends exactly at the times you gave; a stream copy could only cut at keyframes and would keep the video before the start hidden inside the file. Re-encoding takes a little longer than a plain download and can change the file size and quality slightly. Clips are not recorded in the `.downloaded` history (so downloading the full video later still works, and a clip still downloads after the full video); an existing clip file with the same range is kept as-is unless you add `--no-skip`. In a playlist or batch file the same range is cut from every video — entries shorter than the range start fail with an "empty clip" note while the rest still download. The site's stream must support seeking; if ffmpeg cannot seek in it, the clip fails and the script says so.
- **--embed-subtitles needs a container that can hold a subtitle track.** Only mp4/mov/m4a/webm/mkv/mka qualify, so `--quality audio` needs `--audio-format m4a` for it (mp3/wav/opus are refused up front), and a format picked with `--format-id` in another container keeps its subtitles as a separate file instead — the script says so. WebM only takes WebVTT subtitles, so when embedding, WebVTT is preferred over SRT; if the site only offers another subtitle format for a WebM file, nothing is embedded and the subtitle file is kept. On its own `--embed-subtitles` keeps no separate subtitle file; add `--subtitles` to keep it (`--auto-subtitles` there only means auto-generated subtitles are accepted for embedding). It cannot be combined with `--clip`, because the subtitle timings belong to the full video. A video that is already downloaded (skipped via `.downloaded`) does not get subtitles embedded into the existing file — use `--no-skip` to download it again with them.
- **--sponsorblock only covers YouTube, and only videos in the database.** Segments come from the community SponsorBlock database (sponsor.ajay.app), so a video nobody submitted segments for downloads as-is — the script says so instead of silently keeping the sponsor. Plain `--sponsorblock` removes sponsor, intro, outro, self-promo and interaction reminders; `preview`, `filler`, `hook` and `music_offtopic` are only removed when you name them with `--sponsorblock-categories` (or use `all`). Cutting is done by ffmpeg at keyframes, so a cut can be a second or so off the exact segment times. It cannot be combined with `--clip`, because both cut the video and the segment times would no longer line up.
- **--check-update only reports, it does not update.** It compares your installed yt-dlp with the latest PyPI release and prints the update command (`pip install -U yt-dlp`); running it is up to you, especially if you installed yt-dlp with apt, brew or pipx instead of pip.
- **--output-template names the file, not the folder.** The template is a filename inside the output folder (subfolders with `/` are allowed, but no absolute paths and no `..`). Some fields are empty for some videos — a direct file link has no uploader, for example, so `%(uploader)s` becomes `NA` there. The extension is added automatically unless the template already contains `%(ext)s`. The template must end with a filename (not a folder — `%(title)s/` is refused) and must contain a field that names the video (`%(ext)s` alone is refused, since every video would get the same name).

## Please use it responsibly

Only download videos you have the right to download — your own videos, public-domain videos, Creative Commons videos, or videos where the creator allows downloading. Respect the terms of the site you're downloading from and the rights of creators.

## License

MIT — see `LICENSE`.
