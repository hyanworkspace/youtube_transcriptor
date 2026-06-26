from __future__ import annotations

import argparse
import sys
from pathlib import Path

from requests.exceptions import RequestException
from youtube_transcript_api import (
    CouldNotRetrieveTranscript,
    NoTranscriptFound,
    TranscriptsDisabled,
    VideoUnavailable,
)

from .batch import read_batch_file
from .clean import build_paragraphs
from .fetch import fetch_transcript
from .paths import TRANSCRIPTION_DIR, transcript_path
from .render import render_markdown
from .video_id import VideoIdError, extract_video_id


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m youtube_transcript_tool",
        description="Fetch YouTube captions and write a clean Markdown transcript.",
    )
    parser.add_argument("url", metavar="URL", nargs="?", help="YouTube video URL.")
    parser.add_argument("video_title", metavar="VIDEO_TITLE", nargs="?", help="Title to use in the Markdown file.")
    parser.add_argument(
        "--batch",
        metavar="PATH",
        help="Read lines formatted as 'URL VIDEO_TITLE' and process them in order.",
    )
    parser.add_argument(
        "--languages",
        choices=["en", "cn"],
        default="en",
        help="Caption language to fetch. Use 'cn' for Chinese captions. Default: en.",
    )
    args = parser.parse_args(argv)

    if args.batch:
        return _run_batch(Path(args.batch), args.languages)

    if not args.url or not args.video_title:
        parser.error("URL and VIDEO_TITLE are required unless --batch is used.")

    return _run_one(args.url, args.video_title, args.languages)


def _run_batch(path: Path, language: str) -> int:
    try:
        entries = read_batch_file(path)
    except OSError as exc:
        print(f"Could not read batch file: {exc}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if not entries:
        print(f"No entries found in {path}.", file=sys.stderr)
        return 1

    failures = 0
    for entry in entries:
        print(f"[{entry.line_number}] {entry.title}")
        status = _run_one(entry.url, entry.title, language)
        if status != 0:
            failures += 1

    if failures:
        print(f"Batch finished with {failures} failure(s).", file=sys.stderr)
        return 1

    return 0


def _run_one(url: str, video_title: str, language: str) -> int:
    try:
        output_path = fetch_and_write(url, video_title, language)
        print(output_path)
        return 0
    except TranscriptError as exc:
        print(str(exc), file=sys.stderr)

    return 1


def fetch_and_write(url: str, video_title: str, language: str) -> Path:
    try:
        video_id = extract_video_id(url)
        segments, resolved_language = fetch_transcript(video_id, language)
    except VideoIdError as exc:
        raise TranscriptError(f"Invalid URL: {exc}") from exc
    except (NoTranscriptFound, TranscriptsDisabled) as exc:
        raise TranscriptError("No transcript was found for the requested language.") from exc
    except VideoUnavailable as exc:
        raise TranscriptError("The YouTube video is unavailable.") from exc
    except CouldNotRetrieveTranscript as exc:
        raise TranscriptError(f"Could not retrieve the transcript: {exc}") from exc
    except RequestException as exc:
        raise TranscriptError(f"Network error while retrieving the transcript: {exc}") from exc
    except ValueError as exc:
        raise TranscriptError(str(exc)) from exc

    paragraphs = build_paragraphs(segments)
    if not paragraphs:
        raise TranscriptError("No transcript text was returned for this video.")

    output_path = transcript_path(video_title)
    TRANSCRIPTION_DIR.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        render_markdown(video_title, url, resolved_language, paragraphs),
        encoding="utf-8",
    )
    return output_path


class TranscriptError(Exception):
    pass


if __name__ == "__main__":
    raise SystemExit(main())
