#!/usr/bin/env python3
"""
video-downloader — download a video from a URL with yt-dlp.

Simple, dependency-light: Python 3.9+ standard library + yt-dlp.
No account, no credentials, nothing personal is stored.

Usage:
    python3 video_downloader.py "https://www.youtube.com/watch?v=..."
    python3 video_downloader.py "https://..." --quality 1080p
    python3 video_downloader.py "https://..." --quality audio
    python3 video_downloader.py "https://..." --quality audio --audio-format opus
    python3 video_downloader.py "https://..." --quality audio --audio-format wav
    python3 video_downloader.py --file urls.txt
    python3 video_downloader.py --file urls.txt --quality 1080p --output ./my-videos
    python3 video_downloader.py "https://..." --subtitles
    python3 video_downloader.py "https://..." --subtitles --subtitle-lang id
    python3 video_downloader.py "https://..." --subtitles --auto-subtitles
    python3 video_downloader.py "https://..." --subtitles --subtitle-format vtt
    python3 video_downloader.py "https://..." --thumbnail
    python3 video_downloader.py "https://..." --description
    python3 video_downloader.py "https://..." --info-json
    python3 video_downloader.py "https://..." --embed-metadata
    python3 video_downloader.py "https://..." --embed-metadata --thumbnail
    python3 video_downloader.py "https://..." --embed-subtitles
    python3 video_downloader.py "https://..." --embed-subtitles --subtitle-lang id
    python3 video_downloader.py "https://..." --embed-subtitles --auto-subtitles
    python3 video_downloader.py "https://.../playlist?list=..." --playlist
    python3 video_downloader.py "https://.../playlist?list=..." --playlist --playlist-items 1-3
    python3 video_downloader.py "https://..." --container mkv
    python3 video_downloader.py "https://..." --quality 720p --container webm
    python3 video_downloader.py "https://..." --no-resume
    python3 video_downloader.py "https://..." --limit-rate 1M
    python3 video_downloader.py "https://..." --max-filesize 100M
    python3 video_downloader.py "https://..." --retries 3
    python3 video_downloader.py "https://..." --concurrent-fragments 4
    python3 video_downloader.py --file urls.txt --sleep-interval 5
    python3 video_downloader.py "https://..." --output-template "%(uploader)s - %(title)s"
    python3 video_downloader.py "https://..." --output-template "%(upload_date)s %(title)s"
    python3 video_downloader.py "https://..." --no-skip
    python3 video_downloader.py "https://..." --info
    python3 video_downloader.py --file urls.txt --info
    python3 video_downloader.py "https://..." --format-id 137+140
    python3 video_downloader.py "https://..." --format-id 18
    python3 video_downloader.py "https://..." --clip 0:10-0:20
    python3 video_downloader.py "https://..." --clip 1:02:03-1:02:30
    python3 video_downloader.py "https://www.youtube.com/watch?v=..." --sponsorblock
    python3 video_downloader.py "https://www.youtube.com/watch?v=..." --sponsorblock-categories sponsor,intro,outro
    python3 video_downloader.py --check-update

    # No arguments? It will ask you to paste a URL.
    python3 video_downloader.py

Filename template:
    --output-template names the downloaded file, e.g.
    "%(uploader)s - %(title)s" or "%(upload_date)s %(title)s".
    Useful fields: title, id, uploader, channel, upload_date,
    duration, width, height, playlist, playlist_index. The file
    extension (.mp4, .mp3, ...) is added automatically, so leave
    %(ext)s out unless you want it somewhere specific. The template
    must stay a filename inside the output folder — no absolute
    paths, no "..". Without it, files are named
    "%(title)s [%(id)s].%(ext)s" as before.

Rate limit:
    --limit-rate caps the download speed, e.g. 500K (500 kilobytes per
    second), 1M, 2.5M or a plain byte count like 1000000. Useful on a
    slow or shared connection so one download doesn't eat all the
    bandwidth. K / M / G are 1024-based, the same as yt-dlp's own
    --limit-rate. Without it, downloads run at full speed.

Max file size:
    --max-filesize 100M skips any video whose selected format is
    larger than the limit (500K, 100M, 2.5M or a plain byte count;
    K / M / G are 1024-based, the same as --limit-rate). The size
    the site reports for the chosen format(s) — video plus audio
    when they are merged — is checked before downloading, so an
    oversized video costs no bandwidth. In a playlist or batch each
    video is checked on its own: oversized ones are skipped and
    the rest still download. When a site does not report a size,
    the script says so and the download is still stopped if the
    server itself reports a length over the limit (except --clip,
    where ffmpeg fetches only the range and no length check
    applies — a known full size is still checked before
    clipping). The limit is on the download size, before clipping,
    SponsorBlock cutting, container re-muxing or audio conversion.

Concurrent fragments:
    --concurrent-fragments 4 downloads up to 4 stream fragments
    (HLS/DASH pieces) at the same time instead of one after
    another, which can speed up fragmented streams a lot when a
    single connection is slow. It only helps fragmented streams:
    a plain MP4 file is one download either way, so nothing
    changes there. Without the option, yt-dlp's own default
    applies. A very large number can overload the server or your
    connection and end up slower (or refused), so 4-8 is plenty.

Sleep interval:
    --sleep-interval 5 waits 5 seconds before each download, which
    spaces out a playlist or batch so a site is less likely to
    rate-limit (HTTP 429) a long run of downloads. Decimals are
    allowed (--sleep-interval 2.5), and 0 means no wait, the same
    as leaving the option out. The wait happens before every
    download — including the first (and only) video, and each
    part of a merged video+audio download — so it slows the
    total time down; it does not pause in the middle of a
    download or between stream fragments. A video that is
    skipped (already downloaded, or larger than --max-filesize)
    is not waited for.

Retries:
    --retries 3 retries a download that fails with a network error
    up to 3 more times (the same count applies to stream fragments,
    e.g. HLS/DASH pieces). --retries 0 turns retrying off, so a
    network failure fails at once. Without the option, yt-dlp's own
    default retry behaviour applies. Retries only help with network
    and fragment failures — a private video, a 404 or a sign-in wall
    fails the same way every time and is not retried into working.
    If the download still fails after the retries, the script says
    so plainly instead of claiming success.

Playlists:
    --playlist downloads every video in a playlist URL instead of just
    the first one. Without it, a playlist link downloads only the first
    video (the script will say so). --playlist-items picks which entries
    to download, e.g. 1-3 or 1,3,5. If one video in a playlist fails,
    the rest still download.

Thumbnails:
    --thumbnail downloads the video's thumbnail image (usually a .jpg)
    next to the video file. Not every video has a thumbnail — the
    script will say so instead of failing.

Description:
    --description saves the video's description (whatever text the
    site provides) as a .txt file next to the video, named after
    the video file. Not every video has a description — then no
    .txt file is saved (never an empty one) and the script says
    so. In a playlist or batch each video gets its own .txt file.
    A video that is already downloaded (skipped via .downloaded)
    does not get its description written again; use --no-skip to
    download it again with the description.

Metadata JSON:
    --info-json saves the video's full metadata as a .info.json
    file next to the video, named after the video file. In a
    playlist or batch each video gets its own .info.json file
    (the playlist's own metadata file is not saved). The file
    holds the raw metadata the site provides — title, uploader,
    description, the full format list and more — so it can be
    large and its exact contents depend on the site. A video
    that is already downloaded (skipped via .downloaded) does
    not get its metadata written again; use --no-skip to
    download it again with the metadata.

Embedded metadata:
    --embed-metadata writes the title, uploader, upload date and
    description (whatever the site provides) into the downloaded
    file itself, so players show them without the website. Needs
    ffmpeg. Combined with --thumbnail, the thumbnail is also
    embedded as cover art (and still saved next to the file).
    Cover art fits mp4/mkv video and mp3/opus/m4a audio; WebM and
    WAV cannot hold it, so those combinations are refused up front
    instead of failing after the download.

Container:
    --container mp4 / mkv / webm saves the video in that container
    (re-muxed with ffmpeg, no re-encoding, so it is fast and lossless).
    Without it, the video keeps the container the site gave it.
    WebM only accepts VP8/VP9/AV1 video and Opus/Vorbis audio — a
    typical h264 video cannot be re-muxed into WebM, use mkv instead.
    --container has no effect with --quality audio (audio is saved in
    the format picked with --audio-format, MP3 by default).

Resume:
    If a download is interrupted (Ctrl+C, network drop, closed
    terminal), a partial .part file is left in the output folder.
    Run the same command again and the download continues where it
    stopped instead of starting over — as long as the site supports
    it (most do). Use --no-resume to throw the partial file away
    and download from scratch.

Video info:
    --info shows what a URL contains without downloading anything:
    title, uploader, duration, upload date, view/like counts when
    the site provides them, and every format the site offers
    (resolution, container, video/audio, approximate size). Works
    with a single URL, a --file batch, and playlists (--playlist
    shows every entry, --playlist-items picks entries; without
    --playlist a playlist link shows only its first video).
    Download options (--quality, --output, ...) have no effect
    with --info. Fields a site does not provide (a direct .mp4
    link has no uploader, for example) are shown as "unknown".

Specific format:
    --format-id picks exact formats by the IDs --info lists, e.g.
    --format-id 137+140 downloads video format 137 and audio format
    140 and merges them (needs ffmpeg), --format-id 18 downloads
    that single format as-is, and --format-id 137+140/18 falls back
    to format 18 when 137 or 140 is not offered. It overrides
    --quality (including --quality audio: no MP3 extraction, the
    chosen format is saved as the site provides it). Before
    downloading, the script checks the IDs exist for that video and
    lists the available IDs when they do not. In a playlist the IDs
    must exist in each video; entries without them fail while the
    rest still download.

Clip:
    --clip 0:10-0:20 downloads only that part of the video
    (needs ffmpeg). Times can be plain seconds (10-20), m:ss
    (0:10-0:20) or h:mm:ss (1:02:03-1:02:30); leave one side
    empty for "from the start" (-0:20) or "to the end" (0:10-).
    The file name gets a " [clip 10s-20s]" suffix, and clips are
    not recorded in the .downloaded history, so downloading the
    full video later still works. The clip is re-encoded so the
    cut lands exactly on the times given (a stream copy could
    only cut at keyframes and would keep the video before the
    start hidden inside the file), which takes a little longer
    than a plain download. In a playlist or batch the same range
    is cut from every video.

SponsorBlock:
    --sponsorblock removes sponsor / intro / outro / self-promo /
    interaction-reminder segments from YouTube videos, using the
    community SponsorBlock database (sponsor.ajay.app) — the same
    segments the SponsorBlock browser extension would skip. Needs
    ffmpeg. Pick other categories with --sponsorblock-categories,
    e.g. sponsor,intro,outro,preview,filler,hook,music_offtopic,
    or "all" for every removable category ("all,-preview" leaves
    one out). SponsorBlock only covers YouTube: for other sites,
    and for YouTube videos with no segments in the database, the
    video downloads as-is and the script says so. It cannot be
    combined with --clip (both cut the video, and the segment
    times would no longer line up).

Update check:
    --check-update compares the installed yt-dlp version with the
    latest release on PyPI and tells you whether an update is
    available (and the pip command to get it). It downloads nothing.
    yt-dlp updates often — keeping it current is the first fix when
    a site suddenly stops working.

Already downloaded:
    The script keeps a history file named .downloaded in the output
    folder. A video that is already in that history is skipped
    instead of downloaded again — run the same URL or batch file as
    often as you like, only new videos are downloaded. Use --no-skip
    to download a video again anyway. Deleting .downloaded forgets
    the history (videos already in the folder are still skipped,
    because the file itself is already there).

Subtitles:
    --subtitles downloads the video's subtitles (default language: en).
    Use --subtitle-lang to pick another language, e.g. id, es, fr.
    --auto-subtitles also accepts auto-generated subtitles when the video
    has no manually uploaded ones. Not every video has subtitles — the
    script will say so instead of failing.
    --subtitle-format srt / vtt / best picks the subtitle file format:
    srt or vtt asks for that format, best takes whatever format the
    site rates highest. Without it, SRT is preferred for a separate
    subtitle file and WebVTT when embedding (WebVTT embeds into
    mp4, mkv and webm alike). If the site does not offer the format
    you asked for, the best available format is saved instead and
    the script says so — it does not fail the download. The option
    only takes effect with --subtitles, --auto-subtitles or
    --embed-subtitles.

Embedded subtitles:
    --embed-subtitles puts the subtitles inside the video file as a
    subtitle track (needs ffmpeg), so players can show them without a
    separate file. The language follows --subtitle-lang, and
    --auto-subtitles also accepts auto-generated subtitles. On its own
    no separate subtitle file is kept; add --subtitles to keep the
    subtitle file next to the video too.
    Subtitles can only be embedded in mp4/mov/m4a/webm/mkv/mka files,
    so --quality audio needs --audio-format m4a for this (mp3/wav/opus
    cannot hold a subtitle track) and is refused up front otherwise.
    It cannot be combined with --clip: the subtitle timings belong to
    the full video, so they would play at the wrong moments in a clip.
    When a video has no subtitles in the chosen language, the video
    still downloads and the script says nothing was embedded.
    --subtitle-format also applies here, but the container still has
    the last word: WebM only embeds WebVTT subtitles, so asking for
    --subtitle-format srt with a WebM file embeds nothing — the
    script says so and keeps the subtitle as a separate file
    instead of silently dropping it.

Quality:
    best    best video + best audio available (default)
    1080p   best video up to 1080p + best audio
    720p    best video up to 720p + best audio
    audio   audio only, saved as MP3 by default — pick another format
            with --audio-format wav / opus / m4a (needs ffmpeg)

Audio format:
    --audio-format mp3 (default), wav, opus or m4a — only with
    --quality audio. wav is lossless (bigger file), opus is small
    and sounds good, m4a (AAC) plays everywhere Apple does.

Only download videos you have the right to download.
See README.md for details.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

try:
    import yt_dlp
    from yt_dlp.utils import DownloadError, download_range_func, parse_bytes
except ImportError:
    # Don't exit here: --help, --version and --check-update must still
    # work without yt-dlp (they used to die with the install message
    # before argparse ever ran). main() prints the friendly install
    # error when a download is actually requested.
    yt_dlp = None
    parse_bytes = None
    download_range_func = None

    class DownloadError(Exception):
        """Placeholder so except-clauses stay valid without yt-dlp."""

VERSION = "1.23.0"

PYPI_YT_DLP_URL = "https://pypi.org/pypi/yt-dlp/json"

# Fields yt-dlp knows for a video, usable in --output-template.
# Scalar fields only: list fields (tags, categories) and long free text
# (description) are left out on purpose — they make messy filenames.
TEMPLATE_FIELDS = {
    "title", "fulltitle", "id", "display_id", "uploader", "uploader_id",
    "uploader_url", "channel", "channel_id", "channel_url", "upload_date",
    "release_date", "duration", "duration_string", "view_count",
    "like_count", "dislike_count", "comment_count", "width", "height",
    "fps", "vcodec", "acodec", "ext", "format", "format_id", "resolution",
    "filesize", "filesize_approx", "playlist", "playlist_id",
    "playlist_title", "playlist_index", "playlist_uploader", "episode",
    "episode_number", "season", "season_number", "series", "chapter",
    "chapter_number", "chapter_id", "autonumber", "epoch", "age_limit",
    "language", "webpage_url", "original_url", "extractor", "extractor_key",
}

# A yt-dlp template placeholder: %(name)s, %(name)05d, %(title).50s,
# %(upload_date>%Y-%m-%d)s, %(uploader,channel)s, ...
PLACEHOLDER_RE = re.compile(
    r"%\(([^)]+)\)([#0\- +]*\d*(?:\.\d+)?[diouxXeEfFgGcrsa])")

DEFAULT_TEMPLATE = "%(title)s [%(id)s]"


def validate_output_template(value):
    """Check a --output-template value. Returns an error message, or
    None if the template looks usable. yt-dlp would fail on a bad
    template mid-download with a raw error, so catch problems here."""
    if not value or not value.strip():
        return "the template is empty."
    template = value.strip()
    if os.path.isabs(template):
        return ("the template must be a filename, not an absolute path — "
                "files always go into the output folder.")
    if ".." in template.replace("\\", "/").split("/"):
        return ("the template must not contain '..' — files must stay "
                "inside the output folder.")
    # A template ending in a slash has an empty filename part:
    # "%(title)s/" used to pass validation and then save the video
    # as a hidden file literally named ".mp4" inside a folder named
    # after the title. A trailing "/." is the same trap.
    last_part = template.replace("\\", "/").rstrip("/").split("/")[-1]
    if template.replace("\\", "/").endswith("/") or last_part == ".":
        return ("the template must end with a filename, not a folder "
                "— e.g. %(title)s, or %(id)s/%(title)s for a subfolder "
                "per video.")
    placeholders = PLACEHOLDER_RE.findall(template)
    if "%(" in template and not placeholders:
        return ("a %(field)s placeholder looks malformed — check the "
                "spelling, e.g. %(title)s or %(upload_date)s.")
    if not placeholders:
        return ("the template needs at least one %(field)s placeholder, "
                "e.g. %(title)s — otherwise every video would get the "
                "same filename.")
    if template.count("%(") != len(placeholders):
        return ("a %(field)s placeholder looks malformed — check the "
                "spelling, e.g. %(title)s or %(upload_date)s.")
    # Any "%" left after removing "%%" and the valid placeholders is a
    # stray percent sign, which yt-dlp would choke on.
    rest = PLACEHOLDER_RE.sub("", template.replace("%%", ""))
    if "%" in rest:
        return ("the template has a stray '%' — use %% for a literal "
                "percent sign.")
    # "%(ext)s" alone is a placeholder, but it names no video:
    # every download would land on the same extension-only file
    # ("mp4", no dot), which the script then could not even
    # recognise as a video file. The template needs at least one
    # field that tells videos apart.
    fields = [alt.split(">", 1)[0].strip()
              for name, _conv in placeholders
              for alt in name.split(",")]
    if not [field for field in fields if field and field != "ext"]:
        return ("the template needs a field that names the video, "
                "e.g. %(title)s — %(ext)s alone would give every "
                "video the same filename.")
    unknown = []
    for name, _conv in placeholders:
        # Alternatives ("uploader,channel") and strftime
        # ("upload_date>%Y-%m-%d") are allowed; check each field name.
        for alt in name.split(","):
            field = alt.split(">", 1)[0].strip()
            if field and field not in TEMPLATE_FIELDS:
                unknown.append(field)
    if unknown:
        fields = ", ".join(sorted(TEMPLATE_FIELDS))
        return (f"unknown field(s): {', '.join(sorted(set(unknown)))}.\n"
                f"  Supported fields: {fields}")
    return None


def build_template(template):
    """Turn a --output-template value into a full yt-dlp outtmpl:
    append .%(ext)s when the template doesn't name the extension
    itself, so the file always gets the right extension."""
    template = template.strip()
    if "%(ext)s" not in template:
        template += ".%(ext)s"
    return template

QUALITY_FORMATS = {
    "best": "bestvideo+bestaudio/best",
    # Trailing "/best": if no format matches the height cap (e.g. a direct
    # mp4 whose height yt-dlp doesn't know), fall back to the best format
    # available instead of failing with "Requested format is not available".
    "1080p": "bestvideo[height<=1080]+bestaudio/best[height<=1080]/best",
    "720p": "bestvideo[height<=720]+bestaudio/best[height<=720]/best",
    "audio": "bestaudio/best",
}


def parse_byte_size(value):
    """Parse a byte-size value like 500K, 1.5M, 2G or 1000000 into a
    byte count. Returns the number, or None if it is not valid.
    Uses yt-dlp's own parser, so the units match yt-dlp's own
    --limit-rate / --max-filesize (K / M / G are 1024-based); a
    trailing "B" ("500KB") is tolerated."""
    if not value:
        return None
    text = value.strip().upper()
    # "500KB" means the same as "500K"; a bare "100B" is just 100 bytes.
    text = re.sub(r"([KMGTPEZY])B$", r"\1", text)
    if text.endswith("B") and len(text) > 1 \
            and text[:-1].replace(".", "", 1).isdigit():
        text = text[:-1]
    try:
        size = parse_bytes(text)
    except Exception:
        return None
    if not size or size <= 0:
        return None
    return size


def parse_rate_limit(value):
    """Parse a --limit-rate value into bytes per second (see
    parse_byte_size for the accepted forms)."""
    return parse_byte_size(value)


def parse_max_filesize(value):
    """Parse a --max-filesize value into a byte count (see
    parse_byte_size for the accepted forms)."""
    return parse_byte_size(value)


def parse_retries(value):
    """Parse a --retries value: a whole number of extra attempts,
    0 or more. Returns the number, or None if it is not valid.
    Surrounding spaces (copy-paste accidents, like in a pasted URL)
    are tolerated; decimals, signs and words are not — yt-dlp would
    otherwise fail on them mid-download with a raw error, or worse,
    a negative count would silently mean something else."""
    if value is None:
        return None
    text = value.strip()
    if not re.fullmatch(r"\d+", text):
        return None
    return int(text)


def parse_concurrent_fragments(value):
    """Parse a --concurrent-fragments value: a whole number of
    fragments to download at once, 1 or more. Returns the number,
    or None if it is not valid. Surrounding spaces (copy-paste
    accidents, like in a pasted URL) are tolerated; 0, negatives,
    decimals and words are not — 0 fragments at once would mean
    downloading nothing, and yt-dlp would fail on the rest
    mid-download with a raw error."""
    if value is None:
        return None
    text = value.strip()
    if not re.fullmatch(r"\d+", text):
        return None
    number = int(text)
    return number if number >= 1 else None


def parse_sleep_interval(value):
    """Parse a --sleep-interval value: seconds to wait before each
    download, 0 or more. Decimals are allowed ("2.5", ".5"), the
    same as yt-dlp's own --sleep-interval. Returns the number, or
    None if it is not valid. Surrounding spaces (copy-paste
    accidents, like in a pasted URL) are tolerated; negatives,
    signs, words and scientific notation are not — yt-dlp would
    otherwise fail on them mid-download with a raw error, or a
    negative wait would silently mean no wait at all."""
    if value is None:
        return None
    text = value.strip()
    if not re.fullmatch(r"\d+(?:\.\d*)?|\.\d+", text):
        return None
    number = float(text)
    # A several-hundred-digit number parses to infinity, which
    # would crash the sleep instead of waiting.
    return number if number == number and number != float("inf") \
        else None


SUBTITLE_FORMATS = ("srt", "vtt", "best")


def parse_subtitle_format(value):
    """Parse a --subtitle-format value: "srt", "vtt" or "best".
    Returns the normalised (lowercase) format, or None if it is
    not valid. Surrounding spaces and capitals (copy-paste
    accidents, like in a pasted URL) are tolerated; anything else
    is rejected up front instead of being handed to yt-dlp as a
    subtitle-format selector that matches nothing, which would
    silently save some other format (or none)."""
    if value is None:
        return None
    text = value.strip().lower()
    return text if text in SUBTITLE_FORMATS else None


def format_sleep_interval(seconds):
    """2.0 -> '2', 2.5 -> '2.5', 0.0 -> '0'."""
    return f"{seconds:g}"


def format_rate(bytes_per_sec):
    """Human-readable rate, e.g. 512000 -> '500.0 KB/s'."""
    rate = float(bytes_per_sec)
    for unit in ("B/s", "KB/s", "MB/s", "GB/s"):
        if rate < 1024 or unit == "GB/s":
            if unit == "B/s":
                return f"{rate:.0f} {unit}"
            return f"{rate:.1f} {unit}"
        rate /= 1024
    return f"{rate:.1f} GB/s"  # Unreachable; keeps linters quiet.


def version_key(version):
    """'2026.12.06' -> (2026, 12, 6), for comparing yt-dlp versions.
    Non-numeric parts (dev builds like '2026.12.06.123456' still parse;
    suffixes like 'rc1' count as 0) never crash the comparison."""
    parts = []
    for piece in str(version).split("."):
        digits = re.match(r"\d+", piece)
        parts.append(int(digits.group()) if digits else 0)
    return tuple(parts)


def check_update():
    """--check-update: compare the installed yt-dlp with the latest
    release on PyPI. Downloads nothing. Returns 0 when the check ran
    (update available or not), 1 when PyPI could not be reached."""
    print(f"video-downloader {VERSION}")
    installed = yt_dlp.version.__version__ if yt_dlp is not None else None
    if installed:
        print(f"yt-dlp installed: {installed}")
    else:
        print("yt-dlp installed: no — it is not installed yet.")
    request = urllib.request.Request(
        PYPI_YT_DLP_URL,
        headers={"User-Agent": f"video-downloader/{VERSION}"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            latest = json.load(response)["info"]["version"]
    except (urllib.error.URLError, OSError, ValueError, KeyError) as e:
        print("Could not check for updates: PyPI could not be reached "
              f"({e}).")
        print("Check your internet connection and try again.")
        return 1
    print(f"yt-dlp latest:    {latest}  (PyPI)")
    if not installed:
        print("\nInstall it with:")
        print("    pip install yt-dlp")
    elif version_key(installed) < version_key(latest):
        print(f"\nAn update is available: {installed} -> {latest}")
        print("Update with:")
        print("    pip install -U yt-dlp")
        print("(If you installed yt-dlp another way — apt, brew, pipx —")
        print(" use that tool's update command instead.)")
    elif version_key(installed) > version_key(latest):
        print("\nYour yt-dlp is newer than the latest PyPI release "
              "(a dev/nightly build). Nothing to do.")
    else:
        print("\nyt-dlp is up to date.")
    return 0


def format_duration(seconds):
    """19 -> '0:19', 3725 -> '1:02:05', None -> 'unknown'."""
    if seconds is None:
        return "unknown"
    try:
        total = int(round(float(seconds)))
    except (TypeError, ValueError):
        return "unknown"
    hours, rest = divmod(total, 3600)
    minutes, secs = divmod(rest, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def format_size(num_bytes):
    """1978137 -> '1.9 MB', None -> None (caller omits it)."""
    if not num_bytes:
        return None
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024 or unit == "GB":
            if unit == "B":
                return f"{size:.0f} {unit}"
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} GB"  # Unreachable; keeps linters quiet.


def format_upload_date(info):
    """yt-dlp's upload_date '20050424' -> '2005-04-24'."""
    raw = str(info.get("upload_date") or "")
    if re.fullmatch(r"\d{8}", raw):
        return f"{raw[:4]}-{raw[4:6]}-{raw[6:]}"
    return raw or "unknown"


