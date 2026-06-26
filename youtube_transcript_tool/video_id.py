from __future__ import annotations

import re
from urllib.parse import parse_qs, urlparse


VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")


class VideoIdError(ValueError):
    """Raised when a YouTube video id cannot be extracted."""


def extract_video_id(url: str) -> str:
    parsed = urlparse(url.strip())
    host = parsed.netloc.lower()
    path_parts = [part for part in parsed.path.split("/") if part]

    if not parsed.scheme or not host:
        raise VideoIdError("Expected a YouTube URL.")

    if host in {"youtu.be", "www.youtu.be"}:
        if path_parts:
            return _validate_video_id(path_parts[0])
        raise VideoIdError("Could not find a video id in the youtu.be URL.")

    if host.endswith("youtube.com") or host.endswith("youtube-nocookie.com"):
        if parsed.path == "/watch":
            values = parse_qs(parsed.query).get("v", [])
            if values:
                return _validate_video_id(values[0])

        if path_parts and path_parts[0] in {"shorts", "embed", "live"} and len(path_parts) > 1:
            return _validate_video_id(path_parts[1])

    raise VideoIdError("Could not extract a YouTube video id from the URL.")


def _validate_video_id(video_id: str) -> str:
    if VIDEO_ID_RE.match(video_id):
        return video_id
    raise VideoIdError(f"Invalid YouTube video id: {video_id!r}")
