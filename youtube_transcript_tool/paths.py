from __future__ import annotations

import re
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TRANSCRIPTION_DIR = PROJECT_ROOT / "transcription"

_INVALID_FILENAME_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
_WHITESPACE = re.compile(r"\s+")


def safe_filename(title: str) -> str:
    cleaned = _INVALID_FILENAME_CHARS.sub(" ", title).strip()
    cleaned = _WHITESPACE.sub("_", cleaned)
    cleaned = cleaned.rstrip("._")
    if not cleaned:
        raise ValueError("VIDEO_TITLE must contain at least one filename-safe character.")
    return cleaned


def transcript_path(title: str) -> Path:
    return TRANSCRIPTION_DIR / f"{safe_filename(title)}.md"