def describe_format(fmt):
    """One --info format line, e.g.
    '137  mp4   1920x1080  video only (avc1)  ~25.3 MB  2500 kbps'."""
    vcodec = fmt.get("vcodec")
    acodec = fmt.get("acodec")
    if vcodec == "none":
        kind = "audio only"
        size_text = "audio only"
    elif acodec == "none":
        kind = "video only"
        size_text = None
    elif vcodec or acodec:
        kind = "video+audio"
        size_text = None
    else:
        # A direct file link: yt-dlp knows nothing about the streams.
        kind = "streams unknown"
        size_text = None
    if fmt.get("width") and fmt.get("height"):
        size_text = f"{fmt['width']}x{fmt['height']}"
    elif not size_text:
        size_text = fmt.get("resolution") or "unknown size"
    codecs = []
    for codec in (vcodec, acodec):
        if codec and codec != "none":
            codecs.append(str(codec).split(".")[0])
    parts = [f"{fmt.get('format_id') or '?':>6}",
             f"{fmt.get('ext') or '?':<5}",
             f"{size_text:<12}",
             kind + (f" ({'+'.join(codecs)})" if codecs else "")]
    if fmt.get("fps"):
        parts.append(f"{fmt['fps']:g} fps")
    size = format_size(fmt.get("filesize") or fmt.get("filesize_approx"))
    if size:
        approx = "" if fmt.get("filesize") else "~"
        parts.append(f"{approx}{size}")
    if fmt.get("tbr"):
        parts.append(f"{fmt['tbr']:.0f} kbps")
    note = fmt.get("format_note")
    if note and note not in size_text:
        parts.append(f"({note})")
    return "  ".join(parts)


def print_video_info(info):
    """Print one video's --info block."""
    print(f"Title:       {info.get('title') or 'unknown'}")
    uploader = info.get("uploader") or info.get("channel")
    print(f"Uploader:    {uploader or 'unknown'}")
    duration = format_duration(info.get("duration"))
    if info.get("duration") is not None:
        duration += f"  ({int(round(float(info['duration'])))} seconds)"
    print(f"Duration:    {duration}")
    print(f"Uploaded:    {format_upload_date(info)}")
    if info.get("view_count") is not None:
        print(f"Views:       {info['view_count']:,}")
    if info.get("like_count") is not None:
        print(f"Likes:       {info['like_count']:,}")
    if info.get("webpage_url"):
        print(f"URL:         {info['webpage_url']}")
    # Storyboards are thumbnail strips, not downloadable video formats.
    formats = [f for f in (info.get("formats") or [])
               if f.get("ext") != "mhtml"
               and "storyboard" not in str(f.get("format_note") or "")]
    if not formats:
        print("Formats:     unknown (the site did not list any)")
        return
    # Best first: tallest video first, audio-only formats last.
    formats.sort(key=lambda f: (f.get("height") or 0, f.get("tbr") or 0),
                 reverse=True)
    print(f"Formats:     {len(formats)} available")
    for fmt in formats:
        print(f"  {describe_format(fmt)}")


def parse_clip_time(text):
    """One --clip time: "20", "20.5", "0:20" or "1:02:03" -> seconds
    as a float, or None when it does not parse. The first component
    may exceed 59 ("90:00" is 90 minutes); later components must be
    under 60, so "1:99" is rejected instead of silently meaning
    something the user did not type."""
    parts = text.split(":")
    if len(parts) > 3:
        return None
    total = 0.0
    for index, part in enumerate(parts):
        if not re.fullmatch(r"\d+(?:\.\d+)?", part):
            return None
        if "." in part and index != len(parts) - 1:
            return None  # Only the seconds part may be fractional.
        value = float(part)
        if index and value >= 60:
            return None
        total = total * 60 + value
    return total


