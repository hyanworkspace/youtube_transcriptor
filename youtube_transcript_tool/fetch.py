from __future__ import annotations

import time
from typing import Iterable

from requests.exceptions import RequestException
from youtube_transcript_api import YouTubeTranscriptApi

from .models import TranscriptSegment


LANGUAGE_MAP = {
    "en": ["en"],
    "cn": ["zh-Hans", "zh-CN", "zh", "zh-Hant"],
}


def language_codes(language: str) -> list[str]:
    try:
        return LANGUAGE_MAP[language]
    except KeyError as exc:
        supported = ", ".join(sorted(LANGUAGE_MAP))
        raise ValueError(f"Unsupported language {language!r}. Supported values: {supported}.") from exc


def fetch_transcript(
    video_id: str,
    language: str,
    attempts: int = 3,
    retry_delay_seconds: float = 2.0,
) -> tuple[list[TranscriptSegment], str]:
    requested_languages = language_codes(language)
    fetched = _fetch_with_retries(video_id, requested_languages, attempts, retry_delay_seconds)
    segments = [
        TranscriptSegment(text=snippet.text, start=snippet.start, duration=snippet.duration)
        for snippet in fetched
    ]
    return segments, getattr(fetched, "language_code", language)


def _fetch_with_retries(
    video_id: str,
    requested_languages: list[str],
    attempts: int,
    retry_delay_seconds: float,
):
    api = YouTubeTranscriptApi()
    for attempt in range(1, attempts + 1):
        try:
            return api.fetch(video_id, languages=requested_languages)
        except RequestException:
            if attempt == attempts:
                raise
            time.sleep(retry_delay_seconds * attempt)

    raise RuntimeError("unreachable")


def normalize_segments(items: Iterable[dict[str, object]]) -> list[TranscriptSegment]:
    return [
        TranscriptSegment(
            text=str(item.get("text", "")),
            start=_optional_float(item.get("start")),
            duration=_optional_float(item.get("duration")),
        )
        for item in items
    ]


def _optional_float(value: object) -> float | None:
    if value is None:
        return None
    return float(value)
