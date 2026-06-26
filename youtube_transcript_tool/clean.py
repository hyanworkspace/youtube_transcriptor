from __future__ import annotations

import html
import re

from .models import TranscriptSegment


TAG_RE = re.compile(r"<[^>]+>")
SPACE_RE = re.compile(r"\s+")
SENTENCE_END_RE = re.compile(r"([.!?])\s+")


def clean_segment_text(text: str) -> str:
    text = html.unescape(text)
    text = TAG_RE.sub(" ", text)
    text = text.replace("\u200b", "")
    return SPACE_RE.sub(" ", text).strip()


def build_paragraphs(segments: list[TranscriptSegment], target_length: int = 750) -> list[str]:
    text = " ".join(filter(None, (clean_segment_text(segment.text) for segment in segments)))
    text = SPACE_RE.sub(" ", text).strip()
    if not text:
        return []

    sentences = _split_sentences(text)
    paragraphs: list[str] = []
    current: list[str] = []
    current_length = 0

    for sentence in sentences:
        sentence_length = len(sentence)
        if current and current_length + sentence_length + 1 > target_length:
            paragraphs.append(" ".join(current))
            current = [sentence]
            current_length = sentence_length
        else:
            current.append(sentence)
            current_length += sentence_length + 1

    if current:
        paragraphs.append(" ".join(current))

    return paragraphs


def _split_sentences(text: str) -> list[str]:
    pieces = SENTENCE_END_RE.sub(r"\1\n", text).splitlines()
    return [piece.strip() for piece in pieces if piece.strip()]