def parse_clip(value):
    """Parse a --clip value into (start, end) seconds: "0:10-0:20"
    -> (10.0, 20.0), "0:10-" -> (10.0, None) for "to the end",
    "-0:20" -> (0.0, 20.0) for "from the start". Returns
    ((start, end), None), or (None, error message)."""
    hint = ("Use START-END, e.g. --clip 0:10-0:20, --clip 10-20 or\n"
            "  --clip 1:02:03-1:02:30. Leave one side empty for\n"
            "  \"from the start\" (-0:20) or \"to the end\" (0:10-).")
    if not value or not value.strip():
        return None, f"the clip range is empty.\n  {hint}"
    text = value.strip()
    if text.count("-") != 1:
        return None, f"{text!r} does not look like a clip range.\n  {hint}"
    start_text, end_text = (part.strip() for part in text.split("-"))
    if not start_text and not end_text:
        return None, f"{text!r} does not look like a clip range.\n  {hint}"
    start = parse_clip_time(start_text) if start_text else 0.0
    end = parse_clip_time(end_text) if end_text else None
    if start is None or (end_text and end is None):
        return None, f"{text!r} does not look like a clip range.\n  {hint}"
    if end is not None and end <= start:
        return None, (f"the clip end ({end_text}) must be after the "
                      f"start ({start_text or '0'}).\n  {hint}")
    return (start, end), None


def format_clip_time(seconds):
    """10 -> '10s', 65 -> '1m05s', 3723 -> '1h02m03s', 10.5 -> '10.5s'.
    Used in the clip filename suffix, so it stays filename-safe."""
    whole = int(seconds)
    fraction = seconds - whole
    hours, rest = divmod(whole, 3600)
    minutes, secs = divmod(rest, 60)
    sec_text = f"{secs + fraction:g}" if fraction else str(secs)
    if hours:
        return f"{hours}h{minutes:02d}m{sec_text.zfill(2)}s"
    if minutes:
        return f"{minutes}m{sec_text.zfill(2)}s"
    return f"{sec_text}s"


def clip_label(clip):
    """(10.0, 20.0) -> '10s-20s', (10.0, None) -> '10s-end'."""
    start, end = clip
    return (f"{format_clip_time(start)}-"
            f"{format_clip_time(end) if end is not None else 'end'}")


# SponsorBlock categories that can be cut out of the file. The
# database also has poi_highlight and chapter, but those are marks,
# not removable segments, so they are refused with an explanation.
SPONSORBLOCK_CATEGORIES = (
    "sponsor", "intro", "outro", "selfpromo", "preview", "filler",
    "interaction", "music_offtopic", "hook",
)
# What plain --sponsorblock removes: the segments almost everyone
# skips. preview/filler/hook/music_offtopic stay unless asked for.
SPONSORBLOCK_DEFAULT = ["sponsor", "intro", "outro", "selfpromo",
                        "interaction"]


def parse_sponsorblock_categories(value):
    """Parse a --sponsorblock-categories value like "sponsor,intro"
    into a list of category names. "all" (or "default", as yt-dlp
    calls it) means every removable category, and "-preview" after
    it leaves one out, e.g. "all,-preview". Returns
    (categories, None), or (None, error message)."""
    if not value or not value.strip():
        return None, ("the category list is empty. Use e.g. "
                      "--sponsorblock-categories sponsor,intro,outro, "
                      "or plain --sponsorblock for the usual set.")
    chosen = []
    excluded = []
    take_all = False
    for part in value.split(","):
        name = part.strip().lower()
        if not name:
            return None, (f"{value.strip()!r} has an empty category "
                          "(check the commas).")
        if name in ("all", "default"):
            take_all = True
            continue
        exclude = name.startswith("-")
        if exclude:
            name = name[1:]
        if name in ("poi_highlight", "chapter"):
            return None, (f"{name} segments are marks in the "
                          "SponsorBlock database, not removable "
                          "segments, so they cannot be cut out.")
        if name not in SPONSORBLOCK_CATEGORIES:
            return None, (
                f"unknown category {name!r}. Available categories: "
                + ", ".join(SPONSORBLOCK_CATEGORIES)
                + ", or all (e.g. all,-preview).")
        (excluded if exclude else chosen).append(name)
    if excluded and not take_all:
        return None, ("a -category exclusion only makes sense with "
                      "all, e.g. --sponsorblock-categories "
                      "all,-preview.")
    if take_all:
        chosen = [name for name in SPONSORBLOCK_CATEGORIES
                  if name not in excluded] + \
                 [name for name in chosen if name not in excluded]
    # De-duplicate, keep the order the user typed.
    categories = list(dict.fromkeys(chosen))
    if not categories:
        return None, "that leaves no categories to remove."
    return categories, None


# One format ID as --info lists it: "137", "140", "hls-1234",
# "dash-...", "http-720p". yt-dlp's full format-selector language
# (bestvideo[height<=720], bv*+ba, ...) is deliberately not accepted
# here — --quality already covers those; --format-id is for exact IDs.
FORMAT_ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


def parse_format_id(value):
    """Parse a --format-id value into fallback groups of IDs to merge:
    "137+140" -> [["137", "140"]], "137+140/18" -> [["137", "140"],
    ["18"]]. Returns (groups, None), or (None, error message)."""
    if not value or not value.strip():
        return None, "the format ID is empty."
    groups = []
    for group in value.split("/"):
        ids = [part.strip() for part in group.split("+")]
        # yt-dlp selector words are not format IDs; without this,
        # "bestvideo+bestaudio" would slip through as two "IDs" and
        # act as a selector in playlist mode (which skips the
        # per-video ID check). --quality covers those choices.
        reserved = {"best", "worst", "bestvideo", "bestaudio",
                    "worstvideo", "worstaudio", "bv", "ba", "wv", "wa",
                    "b", "w", "all", "mergeall"}
        if any(not FORMAT_ID_RE.fullmatch(part)
               or part.lower() in reserved for part in ids):
            return None, (
                f"{value.strip()!r} does not look like format ID(s).\n"
                "  Use an ID from --info, e.g. --format-id 18, merge a\n"
                "  video and an audio ID with +, e.g. --format-id "
                "137+140,\n"
                "  or add a fallback with /, e.g. --format-id "
                "137+140/18.")
        groups.append(ids)
    return groups, None


def check_format_id(url, groups):
    """Check the --format-id IDs exist for this video before
    downloading, so a typo fails with the list of IDs that do exist
    instead of yt-dlp's raw "Requested format is not available".
    Returns True when a fallback group is fully available (or the
    site lists no formats to check against), False otherwise."""
    options = {
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
        # Same cap as downloading without --playlist: a bare playlist
        # URL checks only its first video, which is the one that
        # would be downloaded.
        "playlist_items": "1",
        "logger": ArchiveSkipLogger(),
    }
    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=False)
    except KeyboardInterrupt:
        print("\nCancelled.")
        raise
    except Exception as e:  # Same friendly failure the download
        friendly_error(url, e)  # itself would have hit.
        return False
    if info and info.get("entries") is not None:
        entries = [entry for entry in info["entries"] if entry]
        info = entries[0] if entries else None
    if not info:
        print(f"\nFailed: {url}")
        print("  Reason: the site returned no information for this URL.")
        return False
    # Storyboards are thumbnail strips, not downloadable formats.
    formats = [f for f in (info.get("formats") or [])
               if f.get("ext") != "mhtml"
               and "storyboard" not in str(f.get("format_note") or "")]
    if not formats:
        # Nothing to validate against; let yt-dlp decide at download.
        print("Note: the site did not list formats, so the format ID")
        print("  could not be checked before downloading.")
        return True
    # Same best-first order --info prints, so the available-ID list
    # below reads the same way.
    formats.sort(key=lambda f: (f.get("height") or 0, f.get("tbr") or 0),
                 reverse=True)
    by_id = {str(f.get("format_id")): f for f in formats}
    for ids in groups:
        if all(format_id in by_id for format_id in ids):
            for format_id in ids:
                print(f"  Format {describe_format(by_id[format_id])}")
            return True
    wanted = "/".join("+".join(ids) for ids in groups)
    missing = sorted({format_id for ids in groups for format_id in ids
                      if format_id not in by_id})
    print(f"\nFailed: {url}")
    print(f"  Reason: format ID(s) {', '.join(missing)} "
          f"(from --format-id {wanted})")
    print("  are not available for this video.")
    # A case typo is common ("MP4" for "mp4"); point at the real ID.
    similar = [by_id[format_id] for format_id in by_id
               if format_id.lower() in {m.lower() for m in missing}]
    for fmt in similar:
        print(f"  Did you mean {fmt.get('format_id')}? "
              f"({describe_format(fmt).strip()})")
    print(f"  Available format IDs: {', '.join(by_id)}")
    print("  Run with --info to see what each format is, then pick")
    print("  an ID from that list.")
    return False


def show_info(url, playlist=False, playlist_items=None):
    """--info for one URL: print metadata, download nothing.
    Returns True when info was shown for everything requested,
    False when the URL (or part of a playlist) failed."""
    print(f"\nInfo: {url}")
    if playlist:
        print("Playlist: yes — showing every video"
              + (f" (items {playlist_items})" if playlist_items else ""))
    elif looks_like_playlist(url):
        print("Note: this looks like a playlist link — only the first "
              "video")
        print("  will be shown. Add --playlist to show them all.")
    options = {
        "quiet": True,
        "no_warnings": True,
        "noplaylist": not playlist,
    }
    if playlist:
        # One bad entry must not hide the rest of the playlist.
        options["ignoreerrors"] = True
        if playlist_items:
            options["playlist_items"] = playlist_items
    else:
        # Same cap as downloading: a bare playlist URL would otherwise
        # expand to every entry even without --playlist.
        options["playlist_items"] = "1"
    log = ArchiveSkipLogger()
    options["logger"] = log
    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=False)
    except KeyboardInterrupt:
        print("\nCancelled.")
        raise
    except Exception as e:  # DownloadError and anything else, friendly.
        friendly_error(url, e)
        return False
    if not info:
        print("  Reason: the site returned no information for this URL.")
        return False
    entries = info.get("entries")
    if entries is None:
        print_video_info(info)
        return True
    entries = list(entries)
    shown = [entry for entry in entries if entry]
    if info.get("title"):
        print(f"Playlist:    {info['title']}")
    print(f"Videos:      {len(shown)}")
    for number, entry in enumerate(shown, 1):
        print(f"\n[{number}/{len(shown)}]")
        print_video_info(entry)
    failed = len(entries) - len(shown)
    if failed or log.errors:
        # ignoreerrors swallowed the per-entry errors; without this the
        # run would claim success for a half-broken playlist.
        count = failed or log.errors
        print(f"\nNote: {count} playlist video(s) could not be read; "
              "the rest are shown above.")
        return False
    return bool(shown)


class ArchiveSkipLogger:
    """Minimal yt-dlp logger that only counts what the script needs to
    know: how many videos yt-dlp skipped because they are already in
    the .downloaded history, and how many errors it reported. Playlist
    mode swallows per-video errors (ignoreerrors), so without this the
    script could not tell an all-skipped playlist from an all-failed
    one. yt-dlp routes its screen messages to logger.debug and its
    errors to logger.error when a logger is given, even in quiet mode;
    everything else is ignored, so the output stays clean."""
    def __init__(self):
        self.archive_skips = 0
        self.errors = 0
        # SponsorBlock outcomes, so the script can say whether
        # segments were actually removed, none were in the database,
        # or the site is not covered at all.
        self.sponsor_found = 0
        self.sponsor_no_match = 0
        self.sponsor_unsupported = 0
        self.sponsor_removed = 0
        # Embedded-subtitle outcomes, so the script can say whether
        # subtitles really went into the file, the video had none,
        # or this file type cannot hold a subtitle track.
        self.subtitle_embedded = 0
        self.subtitle_no_subs = 0
        self.subtitle_unsupported = 0
        self.subtitle_bad_format = 0
        # Downloads the HTTP downloader itself stopped for exceeding
        # --max-filesize (the site reported no size up front, but
        # the server's Content-Length was over the limit). Each
        # entry is the byte length the server reported.
        self.max_filesize_aborts = []
        # Description outcomes (--description): how many videos had
        # no description to save, and which description files were
        # written for a download that was then stopped for exceeding
        # --max-filesize (yt-dlp writes the description before the
        # download starts, so an aborted oversized video would
        # otherwise leave an orphan .txt behind). The description
        # written most recently belongs to the video now
        # downloading; a video with no description, or one skipped
        # as already downloaded, clears it so a later abort is not
        # blamed on an earlier video's file.
        self.description_none = 0
        self.description_present = 0
        self.max_filesize_abort_descriptions = []
        self._last_description = None
        # Metadata outcomes (--info-json), tracked the same way:
        # yt-dlp writes the .info.json before the download starts,
        # so a download stopped for exceeding --max-filesize would
        # otherwise leave an orphan .info.json behind.
        self.infojson_present = 0
        self.max_filesize_abort_infojsons = []
        self._last_infojson = None
        # Thumbnail / subtitle files written for the video now
        # downloading, tracked the same way: both are written
        # before the download starts, so a download stopped for
        # exceeding --max-filesize would otherwise leave them
        # behind as orphans (and the report would claim
        # "Thumbnail saved" for a video that was skipped).
        self.max_filesize_abort_thumbnails = []
        self._last_thumbnail = None
        self.max_filesize_abort_subtitles = []
        self._last_subtitle = None
        # Every subtitle file written this run, in order. With
        # --embed-subtitles the file is removed again after
        # embedding, so this is the only record of which format
        # the site actually gave when --subtitle-format asked for
        # one the site does not offer.
        self.subtitle_files_written = []

    def debug(self, msg):
        if "File is larger than max-filesize" in msg:
            found = re.search(r"\((\d+) bytes >", msg)
            self.max_filesize_aborts.append(
                int(found.group(1)) if found else None)
            if self._last_description:
                self.max_filesize_abort_descriptions.append(
                    self._last_description)
                self._last_description = None
            if self._last_infojson:
                self.max_filesize_abort_infojsons.append(
                    self._last_infojson)
                self._last_infojson = None
            if self._last_thumbnail:
                self.max_filesize_abort_thumbnails.append(
                    self._last_thumbnail)
                self._last_thumbnail = None
            if self._last_subtitle:
                self.max_filesize_abort_subtitles.append(
                    self._last_subtitle)
                self._last_subtitle = None
        elif "Writing video description to:" in msg:
            self._last_description = msg.split(
                "Writing video description to:", 1)[1].strip()
            # A new video started; its subtitles, thumbnail and
            # .info.json are written after its description, so any
            # earlier paths are stale.
            self._last_infojson = None
            self._last_thumbnail = None
            self._last_subtitle = None
        elif "no video description to write" in msg:
            self.description_none += 1
            self._last_description = None
            self._last_infojson = None
            self._last_thumbnail = None
            self._last_subtitle = None
        elif "Video description is already present" in msg:
            self.description_present += 1
            self._last_description = None
            self._last_infojson = None
            self._last_thumbnail = None
            self._last_subtitle = None
        elif "Writing video subtitles to:" in msg:
            self._last_subtitle = msg.split(
                "Writing video subtitles to:", 1)[1].strip()
            self.subtitle_files_written.append(self._last_subtitle)
        elif "There are no subtitles for the requested languages" \
                in msg or "Video subtitle" in msg \
                and "is already present" in msg:
            # No subtitle file was written for this video (or the
            # one that is there predates this run and must be
            # kept), so a later abort must not delete anything.
            self._last_subtitle = None
        elif "Writing video thumbnail" in msg and " to: " in msg:
            self._last_thumbnail = msg.split(" to: ", 1)[1].strip()
        elif "There are no video thumbnails to download" in msg \
                or "Video thumbnail is already present" in msg:
            self._last_thumbnail = None
        elif "Writing video metadata as JSON to:" in msg:
            self._last_infojson = msg.split(
                "Writing video metadata as JSON to:", 1)[1].strip()
        elif "Video metadata is already present" in msg:
            self.infojson_present += 1
            self._last_infojson = None
        elif "has already been recorded in the archive" in msg:
            self.archive_skips += 1
            self._last_description = None
            self._last_infojson = None
            self._last_thumbnail = None
            self._last_subtitle = None
        elif "Embedding subtitles in" in msg:
            self.subtitle_embedded += 1
        elif "aren't any subtitles to embed" in msg:
            self.subtitle_no_subs += 1
        elif "Subtitles can only be embedded in" in msg:
            self.subtitle_unsupported += 1
        elif "SponsorBlock is not supported for" in msg:
            self.sponsor_unsupported += 1
        elif "No matching segments were found in the SponsorBlock" in msg:
            self.sponsor_no_match += 1
        elif "segments in the SponsorBlock database" in msg:
            found = re.search(r"Found (\d+) segments", msg)
            self.sponsor_found += int(found.group(1)) if found else 1
        elif "Removing chapters from" in msg:
            self.sponsor_removed += 1

    def info(self, msg):
        pass

    def warning(self, msg):
        # The embed-subtitle postprocessor warns (instead of failing)
        # when a subtitle format cannot go into this container, e.g.
        # a non-WebVTT subtitle for a WebM file, or JSON subtitles.
        if ("Only WebVTT subtitles can be embedded" in msg
                or "JSON subtitles cannot be embedded" in msg
                or "Skipping embedding" in msg):
            self.subtitle_bad_format += 1

    def error(self, msg):
        self.errors += 1


class MaxFilesizeFilter:
    """yt-dlp match_filter for --max-filesize: skip a video whose
    selected format(s) are larger than the limit, before any of it
    is downloaded.

    yt-dlp calls this twice per video: once with incomplete=True
    (or a set of format fields) before the format is chosen, when
    there is no selected size to check yet, and once with
    incomplete=False after selection, when info_dict describes the
    chosen format — or carries requested_formats when a separate
    video and audio format will be merged, in which case both
    sizes count. Only the second call decides.

    Outcomes are recorded for the report afterwards: too_large
    holds (title, size, approximate) per skipped video, unknown
    holds the titles whose size the site did not report at all
    (those download anyway; the downloader's own max_filesize
    still stops them if the server reports a length over the
    limit)."""

    def __init__(self, limit):
        self.limit = limit
        self.too_large = []
        self.unknown = []

    def __call__(self, info, incomplete=False):
        if incomplete:
            return None
        parts = info.get("requested_formats") or [info]
        known = 0
        unknown_part = False
        approximate = False
        for part in parts:
            size = part.get("filesize")
            if size is None:
                size = part.get("filesize_approx")
                approximate = approximate or size is not None
            if size is None:
                unknown_part = True
            else:
                known += size
        title = info.get("title") or info.get("id") or "video"
        if known > self.limit:
            # Even with an unknown part still to add, the known
            # part alone is already over the limit.
            self.too_large.append(
                (title, known, approximate or unknown_part))
            return (f'Skipping "{title}" because it is larger than '
                    f"--max-filesize ({known} bytes > "
                    f"{self.limit} bytes)")
        if unknown_part:
            self.unknown.append(title)
        return None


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
            eta_text = f"{int(eta)}s" if eta is not None else "?s"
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


def friendly_error(url, error, container=None, audio_format="mp3",
                   format_id=None, retries=None):
    """Turn yt-dlp errors into plain-language messages."""
    message = str(error).lower()
    print(f"\nFailed: {url}")
    # Specific matches first: several yt-dlp errors contain generic words
    # ("not available", "not a valid URL") that would trip the wrong branch.
    if "not a valid url" in message:
        print("  Reason: this doesn't look like a valid video URL.")
        print("  Check the link and try again.")
    elif "requested format is not available" in message:
        if format_id:
            print(f"  Reason: format ID(s) {format_id} are not "
                  "available")
            print("  for this video. Run with --info to see the "
                  "format IDs")
            print("  this video offers, then pick from that list.")
        else:
            print("  Reason: no video format matches the requested "
                  "quality.")
            print("  Try --quality best, or try another video.")
    elif "unable to obtain file audio codec" in message or "no audio" in message:
        print("  Reason: this video has no audio track, so there is nothing")
        print(f"  to save as {audio_format.upper()}. Try --quality best instead.")
    elif "http error 403" in message or "forbidden" in message:
        print("  Reason: the site refused the download (HTTP 403 Forbidden).")
        print("  The video may block automated downloads; try another video.")
    elif "http error 404" in message:
        print("  Reason: the link was not found (HTTP 404). Check the URL.")
    elif "http error 429" in message or "too many requests" in message:
        # Before the generic branches: a 429 used to fall through
        # to the raw yt-dlp error, with no hint that waiting (or
        # spacing downloads out) is the fix.
        print("  Reason: the site is rate-limiting downloads "
              "(HTTP 429,")
        print("  too many requests). Wait a while and try again; "
              "for a")
        print("  playlist or batch, --sleep-interval 5 spaces the "
              "downloads")
        print("  out so this is less likely to happen.")
    elif re.search(r"http error 5\d\d", message):
        # Before the "unavailable" branch below: a 503 says
        # "Service Unavailable", which used to be misreported as
        # "this video is unavailable or has been removed" — a
        # server hiccup is temporary, a removed video is not.
        print("  Reason: the site's server answered with an error "
              "(HTTP 5xx),")
        print("  which is usually temporary. Try again in a little "
              "while.")
        if retries:
            print(f"  (The download was already retried up to "
                  f"{retries} time(s)")
            print(f"  with --retries {retries} and still failed.)")
    elif "private" in message:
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
    elif "network" in message or "timed out" in message \
            or "connection" in message or "urlopen error" in message \
            or "eof occurred" in message \
            or "remote end closed" in message \
            or "temporary failure" in message \
            or "name or service not known" in message \
            or "getaddrinfo" in message \
            or "broken pipe" in message:
        print("  Reason: network problem. Check your internet and try again.")
        if retries:
            # Say the retries already happened, so re-running the
            # same command at once does not look like the fix.
            print(f"  (The download was already retried up to "
                  f"{retries} time(s)")
            print(f"  with --retries {retries} and still failed.)")
    elif "sponsorblock" in message:
        print("  Reason: SponsorBlock could not be applied to this")
        print("  video (its database may be unreachable, or the")
        print("  segments do not fit this file). Try again, or")
        print("  download without --sponsorblock.")
    elif "thumbnail embedding" in message or "embed" in message and "thumbnail" in message:
        print("  Reason: this file type cannot hold embedded cover art.")
        print("  Supported: mp4/mkv video, mp3/opus/m4a audio. Try")
        print("  --container mkv, or download without --thumbnail.")
    elif "subtitle" in message and "embed" in message:
        print("  Reason: the subtitles could not be embedded into "
              "this file")
        print("  (only mp4/mov/m4a/webm/mkv/mka can hold a subtitle "
              "track,")
        print("  and WebM only takes WebVTT subtitles). Try "
              "--container mkv,")
        print("  or use --subtitles for a separate subtitle file.")
    elif "ffmpeg" in message:
        if shutil.which("ffmpeg"):
            # ffmpeg is installed but refused the job (e.g. it could
            # not seek in the stream to cut a clip); claiming it is
            # missing would send the user reinstalling for nothing.
            print("  Reason: ffmpeg could not process this video "
                  "(it may")
            print("  not be able to seek in this site's stream). "
                  "Try without")
            print("  --clip / --container, or try another video.")
        else:
            print("  Reason: ffmpeg is missing (needed for MP3 / "
                  "merging).")
            print("  Install ffmpeg, then try again. See README.md.")
    elif "conversion failed" in message or "postprocessing" in message:
        # ffmpeg refused the re-mux: the video's codecs don't fit the
        # requested container (typical case: h264 video into WebM).
        print("  Reason: ffmpeg could not convert this video into the")
        print(f"  requested container ({container or 'unknown'}).")
        if container == "webm":
            print("  WebM only takes VP8/VP9/AV1 video and Opus/Vorbis audio;")
            print("  this video's codecs don't fit. Try --container mkv")
            print("  instead, or download without --container.")
        else:
            print("  The video's codecs may not fit that container.")
            print("  Try --container mkv, or download without --container.")
    else:
        print(f"  Reason: {error}")


# Every subtitle format a site might hand over (the same list
# yt-dlp itself recognises). A missing extension here makes a
# saved subtitle file look like none arrived: a ".en.json3" file
# used to be saved next to the video and still reported as
# "no subtitles available".
SUBTITLE_EXTS = (".srt", ".vtt", ".ass", ".ssa", ".ttml", ".sbv",
                 ".lrc", ".dfxp", ".fs", ".ismt", ".json3", ".sami",
                 ".scc", ".srv1", ".srv2", ".srv3", ".tt", ".xml")
# Thumbnail image formats a site might hand over. A missing
# extension here makes a saved thumbnail look like none arrived:
# an .avif thumbnail used to be saved next to the video and still
# reported as "no thumbnail available".
THUMBNAIL_EXTS = (".jpg", ".jpeg", ".png", ".webp", ".avif",
                  ".bmp", ".gif", ".svg", ".tif", ".tiff")
# Every container a site might hand over. A missing extension here
# makes a finished download look like nothing arrived: a .m4v file
# used to download in full and still be reported as "no new video
# file appeared ... probably already downloaded".
VIDEO_EXTS = (".mp4", ".mkv", ".webm", ".mov", ".avi", ".flv", ".m4ts",
              ".m4v", ".ts", ".m2ts", ".mts", ".wmv", ".mpg", ".mpeg",
              ".3gp", ".3g2", ".ogv", ".f4v", ".vob", ".asf", ".divx",
              ".rm", ".rmvb", ".m2v", ".mxf", ".mod",
              # yt-dlp's fallback extension when a site gives a
              # download no recognisable extension at all.
              ".unknown_video",
              ".mp3", ".m4a", ".m4b", ".opus", ".wav", ".ogg", ".oga",
              ".spx", ".aac", ".flac", ".aiff", ".wma", ".mka",
              ".mp2", ".ac3", ".dts")


def looks_like_playlist(url):
    """Cheap check: does this URL look like a playlist link?"""
    lowered = url.lower()
    return ("list=" in lowered or "/playlist" in lowered
            or "/sets/" in lowered or "playlist?" in lowered)


def build_options(quality, output_dir, subtitles=False, subtitle_lang="en",
                  auto_subtitles=False, thumbnail=False,
                  playlist=False, playlist_items=None, container=None,
                  resume=True, rate_limit=None, output_template=None,
                  audio_format="mp3", skip_downloaded=True, logger=None,
                  format_id=None, clip=None, embed_metadata=False,
                  sponsorblock=None, embed_subtitles=False,
                  max_filesize=None, max_filesize_filter=None,
                  description=False, info_json=False, retries=None,
                  concurrent_fragments=None, sleep_interval=None,
                  subtitle_format=None):
    """yt-dlp options for the chosen quality."""
    template = output_template or DEFAULT_TEMPLATE
    if clip:
        # A clip must not land on the full video's filename (or the
        # other way round), so the range goes into the name:
        # "Title [id] [clip 10s-20s].mp4". Insert it before the
        # extension placeholder when the template names one itself.
        suffix = f" [clip {clip_label(clip)}]"
        if ".%(ext)s" in template:
            head, _, tail = template.rpartition(".%(ext)s")
            template = head + suffix + ".%(ext)s" + tail
        elif "%(ext)s" in template:
            template = template.replace("%(ext)s", suffix + ".%(ext)s", 1)
        else:
            template += suffix
    options = {
        # --format-id is an exact selector ("137+140", "18",
        # "137+140/18") and overrides --quality entirely.
        "format": format_id or QUALITY_FORMATS[quality],
        "outtmpl": os.path.join(output_dir, build_template(template)),
        "progress_hooks": [progress_hook],
        "noprogress": True,
        "noplaylist": not playlist,
        "quiet": True,
        "no_warnings": True,
        "restrictfilenames": False,
        # Resume partial downloads instead of starting over (yt-dlp
        # also defaults to this; set explicitly so the behaviour is
        # a deliberate feature, not an accident of the default).
        "continuedl": resume,
    }
    if clip:
        # Download only this range (yt-dlp cuts it with ffmpeg; an
        # open end means "to the end of the video").
        # force_keyframes_at_cuts re-encodes at the cut points:
        # without it ffmpeg stream-copies from the previous
        # keyframe, so the clip file keeps everything before the
        # start hidden inside it (for a video whose only keyframe
        # is at 0:00, a clip of the last 2 seconds came out the
        # size of the whole file) and the duration is approximate.
        start, end = clip
        options["download_ranges"] = download_range_func(
            None, [(start, end if end is not None else float("inf"))])
        options["force_keyframes_at_cuts"] = True
    if skip_downloaded and not clip:
        # Skip videos that are already in the history file: yt-dlp
        # records "extractor id" per downloaded video in .downloaded
        # (in the output folder) and skips those entries on later runs
        # — per video, so a playlist only re-downloads its new entries.
        # Clips deliberately do not use the history: the archive key
        # is the whole video, so recording a clip would make a later
        # full download skip, and a recorded full download would make
        # the clip skip. A clip file that already exists is still
        # kept as-is (yt-dlp does not overwrite it without --no-skip).
        options["download_archive"] = os.path.join(output_dir,
                                                   ".downloaded")
    elif not skip_downloaded:
        # --no-skip means "download it again". The archive is not
        # consulted, but a file that is already in the folder would
        # still make yt-dlp skip the video — force the re-download.
        options["overwrites"] = True
    if logger is not None:
        options["logger"] = logger
    if rate_limit:
        # yt-dlp throttles the download to this many bytes per second.
        options["ratelimit"] = rate_limit
    if retries is not None:
        # Retry network failures this many extra times; the same
        # count applies to stream fragments (HLS/DASH pieces),
        # which fail independently of the main download. 0 turns
        # retrying off entirely. Without --retries neither option
        # is set, so yt-dlp's own defaults apply.
        options["retries"] = retries
        options["fragment_retries"] = retries
    if concurrent_fragments is not None:
        # Download this many HLS/DASH fragments at once instead of
        # one after another. Only fragmented streams have pieces
        # to parallelise; a plain file download is unaffected.
        # Without --concurrent-fragments the option is not set, so
        # yt-dlp's own default applies.
        options["concurrent_fragment_downloads"] = concurrent_fragments
    if sleep_interval is not None:
        # Wait this many seconds before each download (playlist
        # and batch entries included), so a long run is less
        # likely to be rate-limited. 0 means no wait, the same as
        # leaving --sleep-interval out. Without the option it is
        # not set, so yt-dlp's own default (no wait) applies.
        # Fragments are not waited for: yt-dlp zeroes the sleep
        # for fragment downloads itself.
        options["sleep_interval"] = sleep_interval
    if max_filesize:
        # Two layers: the match_filter checks the size the site
        # reports for the selected format(s) before downloading
        # (merged video+audio counted together, per playlist
        # entry), and the downloader's own max_filesize stops a
        # download whose server-reported length is over the limit
        # even when the site reported no size up front.
        options["max_filesize"] = max_filesize
        if max_filesize_filter is not None:
            options["match_filter"] = max_filesize_filter
    if container and (quality != "audio" or format_id):
        # Re-mux into the chosen container with ffmpeg (no re-encode:
        # fast and lossless). yt-dlp swaps the file extension itself.
        # NOTE: the top-level "remuxvideo" param only works via the yt-dlp
        # CLI; the library API needs this postprocessor entry instead
        # (spelled "preferedformat", as yt-dlp spells it).
        options.setdefault("postprocessors", []).append(
            {"key": "FFmpegVideoRemuxer", "preferedformat": container}
        )
    if playlist:
        # One bad video must not abort the rest of the playlist.
        options["ignoreerrors"] = True
        if playlist_items:
            options["playlist_items"] = playlist_items
    else:
        # "noplaylist" alone does NOT limit a playlist URL: it only stops
        # a *video* URL that carries a list= parameter from pulling in its
        # playlist. A bare playlist URL would still download everything,
        # so cap it to the first entry explicitly.
        options["playlist_items"] = "1"
    if quality == "audio" and not format_id:
        # --format-id saves the chosen format as-is, so no audio
        # extraction on top of it. wav is lossless PCM, so there is
        # no quality setting to pass;
        # the lossy formats get the usual 192 kbps.
        extract = {
            "key": "FFmpegExtractAudio",
            "preferredcodec": audio_format,
        }
        if audio_format != "wav":
            extract["preferredquality"] = "192"
        # Append, don't replace: replacing would silently drop a
        # remux/metadata postprocessor added earlier.
        options.setdefault("postprocessors", []).append(extract)
    if subtitles or auto_subtitles or embed_subtitles:
        options["subtitleslangs"] = [subtitle_lang]
        if subtitle_format == "best":
            # Whatever subtitle format the site rates highest,
            # even one many players cannot open (e.g. json3).
            options["subtitlesformat"] = "best"
        elif subtitle_format in ("srt", "vtt"):
            # The format asked for, falling back to the best
            # available when the site does not offer it — the
            # report afterwards says so instead of pretending
            # the asked-for format arrived. This applies when
            # embedding too: asking for srt with a WebM file
            # really fetches SRT, which then cannot be embedded
            # (reported, subtitle file kept — see download_one).
            options["subtitlesformat"] = f"{subtitle_format}/best"
        elif embed_subtitles:
            # Prefer WebVTT when embedding: it goes into mp4, mkv and
            # webm alike, while SRT cannot be embedded in WebM at all
            # (yt-dlp would warn and silently skip the embedding).
            options["subtitlesformat"] = "vtt/srt/best"
        else:
            # "srt/best": prefer SRT when the site offers it,
            # otherwise take whatever subtitle format is available.
            options["subtitlesformat"] = "srt/best"
        if subtitles or embed_subtitles:
            # --embed-subtitles implies downloading the (manual)
            # subtitles; --auto-subtitles adds auto-generated ones.
            options["writesubtitles"] = True
        if auto_subtitles:
            options["writeautomaticsub"] = True
    if thumbnail:
        options["writethumbnail"] = True
    if description:
        # yt-dlp writes the description next to the video as
        # "<name>.description"; download_one renames it to .txt.
        options["writedescription"] = True
    if info_json:
        # yt-dlp writes the full metadata next to the video as
        # "<name>.info.json" (the raw metadata the site provides,
        # format list included).
        options["writeinfojson"] = True
    if description or info_json:
        # allow_playlist_files off: without it yt-dlp also writes
        # the playlist's own description / metadata as extra
        # files, but --description and --info-json are per video
        # (playlist entries included).
        options["allow_playlist_files"] = False
    if embed_subtitles:
        # Subtitle track inside the file. This must run after the
        # remux/audio-extract postprocessors above (so the final
        # container is the one that gets the track) and before
        # ModifyChapters below (so SponsorBlock cutting also cuts
        # the subtitle track and its timings stay in sync) — the
        # same order yt-dlp's own CLI uses. already_have_subtitle
        # keeps the separate subtitle file when the user also asked
        # for one with --subtitles; otherwise the file is temporary
        # and is removed after embedding. (--auto-subtitles there
        # just means "accept auto-generated subtitles for
        # embedding", not "keep the file".)
        options.setdefault("postprocessors", []).append(
            {"key": "FFmpegEmbedSubtitle",
             "already_have_subtitle": bool(subtitles)})
    if sponsorblock:
        # Cut SponsorBlock segments out of the file. The SponsorBlock
        # postprocessor only fetches the segment list (after_filter,
        # before the download; YouTube only — other sites report
        # "not supported" and the file is left alone), and
        # ModifyChapters does the actual cutting with ffmpeg. It
        # must run before FFmpegMetadata below, the same order
        # yt-dlp's own CLI uses.
        options.setdefault("postprocessors", []).append(
            {"key": "SponsorBlock", "categories": sponsorblock,
             "when": "after_filter"})
        options["postprocessors"].append(
            {"key": "ModifyChapters",
             "remove_sponsor_segments": sponsorblock})
    if embed_metadata:
        # Title/uploader/date/description into the file itself.
        # add_infojson off: an .info.json (with --info-json) is a
        # separate file next to the video, not an attachment
        # inside it, and the default would try to attach one to
        # mkv files.
        options.setdefault("postprocessors", []).append(
            {"key": "FFmpegMetadata", "add_chapters": True,
             "add_metadata": True, "add_infojson": False})
        if thumbnail:
            # Cover art too. already_have_thumbnail keeps the
            # thumbnail file next to the video (--thumbnail asked
            # for it as a file, not only as embedded art).
            options["postprocessors"].append(
                {"key": "EmbedThumbnail",
                 "already_have_thumbnail": True})
    return options


def snapshot_files(output_dir):
    """All files under output_dir: relative path -> (mtime, size).
    Used as the 'before' snapshot so a file that lands in a subfolder
    (e.g. via an --output-template like "%(id)s/%(title)s") is still
    recognised as new. The mtime/size pair matters too: a re-download
    of a file that already exists (e.g. --no-resume, or --no-skip)
    writes over the same path, so comparing names alone would wrongly
    claim "nothing was re-downloaded" even though the file was just
    fetched again from scratch."""
    found = {}
    for root, _dirs, names in os.walk(output_dir):
        for name in names:
            path = os.path.join(root, name)
            try:
                stat = os.stat(path)
            except OSError:
                continue
            found[os.path.relpath(path, output_dir)] = (
                stat.st_mtime_ns, stat.st_size)
    return found


def find_new_files(before, output_dir, match):
    """Files that appeared in output_dir during this download and match,
    plus files that were already there but changed (re-downloaded).
    Looks in subfolders too, so --output-template subfolders are covered."""
    found = []
    for path, stat in sorted(snapshot_files(output_dir).items()):
        if path in before and before[path] == stat:
            continue
        if match(path):
            found.append(path)
    return found


def find_new_subtitle_files(before, output_dir, lang):
    """Subtitle files that appeared in output_dir during this download.
    The language in the filename is matched case-insensitively:
    --subtitle-lang EN downloads a ".en.srt" file, and a case-sensitive
    check used to claim "no subtitles available in 'EN'" for a file
    that had just been saved."""
    marker = f".{lang.lower()}."
    return find_new_files(
        before, output_dir,
        lambda name: marker in name.lower()
        and name.lower().endswith(SUBTITLE_EXTS))


def find_new_thumbnail_files(before, output_dir):
    """Thumbnail files that appeared in output_dir during this download."""
    return find_new_files(
        before, output_dir,
        lambda name: name.lower().endswith(THUMBNAIL_EXTS))


def find_new_description_files(before, output_dir):
    """Description files yt-dlp wrote during this download. yt-dlp
    always uses the .description extension for them."""
    return find_new_files(
        before, output_dir,
        lambda name: name.lower().endswith(".description"))


def find_new_info_json_files(before, output_dir):
    """Metadata files yt-dlp wrote during this download. yt-dlp
    always uses the .info.json extension for them."""
    return find_new_files(
        before, output_dir,
        lambda name: name.lower().endswith(".info.json"))


def finalize_description_files(before, output_dir):
    """Turn the .description files yt-dlp just wrote into the .txt
    files --description promises. Returns (saved, empty_count):
    the .txt names saved, and how many descriptions were empty.

    A site can provide an empty (or whitespace-only) description;
    yt-dlp writes that as an empty file, which looks like a broken
    download — remove it and count it as no description instead.
    Renaming replaces an older .txt of the same name, the same way
    yt-dlp itself overwrites an older .description file."""
    saved = []
    empty_count = 0
    for name in find_new_description_files(before, output_dir):
        path = os.path.join(output_dir, name)
        try:
            with open(path, "rb") as f:
                content = f.read()
        except OSError:
            continue
        if not content.strip():
            try:
                os.remove(path)
            except OSError:
                pass
            empty_count += 1
            continue
        target = name[:-len(".description")] + ".txt"
        try:
            os.replace(path, os.path.join(output_dir, target))
        except OSError:
            # Keep the .description file and report it as it is
            # rather than claiming a .txt that does not exist.
            target = name
        if target not in saved:
            saved.append(target)
    return saved, empty_count


def find_new_video_files(before, output_dir):
    """Video/audio files that appeared in output_dir during this download."""
    return find_new_files(
        before, output_dir,
        lambda name: name.lower().endswith(VIDEO_EXTS))


def is_empty_media_file(path):
    """True when a downloaded clip file holds no audio/video stream.
    A clip range that starts after the video ends does not error in
    yt-dlp/ffmpeg — it produces a tiny container with no streams,
    which used to be reported as "Saved!". ffprobe (shipped with
    ffmpeg, which --clip already needs) decides when available;
    otherwise a file of at most 1 KB cannot hold a real clip."""
    ffprobe = shutil.which("ffprobe")
    if ffprobe:
        try:
            result = subprocess.run(
                [ffprobe, "-v", "error", "-show_entries",
                 "stream=codec_type", "-of", "csv=p=0", path],
                capture_output=True, text=True, timeout=15)
            if result.returncode == 0:
                return not result.stdout.strip()
        except (OSError, subprocess.TimeoutExpired):
            pass
    try:
        return os.path.getsize(path) <= 1024
    except OSError:
        return False


def find_part_files(output_dir):
    """Partial (.part) files left by an interrupted download, including
    ones in subfolders made by an --output-template."""
    parts = []
    for root, _dirs, names in os.walk(output_dir):
        for name in names:
            if name.endswith(".part"):
                parts.append(os.path.relpath(os.path.join(root, name),
                                             output_dir))
    return sorted(parts)


def download_one(url, quality, output_dir, subtitles=False,
                 subtitle_lang="en", auto_subtitles=False, thumbnail=False,
                 playlist=False, playlist_items=None, container=None,
                 resume=True, rate_limit=None, output_template=None,
                 audio_format="mp3", skip_downloaded=True,
                 format_id=None, format_groups=None, clip=None,
                 embed_metadata=False, sponsorblock=None,
                 embed_subtitles=False, max_filesize=None,
                 description=False, info_json=False, retries=None,
                 concurrent_fragments=None, sleep_interval=None,
                 subtitle_format=None):
    """Download one URL. Returns True on success, "skipped" when the
    video was already downloaded (recorded in .downloaded) or was
    larger than --max-filesize, False on failure."""
    print(f"\nDownloading: {url}")
    if format_id:
        print(f"Format ID: {format_id}  |  Folder: {output_dir}")
    else:
        print(f"Quality: {quality}  |  Folder: {output_dir}")
    if quality == "audio" and not format_id:
        print(f"Audio format: {audio_format}")
    if output_template:
        print(f"Filename template: {output_template}")
    if clip:
        start, end = clip
        print(f"Clip: {format_duration(start)}-"
              f"{format_duration(end) if end is not None else 'end'} "
              "— only this part will be downloaded")
        print("  (re-encoded so the cut is exact; this takes a "
              "little longer)")
    if skip_downloaded and clip:
        # Clips bypass the .downloaded history (see build_options);
        # say so, or a re-run looks like the skip feature broke.
        print("Clips are not recorded in .downloaded, so the full "
              "video")
        print("  can still be downloaded later. An existing clip file "
              "is")
        print("  kept as-is; use --no-skip to download the clip again.")
    elif skip_downloaded:
        print("Already-downloaded videos will be skipped "
              "(history: .downloaded in this folder)")
    else:
        print("Re-downloading even if already downloaded (--no-skip)")
    if rate_limit:
        print(f"Rate limit: {format_rate(rate_limit)}")
    if retries is not None:
        if retries == 0:
            print("Retries: 0 — a network failure will not be "
                  "retried")
        else:
            print(f"Retries: up to {retries} extra attempt(s) on "
                  "network or")
            print("  fragment failure")
    if concurrent_fragments is not None:
        print(f"Concurrent fragments: {concurrent_fragments} "
              "fragment(s) at once")
        print("  (only helps HLS/DASH streams; a plain file "
              "download is")
        print("  unaffected)")
    if sleep_interval is not None:
        if sleep_interval == 0:
            print("Sleep interval: 0 — no wait before downloads")
        else:
            print(f"Sleep interval: "
                  f"{format_sleep_interval(sleep_interval)} "
                  "second(s) wait")
            print("  before each download (including the first "
                  "video, and")
            print("  each part of a merged video+audio "
                  "download). This")
            print("  slows the total time; it only spaces "
                  "downloads out,")
            print("  e.g. to avoid a site's rate limit.")
    if max_filesize:
        print(f"Max file size: {format_size(max_filesize)} "
              f"({max_filesize:,} bytes) — larger videos are skipped")
        if clip:
            print("Note: --max-filesize is checked against the full "
                  "video's")
            print("  size, before clipping.")
    if container and (quality != "audio" or format_id):
        print(f"Container: {container} (re-muxed with ffmpeg)")
    if playlist:
        print("Playlist: yes — downloading all videos"
              + (f" (items {playlist_items})" if playlist_items else ""))
        if clip:
            print(f"Note: the same clip range ({clip_label(clip)}) "
                  "is cut from")
            print("  every playlist video.")
        if format_id:
            print(f"Note: format ID(s) {format_id} must exist in each "
                  "playlist")
            print("  video; entries without them will fail while the "
                  "rest download.")
        if max_filesize:
            print("Note: each playlist video is checked against "
                  "--max-filesize")
            print("  on its own; oversized ones are skipped and the "
                  "rest download.")
    elif looks_like_playlist(url):
        print("Note: this looks like a playlist link — only the first video")
        print("  will be downloaded. Add --playlist to download them all.")
    if subtitles or auto_subtitles or embed_subtitles:
        print(f"Subtitles: {subtitle_lang}"
              f"{' (including auto-generated)' if auto_subtitles else ''}"
              + (f", format: {subtitle_format}"
                 if subtitle_format else ""))
    if embed_subtitles:
        print("Embedded subtitles: yes — the subtitles go inside "
              "the video file"
              + (" (separate subtitle file kept too)"
                 if subtitles else ""))
    if thumbnail:
        print("Thumbnail: yes")
    if description:
        print("Description: yes — saved as a .txt file next to "
              "the video")
    if info_json:
        print("Metadata JSON: yes — saved as a .info.json file "
              "next to")
        print("  the video (raw metadata from the site, format "
              "list included)")
    if sponsorblock:
        print(f"SponsorBlock: removing {', '.join(sponsorblock)} "
              "segments")
        print("  (YouTube only; other sites download as-is)")
    if embed_metadata:
        print("Embedded metadata: yes"
              + (" (thumbnail embedded as cover art too)"
                 if thumbnail else ""))
    if resume:
        # A folder can hold .part files from other videos too, so don't
        # name them as if they all belong to this download — just say
        # how many there are. yt-dlp resumes the matching one itself.
        parts = find_part_files(output_dir)
        if parts:
            print(f"Found {len(parts)} partial download(s) in this folder"
                  " — resuming where possible.")
    else:
        # No manual deletion here on purpose: with continuedl off,
        # yt-dlp discards only the .part file of the video it is about
        # to download. Deleting every .part in the folder (what the
        # script used to do) also wiped other videos' partial downloads.
        print("Starting fresh: any partial file for this video will be "
              "discarded.")
    if format_id and not playlist:
        # Validate the IDs against this video first: a wrong ID then
        # fails here with the available IDs listed, instead of after
        # yt-dlp's raw "Requested format is not available". Playlists
        # skip the pre-check (each entry has its own formats) and rely
        # on the per-entry failure reporting below.
        if not check_format_id(url, format_groups):
            return False
    before = snapshot_files(output_dir) if os.path.isdir(output_dir) else {}
    skip_log = ArchiveSkipLogger()
    size_filter = MaxFilesizeFilter(max_filesize) if max_filesize else None
    try:
        with yt_dlp.YoutubeDL(build_options(
                quality, output_dir, subtitles, subtitle_lang,
                auto_subtitles, thumbnail, playlist, playlist_items,
                container, resume, rate_limit, output_template,
                audio_format, skip_downloaded, skip_log,
                format_id, clip, embed_metadata, sponsorblock,
                embed_subtitles=embed_subtitles,
                max_filesize=max_filesize,
                max_filesize_filter=size_filter,
                description=description,
                info_json=info_json,
                retries=retries,
                concurrent_fragments=concurrent_fragments,
                sleep_interval=sleep_interval,
                subtitle_format=subtitle_format)) as ydl:
            ydl.download([url])
    except KeyboardInterrupt:
        # Ctrl+C during a download used to dump a raw traceback; say so
        # plainly and let the caller stop the whole run.
        print("\nCancelled.")
        raise
    except DownloadError as e:
        friendly_error(url, e, container, audio_format, format_id,
                       retries=retries)
        return False
    except Exception as e:  # Anything else, still friendly.
        friendly_error(url, e, container, audio_format, format_id,
                       retries=retries)
        return False
    # --max-filesize outcomes, reported as they actually happened:
    # videos skipped by the pre-download size check, downloads the
    # server-reported length stopped, and videos whose size the
    # site never reported (so the pre-check could not decide).
    too_large = size_filter.too_large if size_filter else []
    size_aborts = skip_log.max_filesize_aborts
    if size_aborts:
        # A merged download stopped this way can leave the other
        # format's part file ("Title.f140.m4a") behind; it is not a
        # finished video, so remove it instead of counting it as
        # one. (A single-format abort leaves nothing behind.)
        for name in find_new_video_files(before, output_dir):
            if re.search(r"\.f[^.]+\.[^.]+$", name):
                try:
                    os.remove(os.path.join(output_dir, name))
                except OSError:
                    pass
        # The description is written before the download starts,
        # so an aborted oversized video leaves its .description
        # file behind with no video next to it; remove the ones
        # this run created (a description file that was already
        # there from an earlier download is kept).
        for path in skip_log.max_filesize_abort_descriptions:
            name = os.path.relpath(path, output_dir)
            if name not in before:
                try:
                    os.remove(path)
                except OSError:
                    pass
        # Same for the .info.json, also written before the
        # download starts.
        for path in skip_log.max_filesize_abort_infojsons:
            name = os.path.relpath(path, output_dir)
            if name not in before:
                try:
                    os.remove(path)
                except OSError:
                    pass
        # Same for the thumbnail and subtitle files, also written
        # before the download starts: an aborted oversized video
        # used to leave its thumbnail behind and still be
        # reported as "Thumbnail saved".
        for path in skip_log.max_filesize_abort_thumbnails \
                + skip_log.max_filesize_abort_subtitles:
            name = os.path.relpath(path, output_dir)
            if name not in before:
                try:
                    os.remove(path)
                except OSError:
                    pass
    for title, size, approximate in too_large:
        print(f"Skipped: \"{title}\" is "
              f"{'~' if approximate else ''}{format_size(size)} "
              f"({size:,} bytes), larger than --max-filesize "
              f"{format_size(max_filesize)}. Not downloaded.")
    for reported in size_aborts:
        size_text = (f" ({reported:,} bytes)"
                     if reported is not None else "")
        print(f"Skipped: this download is larger than "
              f"--max-filesize {format_size(max_filesize)}"
              f"{size_text} — the server reported a length over "
              "the limit, so it was not saved.")
    if size_filter and size_filter.unknown:
        count = len(size_filter.unknown)
        print(f"Note: the site did not report a size for "
              f"{count} video(s), so --max-filesize could not be")
        if clip:
            # ffmpeg fetches only the clip range, so the
            # server-length stop below does not apply to clips
            # (verified: a clip from an oversized unknown-size
            # video downloads anyway). Say so instead of claiming
            # a check that never happens.
            print("  checked before downloading, and the clip "
                  "download itself")
            print("  has no length check — the clip file may be "
                  "larger than")
            print("  the limit.")
        else:
            print("  checked before downloading; the download is "
                  "still stopped")
            print("  if the server itself reports a length over "
                  "the limit.")
    new_videos = find_new_video_files(before, output_dir)
    # When everything was skipped as already downloaded (or as too
    # large), nothing new was fetched — claiming "no
    # subtitles/thumbnail available" then is false (the files from
    # the earlier download are right there, or nothing was fetched
    # at all), so those notes are suppressed and the skipped
    # message below explains what happened.
    all_skipped = bool(skip_log.archive_skips or too_large
                       or size_aborts) and not new_videos
    # A clip range starting after the video ends yields an empty
    # container instead of an error. Detect and remove those files
    # BEFORE reporting subtitles/thumbnail/SponsorBlock below: the
    # thumbnail and subtitle files are written before the clip is
    # cut, so an empty clip used to leave its thumbnail behind as
    # an orphan and still be reported as "Thumbnail saved" for a
    # download that failed (the .description/.info.json orphans
    # were already cleaned up; thumbnail/subtitle were not).
    empty_clip_partial = False
    if clip:
        new_videos = find_new_video_files(before, output_dir)
        empty = [name for name in new_videos
                 if is_empty_media_file(os.path.join(output_dir, name))]
        if empty:
            for name in empty:
                try:
                    os.remove(os.path.join(output_dir, name))
                except OSError:
                    pass
                stem = name.rsplit(".", 1)[0]
                # Side files written before the clip was cut, with
                # no video left next to them now: remove the ones
                # this run created (files that were already there
                # from an earlier download are kept).
                for suffix in (".description", ".info.json"):
                    side = stem + suffix
                    if side not in before:
                        try:
                            os.remove(os.path.join(output_dir, side))
                        except OSError:
                            pass
                for other in snapshot_files(output_dir):
                    if other in before:
                        continue
                    if other.startswith(stem + ".") and \
                            other.lower().endswith(
                                THUMBNAIL_EXTS + SUBTITLE_EXTS):
                        try:
                            os.remove(os.path.join(output_dir, other))
                        except OSError:
                            pass
            if playlist and len(empty) < len(new_videos):
                print(f"Note: {len(empty)} playlist video(s) produced "
                      "an empty clip")
                print(f"  (the range {clip_label(clip)} starts after "
                      "those videos end);")
                print("  the rest are saved.")
                empty_clip_partial = True
            else:
                print(f"\nFailed: {url}")
                print(f"  Reason: the clip range {clip_label(clip)} "
                      "produced an empty file —")
                print("  it probably starts after the video ends. "
                      "Check the")
                print("  video's duration with --info, then pick a "
                      "range inside it.")
                return False
    if subtitles or auto_subtitles or embed_subtitles:
        subs = find_new_subtitle_files(before, output_dir, subtitle_lang)
        if embed_subtitles:
            # Say what embedding actually did — silently saving the
            # video without a subtitle track would look like the
            # feature did nothing (or worked, when it did not).
            if skip_log.subtitle_embedded:
                if playlist:
                    print(f"Subtitles embedded into "
                          f"{skip_log.subtitle_embedded} video file(s) "
                          f"('{subtitle_lang}').")
                else:
                    print(f"Subtitles embedded into the video file "
                          f"('{subtitle_lang}').")
                for name in subs:
                    print(f"Subtitle saved: {name}")
                if skip_log.subtitle_no_subs:
                    print(f"Note: {skip_log.subtitle_no_subs} video(s) "
                          f"had no subtitles in '{subtitle_lang}', so "
                          "nothing was embedded in those.")
                if skip_log.subtitle_unsupported \
                        or skip_log.subtitle_bad_format:
                    print("Note: some subtitles could not be embedded "
                          "(see below).")
            elif all_skipped and skip_log.archive_skips \
                    and not too_large and not size_aborts:
                # Too-large skips already explained themselves
                # above; only the already-downloaded case needs
                # this note.
                print("Note: already downloaded, so subtitles were "
                      "not embedded")
                print("  into the existing file. Use --no-skip to "
                      "download it")
                print("  again with embedded subtitles.")
            elif skip_log.subtitle_unsupported:
                print("Note: subtitles cannot be embedded in this "
                      "file type")
                print("  (only mp4/mov/m4a/webm/mkv/mka can hold a "
                      "subtitle track).")
                for name in subs:
                    print(f"Subtitle saved: {name}")
                if not subs:
                    print("  The video was downloaded as-is.")
            elif skip_log.subtitle_bad_format:
                print("Note: this subtitle format cannot be embedded "
                      "in this")
                print("  container (WebM only takes WebVTT "
                      "subtitles), so")
                print("  nothing was embedded.")
                for name in subs:
                    print(f"Subtitle saved: {name}")
            elif subs:
                for name in subs:
                    print(f"Subtitle saved: {name}")
                print("Note: the subtitles were saved as a file but "
                      "not embedded.")
            elif not all_skipped:
                print(f"Note: no subtitles available in "
                      f"'{subtitle_lang}' for this video,")
                print("  so nothing was embedded — the video was "
                      "downloaded as-is.")
        elif subs:
            for name in subs:
                print(f"Subtitle saved: {name}")
        elif not all_skipped:
            print(f"Note: no subtitles available in '{subtitle_lang}' "
                  "for this video.")
        if subtitle_format in ("srt", "vtt") and not all_skipped:
            # The asked-for format is a preference with a fallback
            # (see build_options): when the site does not offer it,
            # say which format actually arrived instead of letting
            # the saved file look like the one that was asked for.
            # Embedded subtitles leave no file behind, so fall back
            # to the logger's record of what was written.
            actual = subs if subs else (
                skip_log.subtitle_files_written
                if embed_subtitles else [])
            mismatched = [name for name in actual
                          if not name.lower().endswith(
                              f".{subtitle_format}")]
            if mismatched:
                got = ", ".join(sorted(
                    {name.rsplit(".", 1)[-1].lower()
                     for name in mismatched}))
                if len(mismatched) == 1 and not playlist:
                    print(f"Note: the site did not provide "
                          f"{subtitle_format} subtitles, so the "
                          f"best")
                    print(f"  available format ({got}) was used "
                          "instead.")
                else:
                    print(f"Note: {len(mismatched)} video(s) had no "
                          f"{subtitle_format}")
                    print(f"  subtitles on the site, so the best "
                          f"available format")
                    print(f"  ({got}) was used for them instead.")
    if thumbnail:
        thumbs = find_new_thumbnail_files(before, output_dir)
        if thumbs:
            for name in thumbs:
                print(f"Thumbnail saved: {name}")
        elif not all_skipped:
            print("Note: no thumbnail available for this video.")
    if sponsorblock and find_new_video_files(before, output_dir):
        # Say what SponsorBlock actually did — silently downloading
        # the uncut file would look like the feature did nothing.
        if skip_log.sponsor_removed:
            print(f"SponsorBlock: removed {skip_log.sponsor_found} "
                  "segment(s) from the file.")
        elif skip_log.sponsor_unsupported:
            print("Note: SponsorBlock only covers YouTube, so this "
                  "video")
            print("  was downloaded as-is (no segments removed).")
        elif skip_log.sponsor_no_match or not skip_log.sponsor_found:
            print("Note: no matching segments in the SponsorBlock "
                  "database")
            print("  for this video — downloaded as-is.")
        else:
            print(f"Note: SponsorBlock found {skip_log.sponsor_found} "
                  "segment(s),")
            print("  but they could not be cut from this file.")

    def report_description():
        """Rename the .description files yt-dlp wrote to .txt and
        say what actually happened: saved, no description, or
        already downloaded so nothing was written again. A helper
        because the empty-clip path below also has to run it (for
        the playlist entries that did produce a clip) before
        returning failure."""
        if not description:
            return
        saved, empty_desc = finalize_description_files(
            before, output_dir)
        for name in saved:
            print(f"Description saved: {name}")
        no_desc = skip_log.description_none + empty_desc
        if no_desc and not all_skipped:
            if playlist or no_desc > 1:
                print(f"Note: {no_desc} video(s) had no "
                      "description, so no")
                print("  .txt file was saved for them.")
            else:
                print("Note: no description available for this "
                      "video, so no")
                print("  .txt file was saved.")
        elif not saved and all_skipped and skip_log.archive_skips \
                and not too_large and not size_aborts:
            # Too-large skips already explained themselves above;
            # only the already-downloaded case needs this note.
            print("Note: already downloaded, so the description "
                  "was not")
            print("  written again. Use --no-skip to download it "
                  "again")
            print("  with the description.")
        elif not saved and skip_log.description_present \
                and not all_skipped:
            print("Note: the description file is already there, "
                  "so it was")
            print("  not written again.")

    def report_info_json():
        """Say what actually happened to the .info.json files:
        saved, already downloaded so nothing was written again,
        or already there. A helper for the same reason as
        report_description: the empty-clip path below also has
        to run it for the playlist entries that did produce a
        clip before returning failure."""
        if not info_json:
            return
        saved = find_new_info_json_files(before, output_dir)
        for name in saved:
            print(f"Metadata saved: {name}")
        if saved:
            return
        if all_skipped and skip_log.archive_skips \
                and not too_large and not size_aborts:
            # Too-large skips already explained themselves above;
            # only the already-downloaded case needs this note.
            print("Note: already downloaded, so the metadata was "
                  "not")
            print("  written again. Use --no-skip to download it "
                  "again")
            print("  with the metadata.")
        elif skip_log.infojson_present and not all_skipped:
            print("Note: the metadata file is already there, so "
                  "it was")
            print("  not written again.")
        elif not all_skipped:
            print("Note: no metadata file was saved for this "
                  "video.")

    report_description()
    report_info_json()
    if empty_clip_partial:
        # Some playlist entries produced an empty clip (noted
        # above); the rest are saved, but the run is not a full
        # success.
        return False
    if playlist:
        videos = find_new_video_files(before, output_dir)
        if videos:
            skipped_notes = []
            if skip_log.archive_skips:
                skipped_notes.append(
                    f"{skip_log.archive_skips} already downloaded")
            if too_large or size_aborts:
                skipped_notes.append(
                    f"{len(too_large) + len(size_aborts)} larger "
                    "than --max-filesize")
            print(f"Playlist: {len(videos)} video(s) downloaded."
                  + (f" ({', '.join(skipped_notes)} — skipped)"
                     if skipped_notes else ""))
            if skip_log.errors:
                # ignoreerrors kept the playlist going past the bad
                # entries, but the run must not claim full success:
                # a playlist where 1 of 2 videos 404'd used to print
                # "Saved!", count 0 failures and exit 0.
                print(f"Note: {skip_log.errors} playlist video(s) "
                      "failed to download; the rest are saved.")
                if retries:
                    print(f"  (Network failures were already "
                          f"retried up to {retries}")
                    print("  time(s) each with --retries.)")
                if format_id:
                    print(f"  (Format ID(s) {format_id} may not exist "
                          "in the failed")
                    print("  entries — check with --info --playlist.)")
                return False
        else:
            if (skip_log.archive_skips or too_large or size_aborts) \
                    and not skip_log.errors:
                # Skipped on purpose (already downloaded, or over
                # --max-filesize) is not a failure.
                reasons = []
                if skip_log.archive_skips:
                    reasons.append("already downloaded")
                if too_large or size_aborts:
                    reasons.append("larger than --max-filesize")
                print("Playlist: every video was "
                      + " or ".join(reasons)
                      + " — skipped.")
                return "skipped"
            if skip_log.archive_skips or too_large or size_aborts:
                print("Note: no new videos from this playlist — some were")
                print("  skipped (already downloaded or larger than")
                print("  --max-filesize), and the rest failed to download.")
            else:
                print("Note: no videos were downloaded from this playlist.")
                if format_id and skip_log.errors:
                    print(f"  Format ID(s) {format_id} may not exist "
                          "in these videos —")
                    print("  check with --info --playlist.")
            return False
    else:
        # yt-dlp silently skips a video whose final file already exists
        # ("has already been downloaded") and reports success, so without
        # this check the script printed "Saved!" even though nothing was
        # downloaded at all. Say so plainly instead.
        if not find_new_video_files(before, output_dir):
            if too_large or size_aborts:
                # Already explained above; skipped on purpose is
                # not a failure.
                return "skipped"
            if skip_log.archive_skips:
                print("Skipped: already downloaded (recorded in "
                      ".downloaded). Nothing was re-downloaded.")
                return "skipped"
            print("Note: no new video file appeared in the folder — this")
            print("  video was probably already downloaded. Nothing was")
            print("  re-downloaded.")
            return True
    print("Saved!")
    return True


def read_url_file(path):
    """Read URLs from a text file: one URL per line, # = comment."""
    urls = []
    try:
        # "utf-8-sig" also strips a UTF-8 byte-order mark, so a list
        # saved by Windows Notepad (which adds one) still works.
        with open(path, encoding="utf-8-sig") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if line not in urls:  # Skip duplicates, keep order.
                    urls.append(line)
    except FileNotFoundError:
        print(f"Error: file not found: {path}")
        sys.exit(1)
    except UnicodeDecodeError:
        # A list saved in another encoding (e.g. Windows-1252) used to
        # crash with a raw traceback here; say so plainly instead.
        print(f"Error: cannot read {path}: it is not a UTF-8 text file.")
        print("  Re-save the file as UTF-8 (in Notepad: Save As → "
              "Encoding: UTF-8) and try again.")
        sys.exit(1)
    except OSError as e:
        print(f"Error: cannot read {path}: {e}")
        sys.exit(1)
    if not urls:
        print(f"Error: no URLs found in {path}")
        sys.exit(1)
    return urls


def collect_urls(args):
    """URLs from --file, the positional URL, or an interactive prompt.
    Returns (urls, None), or (None, exit_code) when there is nothing
    to do (cancelled prompt, empty answer)."""
    if args.file:
        if args.url:
            print("Note: both a URL and --file were given; using the file.")
        return read_url_file(args.file), None
    if args.url is not None:
        # A pasted URL often carries a leading/trailing space; the
        # --file reader and the prompt below already strip theirs,
        # but the positional URL did not — yt-dlp then requested the
        # space as part of the link and reported a misleading 404.
        url = args.url.strip()
        if not url:
            print("Error: the URL is empty. Paste a video URL, or run")
            print("  without arguments to be asked for one.")
            return None, 1
        return [url], None
    # Interactive mode: just paste a URL.
    try:
        pasted = input("Paste a video URL (or Ctrl+C to quit): ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled.")
        return None, 0
    if not pasted:
        print("No URL given. Nothing to do.")
        return None, 1
    return [pasted], None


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
                        help="best (default), 1080p, 720p, or audio "
                             "(MP3 by default, see --audio-format)")
    parser.add_argument("--audio-format", metavar="FORMAT",
                        choices=["mp3", "wav", "opus", "m4a"], default="mp3",
                        help="Audio format for --quality audio: mp3 "
                             "(default), wav (lossless), opus or m4a "
                             "(needs ffmpeg; no effect without "
                             "--quality audio)")
    parser.add_argument("--output", "-o", metavar="FOLDER", default="downloads",
                        help="Output folder (default: downloads)")
    parser.add_argument("--subtitles", action="store_true",
                        help="Also download subtitles (default language: en)")
    parser.add_argument("--subtitle-lang", metavar="LANG", default="en",
                        help="Subtitle language, e.g. en, id, es (default: en)")
    parser.add_argument("--auto-subtitles", action="store_true",
                        help="Also accept auto-generated subtitles when no "
                             "manual subtitles exist")
    parser.add_argument("--subtitle-format", metavar="FORMAT",
                        help="Subtitle file format: srt, vtt, or best "
                             "(whatever format the site rates highest). "
                             "Without it, srt is preferred for a "
                             "separate file and vtt when embedding. "
                             "If the site does not offer the format "
                             "asked for, the best available format is "
                             "used instead and the script says so. "
                             "Only takes effect with --subtitles, "
                             "--auto-subtitles or --embed-subtitles")
    parser.add_argument("--thumbnail", action="store_true",
                        help="Also download the video's thumbnail image "
                             "(saved next to the video)")
    parser.add_argument("--description", action="store_true",
                        help="Also save the video's description as a "
                             ".txt file next to the video (videos "
                             "without a description get no file)")
    parser.add_argument("--info-json", action="store_true",
                        help="Also save the video's full metadata "
                             "as a .info.json file next to the "
                             "video (raw metadata from the site, "
                             "format list included; an "
                             "already-downloaded video's metadata "
                             "is not written again — use --no-skip "
                             "for that)")
    parser.add_argument("--embed-metadata", action="store_true",
                        help="Embed title/uploader/date into the "
                             "downloaded file (needs ffmpeg); with "
                             "--thumbnail the thumbnail is embedded "
                             "as cover art too")
    parser.add_argument("--embed-subtitles", action="store_true",
                        help="Embed the subtitles into the video "
                             "file as a subtitle track (needs "
                             "ffmpeg; language from --subtitle-lang, "
                             "--auto-subtitles also accepts "
                             "auto-generated ones; add --subtitles "
                             "to keep the separate subtitle file "
                             "too)")
    parser.add_argument("--playlist", action="store_true",
                        help="Download all videos from a playlist URL "
                             "instead of just the first one")
    parser.add_argument("--playlist-items", metavar="ITEMS",
                        help="Which playlist entries to download, e.g. "
                             "1-3 or 1,3,5 (needs --playlist)")
    parser.add_argument("--container", metavar="FORMAT",
                        choices=["mp4", "mkv", "webm"],
                        help="Save the video in this container: mp4, mkv, "
                             "or webm (re-muxed with ffmpeg, no re-encode; "
                             "needs ffmpeg; no effect with --quality audio)")
    parser.add_argument("--no-resume", action="store_true",
                        help="Start from scratch: delete any partial (.part) "
                             "file and re-download instead of resuming it "
                             "(by default an interrupted download resumes "
                             "where it stopped)")
    parser.add_argument("--limit-rate", metavar="RATE",
                        help="Cap the download speed, e.g. 500K, 1M, 2.5M "
                             "or a plain byte count like 1000000 "
                             "(K / M / G are 1024-based)")
    parser.add_argument("--max-filesize", metavar="SIZE",
                        help="Skip videos larger than this size, e.g. "
                             "500K, 100M, 2.5M or a plain byte count "
                             "like 1000000 (K / M / G are 1024-based). "
                             "The selected format's size is checked "
                             "before downloading; in a playlist or "
                             "batch each video is checked on its own")
    parser.add_argument("--retries", metavar="N",
                        help="Retry a download that fails with a "
                             "network error up to N more times "
                             "(the same count applies to stream "
                             "fragments, e.g. HLS/DASH pieces; "
                             "0 turns retrying off). Without it, "
                             "yt-dlp's own default retry behaviour "
                             "applies. Private videos, 404s and "
                             "sign-in walls are not fixed by "
                             "retrying")
    parser.add_argument("--concurrent-fragments", metavar="N",
                        help="Download up to N stream fragments "
                             "(HLS/DASH pieces) at the same time "
                             "instead of one after another, e.g. "
                             "--concurrent-fragments 4. Only helps "
                             "fragmented streams; a plain MP4 file "
                             "is unaffected. Without it, yt-dlp's "
                             "own default applies")
    parser.add_argument("--sleep-interval", metavar="SECONDS",
                        help="Wait SECONDS before each download, "
                             "e.g. --sleep-interval 5 (decimals "
                             "allowed, 0 means no wait). Spaces "
                             "out a playlist or batch so a site "
                             "is less likely to rate-limit it; "
                             "the wait is before every download, "
                             "including the first video, so it "
                             "slows the total time")
    parser.add_argument("--output-template", metavar="TEMPLATE",
                        help="Custom filename template, e.g. "
                             "'%%(uploader)s - %%(title)s' or "
                             "'%%(upload_date)s %%(title)s'. Fields: title, "
                             "id, uploader, channel, upload_date, duration "
                             "and more (see README.md). The extension is "
                             "added automatically; default: "
                             "'%%(title)s [%%(id)s]'")
    parser.add_argument("--no-skip", action="store_true",
                        help="Download again even if the video is already "
                             "recorded in .downloaded (by default such "
                             "videos are skipped)")
    parser.add_argument("--format-id", metavar="FORMAT_ID",
                        help="Download exact format(s) by ID from "
                             "--info, e.g. 137+140 (video+audio, "
                             "merged with ffmpeg), 18, or 137+140/18 "
                             "(fallback). Overrides --quality; the "
                             "IDs are checked against the video "
                             "before downloading")
    parser.add_argument("--clip", metavar="START-END",
                        help="Download only part of the video, e.g. "
                             "0:10-0:20, 10-20 or 1:02:03-1:02:30 "
                             "(-0:20 = from the start, 0:10- = to "
                             "the end; needs ffmpeg)")
    parser.add_argument("--sponsorblock", action="store_true",
                        help="Remove sponsor/intro/outro/self-promo/"
                             "interaction segments from YouTube "
                             "videos using the SponsorBlock database "
                             "(needs ffmpeg; other sites download "
                             "as-is)")
    parser.add_argument("--sponsorblock-categories", metavar="CATS",
                        help="SponsorBlock categories to remove, "
                             "comma-separated, e.g. sponsor,intro,"
                             "outro,preview,filler,hook,"
                             "music_offtopic, or all / all,-preview "
                             "(implies --sponsorblock)")
    parser.add_argument("--info", action="store_true",
                        help="Show video info without downloading: title, "
                             "uploader, duration, upload date and the "
                             "available formats (works with a URL, "
                             "--file and --playlist)")
    parser.add_argument("--check-update", action="store_true",
                        help="Check whether a newer yt-dlp is available "
                             "on PyPI, then exit (downloads nothing)")
    parser.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    args = parser.parse_args(argv)

    # "~" in a path means the user's home folder; expand it so --output ~/
    # and --file ~/... work instead of creating a literal "~" folder or
    # failing with "file not found".
    # Surrounding spaces in a pasted path are copy-paste accidents,
    # the same as in a pasted URL: --output " downloads " used to
    # create a folder literally named " downloads " and save there,
    # where nobody would find the files.
    args.output = os.path.expanduser(args.output.strip())
    args.subtitle_lang = args.subtitle_lang.strip()
    if args.file is not None:
        args.file = os.path.expanduser(args.file.strip())

    if args.check_update:
        if args.url or args.file or args.info:
            print("Note: --check-update only checks for a yt-dlp update; "
                  "nothing will be downloaded.")
        return check_update()

    if yt_dlp is None:
        # Friendly error instead of a traceback (checked here, after
        # argparse, so --help / --version / --check-update still work
        # on a machine without yt-dlp).
        print("Error: yt-dlp is not installed.")
        print("Install it first:")
        print("    pip install yt-dlp")
        print("Or see README.md for the full install steps.")
        return 1

    if args.file is not None and not args.file:
        # An empty --file used to fail with a bare "file not
        # found: " that named no file at all.
        print("Error: --file is empty. Give the path of a text file "
              "with")
        print("  one URL per line, e.g. --file urls.txt.")
        return 1

    if not args.info and args.subtitle_lang != "en" \
            and not args.subtitles and not args.auto_subtitles \
            and not args.embed_subtitles:
        print("Note: --subtitle-lang only takes effect with --subtitles, "
              "--auto-subtitles or --embed-subtitles.")

    if args.playlist_items is not None and not args.playlist:
        print("Note: --playlist-items only takes effect with --playlist.")
    if args.playlist_items is not None and args.playlist:
        # Strict check: comma-separated items, each "N" or "N-M" with
        # 1 <= N <= M. The old loose check (any digits, commas and dashes)
        # let values like "1--3", "," or "5-2" through, and yt-dlp then
        # failed on them with a confusing raw error.
        ok_items = True
        for part in args.playlist_items.split(","):
            part = part.strip()
            if re.fullmatch(r"\d+", part):
                if int(part) < 1:
                    ok_items = False
            elif re.fullmatch(r"(\d+)-(\d+)", part):
                start, end = (int(x) for x in part.split("-"))
                if start < 1 or end < start:
                    ok_items = False
            else:
                ok_items = False
        if not ok_items:
            print("Error: --playlist-items must look like 1-3 or 1,3,5")
            print("  (each item is a number, or a range like 2-4 where the")
            print("  first number is not bigger than the second).")
            return 1

    if args.info:
        # --info downloads nothing: no output folder is created, no
        # ffmpeg is needed, and download-only options are ignored
        # (named in one note instead of failing or silently applying).
        ignored = []
        if args.quality != "best":
            ignored.append("--quality")
        if args.audio_format != "mp3":
            ignored.append("--audio-format")
        if args.output != "downloads":
            ignored.append("--output")
        if args.subtitles or args.auto_subtitles \
                or args.subtitle_lang != "en":
            ignored.append("--subtitles")
        if args.thumbnail:
            ignored.append("--thumbnail")
        if args.description:
            ignored.append("--description")
        if args.info_json:
            ignored.append("--info-json")
        if args.embed_metadata:
            ignored.append("--embed-metadata")
        if args.embed_subtitles:
            ignored.append("--embed-subtitles")
        if args.subtitle_format is not None:
            ignored.append("--subtitle-format")
        if args.container:
            ignored.append("--container")
        if args.no_resume:
            ignored.append("--no-resume")
        if args.limit_rate is not None:
            ignored.append("--limit-rate")
        if args.max_filesize is not None:
            ignored.append("--max-filesize")
        if args.retries is not None:
            ignored.append("--retries")
        if args.concurrent_fragments is not None:
            ignored.append("--concurrent-fragments")
        if args.sleep_interval is not None:
            ignored.append("--sleep-interval")
        if args.output_template is not None:
            ignored.append("--output-template")
        if args.no_skip:
            ignored.append("--no-skip")
        if args.format_id:
            ignored.append("--format-id")
        if args.clip:
            ignored.append("--clip")
        if args.sponsorblock or args.sponsorblock_categories is not None:
            ignored.append("--sponsorblock")
        if ignored:
            print("Note: --info only shows information; nothing will be "
                  f"downloaded, so {', '.join(ignored)} "
                  f"{'has' if len(ignored) == 1 else 'have'} no effect.")
        urls, exit_code = collect_urls(args)
        if urls is None:
            return exit_code
        print(f"\n{len(urls)} video(s) to look up.")
        ok, failed, cancelled = 0, [], False
        try:
            for url in urls:
                if show_info(url, args.playlist, args.playlist_items):
                    ok += 1
                else:
                    failed.append(url)
        except KeyboardInterrupt:
            cancelled = True
        if cancelled:
            print("\nStopped by user.")
        print(f"\nFinished: {ok} shown, {len(failed)} failed.")
        if failed:
            print("Failed URLs:")
            for url in failed:
                print(f"  - {url}")
            return 1
        if cancelled:
            return 130
        return 0

    format_id = None
    format_groups = None
    if args.format_id is not None:
        format_groups, format_error = parse_format_id(args.format_id)
        if format_error:
            print(f"Error: --format-id {format_error}")
            return 1
        format_id = "/".join("+".join(ids) for ids in format_groups)
        if args.quality != "best":
            print(f"Note: --format-id {format_id} overrides "
                  f"--quality {args.quality};")
            print("  the chosen format is saved as the site provides "
                  "it"
                  + (" (no audio extraction)."
                     if args.quality == "audio" else "."))
    clip = None
    if args.clip is not None:
        clip, clip_error = parse_clip(args.clip)
        if clip_error:
            print(f"Error: --clip {clip_error}")
            return 1
    if not args.subtitle_lang:
        print("Error: --subtitle-lang is empty. Give a language code,")
        print("  e.g. --subtitle-lang en or --subtitle-lang id.")
        return 1
    subtitle_format = None
    if args.subtitle_format is not None:
        subtitle_format = parse_subtitle_format(args.subtitle_format)
        if subtitle_format is None:
            print("Error: --subtitle-format must be srt, vtt or best,")
            print("  e.g. --subtitle-format vtt. (best takes whatever")
            print("  subtitle format the site rates highest; without")
            print("  the option, srt is preferred for a separate file")
            print("  and vtt when embedding.)")
            return 1
        if not args.subtitles and not args.auto_subtitles \
                and not args.embed_subtitles:
            print("Note: --subtitle-format only takes effect with "
                  "--subtitles,")
            print("  --auto-subtitles or --embed-subtitles, so it "
                  "will be")
            print("  ignored for this download.")
            subtitle_format = None
    sponsorblock = None
    if args.sponsorblock_categories is not None:
        sponsorblock, sponsor_error = parse_sponsorblock_categories(
            args.sponsorblock_categories)
        if sponsor_error:
            print(f"Error: --sponsorblock-categories {sponsor_error}")
            return 1
    elif args.sponsorblock:
        sponsorblock = list(SPONSORBLOCK_DEFAULT)
    if sponsorblock and clip:
        print("Error: --sponsorblock and --clip both cut the video,")
        print("  and the SponsorBlock segment times would no longer")
        print("  line up with the clip. Use one of them, not both.")
        return 1
    if sponsorblock and not shutil.which("ffmpeg"):
        print("Error: --sponsorblock needs ffmpeg (for cutting the")
        print("segments out), but ffmpeg was not found.")
        print("Install ffmpeg first (see README.md), or download "
              "without --sponsorblock.")
        return 1
    if args.container and args.quality == "audio" and not format_id:
        print("Note: --container has no effect with --quality audio "
              f"(audio is saved as {args.audio_format.upper()}).")
    if args.audio_format != "mp3" \
            and (args.quality != "audio" or format_id):
        print("Note: --audio-format only takes effect with "
              "--quality audio"
              + (" without --format-id." if format_id else "."))
    rate_limit = None
    if args.limit_rate is not None:
        rate_limit = parse_rate_limit(args.limit_rate)
        if rate_limit is None:
            print("Error: --limit-rate must look like 500K, 1M or 1000000")
            print("  (a number, optionally with K, M or G — e.g. 500K means")
            print("  500 kilobytes per second).")
            return 1
    max_filesize = None
    if args.max_filesize is not None:
        max_filesize = parse_max_filesize(args.max_filesize)
        if max_filesize is None:
            print("Error: --max-filesize must look like 500K, 100M or "
                  "1000000")
            print("  (a number, optionally with K, M or G — e.g. 100M "
                  "means")
            print("  100 megabytes; videos larger than that are "
                  "skipped).")
            return 1
    retries = None
    if args.retries is not None:
        retries = parse_retries(args.retries)
        if retries is None:
            print("Error: --retries must be a whole number of extra "
                  "attempts,")
            print("  e.g. --retries 3 to retry a network failure up "
                  "to 3 more")
            print("  times, or --retries 0 to turn retrying off.")
            return 1
    concurrent_fragments = None
    if args.concurrent_fragments is not None:
        concurrent_fragments = parse_concurrent_fragments(
            args.concurrent_fragments)
        if concurrent_fragments is None:
            print("Error: --concurrent-fragments must be a whole "
                  "number of")
            print("  fragments to download at once, at least 1, "
                  "e.g.")
            print("  --concurrent-fragments 4. (It only helps "
                  "HLS/DASH streams;")
            print("  a plain file download is unaffected.)")
            return 1
    sleep_interval = None
    if args.sleep_interval is not None:
        sleep_interval = parse_sleep_interval(args.sleep_interval)
        if sleep_interval is None:
            print("Error: --sleep-interval must be a number of "
                  "seconds")
            print("  to wait before each download, 0 or more, "
                  "e.g.")
            print("  --sleep-interval 5 or --sleep-interval 2.5 "
                  "(0 means")
            print("  no wait).")
            return 1
    if args.output_template is not None:
        template_error = validate_output_template(args.output_template)
        if template_error:
            print(f"Error: --output-template {template_error}")
            return 1
    if args.container and not shutil.which("ffmpeg"):
        print("Error: --container needs ffmpeg (for re-muxing), but ffmpeg "
              "was not found.")
        print("Install ffmpeg first (see README.md), or download without "
              "--container.")
        return 1

    if args.quality == "audio" and not format_id \
            and not shutil.which("ffmpeg"):
        print("Error: --quality audio needs ffmpeg, but ffmpeg was not found.")
        print("Install ffmpeg first (see README.md), or use --quality best / 1080p.")
        return 1

    if clip and not shutil.which("ffmpeg"):
        print("Error: --clip needs ffmpeg (for cutting the video), "
              "but ffmpeg was not found.")
        print("Install ffmpeg first (see README.md), or download "
              "without --clip.")
        return 1

    if args.embed_metadata and args.thumbnail:
        # Cover art only fits some containers; refuse the combinations
        # yt-dlp would fail on after downloading the whole file.
        # --container has no effect with --quality audio (unless
        # --format-id picks the format), so an ignored webm there
        # must not refuse an MP3 that holds cover art fine — it
        # used to, right after printing that --container has no
        # effect.
        if args.container == "webm" \
                and (args.quality != "audio" or format_id):
            print("Error: WebM cannot hold embedded cover art, so")
            print("  --embed-metadata --thumbnail does not work with")
            print("  --container webm. Use --container mkv (or mp4),")
            print("  or drop --thumbnail to embed metadata only.")
            return 1
        if args.quality == "audio" and not format_id \
                and args.audio_format == "wav":
            print("Error: WAV cannot hold embedded cover art, so")
            print("  --embed-metadata --thumbnail does not work with")
            print("  --audio-format wav. Use mp3, opus or m4a, or")
            print("  drop --thumbnail to embed metadata only.")
            return 1
    if args.embed_metadata and not shutil.which("ffmpeg"):
        print("Error: --embed-metadata needs ffmpeg (for writing the")
        print("metadata into the file), but ffmpeg was not found.")
        print("Install ffmpeg first (see README.md), or download "
              "without --embed-metadata.")
        return 1
    if args.embed_subtitles and clip:
        # The subtitle timings belong to the full video; embedded
        # into a clip they would play at the wrong moments (yt-dlp
        # does not shift them — verified: a 10-18s clip kept cues
        # starting at 1.2s). Refuse instead of silently embedding
        # wrongly-timed subtitles.
        print("Error: --embed-subtitles cannot be combined with "
              "--clip:")
        print("  the subtitle timings belong to the full video, so "
              "they")
        print("  would play at the wrong moments in the clip. "
              "Download")
        print("  the full video with --embed-subtitles, or the clip "
              "without it.")
        return 1
    if args.embed_subtitles and args.quality == "audio" \
            and not format_id and args.audio_format != "m4a":
        # Only mp4/mov/m4a/webm/mkv/mka can hold a subtitle track;
        # of the audio formats that leaves m4a. Refuse up front
        # instead of downloading and then silently not embedding.
        print(f"Error: {args.audio_format.upper()} cannot hold an "
              "embedded subtitle")
        print("  track, so --embed-subtitles does not work with "
              f"--audio-format {args.audio_format}.")
        print("  Use --audio-format m4a, download the video "
              "instead, or")
        print("  use --subtitles for a separate subtitle file.")
        return 1
    if args.embed_subtitles and not shutil.which("ffmpeg"):
        print("Error: --embed-subtitles needs ffmpeg (for writing "
              "the")
        print("subtitle track into the file), but ffmpeg was not "
              "found.")
        print("Install ffmpeg first (see README.md), or download "
              "without --embed-subtitles.")
        return 1
    if format_id and "+" in format_id and not shutil.which("ffmpeg"):
        print(f"Error: --format-id {format_id} merges separate video "
              "and audio")
        print("formats, which needs ffmpeg, but ffmpeg was not found.")
        print("Install ffmpeg first (see README.md), or pick a single "
              "format ID.")
        return 1

    if not args.output:
        # An empty --output used to get as far as creating the
        # folder and fail there with a bare OS error naming no
        # folder; --output " " silently saved into a folder named
        # " " (the strip above turns that into empty, caught here).
        print("Error: --output is empty. Give a folder name, e.g. "
              "--output")
        print("  downloads, or leave --output out to use the "
              "default folder.")
        return 1

    # Collect the URLs before creating the output folder: an empty
    # URL or a missing --file used to leave an empty downloads/
    # folder behind even though nothing was ever downloaded.
    urls, exit_code = collect_urls(args)
    if urls is None:
        return exit_code

    try:
        os.makedirs(args.output, exist_ok=True)
    except OSError as e:
        # An existing *file* with that name used to crash with a raw
        # traceback (FileExistsError from makedirs).
        print(f"Error: cannot use output folder {args.output}: {e.strerror or e}")
        print("  Pick a different folder with --output.")
        return 1

    print(f"\n{len(urls)} video(s) to download.")

    ok, skipped, failed = 0, 0, []
    cancelled = False
    try:
        for url in urls:
            result = download_one(url, args.quality, args.output,
                                  args.subtitles, args.subtitle_lang,
                                  args.auto_subtitles, args.thumbnail,
                                  args.playlist, args.playlist_items,
                                  args.container,
                                  resume=not args.no_resume,
                                  rate_limit=rate_limit,
                                  output_template=args.output_template,
                                  audio_format=args.audio_format,
                                  skip_downloaded=not args.no_skip,
                                  format_id=format_id,
                                  format_groups=format_groups,
                                  clip=clip,
                                  embed_metadata=args.embed_metadata,
                                  sponsorblock=sponsorblock,
                                  embed_subtitles=args.embed_subtitles,
                                  max_filesize=max_filesize,
                                  description=args.description,
                                  info_json=args.info_json,
                                  retries=retries,
                                  concurrent_fragments=concurrent_fragments,
                                  sleep_interval=sleep_interval,
                                  subtitle_format=subtitle_format)
            if result is True:
                ok += 1
            elif result == "skipped":
                skipped += 1
            else:
                failed.append(url)
    except KeyboardInterrupt:
        # download_one already printed "Cancelled."; stop the batch here
        # instead of moving on to the next URL, and still show the summary.
        cancelled = True

    if cancelled:
        print("\nStopped by user.")
    print(f"\nFinished: {ok} succeeded, {skipped} skipped, "
          f"{len(failed)} failed.")
    if skipped:
        print("Skipped videos were already downloaded (see .downloaded "
              "in the")
        print("  output folder; use --no-skip to download them again)"
              + (" or larger" if max_filesize else ""))
        if max_filesize:
            print("  than --max-filesize (raise the limit to download "
                  "them).")
    if failed:
        print("Failed URLs:")
        for url in failed:
            print(f"  - {url}")
        return 1
    if cancelled:
        return 130
    print(f"Files are in: {os.path.abspath(args.output)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
