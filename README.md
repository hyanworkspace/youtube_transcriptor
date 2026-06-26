# YouTube Transcript

Fetch existing YouTube captions and render clean Markdown transcripts.

This is a small Python CLI around `youtube-transcript-api`. It does not download audio, run speech recognition, or translate captions. It only works when YouTube has captions available for the requested language.

## Features

- Accepts normal YouTube URLs and extracts the video ID automatically.
- Fetches English captions by default.
- Supports Chinese captions with `--languages cn` when the video provides them.
- Renders readable Markdown without timestamps.
- Supports batch processing from a quoted input file.
- Keeps generated transcripts outside version control by default.

## Requirements

- Python 3.10+
- `youtube-transcript-api`

Install the dependency:

```bash
python -m pip install youtube-transcript-api
```

## Usage

Default language is English:

```bash
python -m youtube_transcript_tool "https://www.youtube.com/watch?v=VIDEO_ID" "Video Title"
```

Fetch Chinese captions when they exist:

```bash
python -m youtube_transcript_tool "https://www.youtube.com/watch?v=VIDEO_ID" "Video Title" --languages cn
```

Batch process videos listed in `to_transcribe.txt`:

```bash
python -m youtube_transcript_tool --batch to_transcribe.txt
```

Batch process Chinese captions:

```bash
python -m youtube_transcript_tool --batch to_transcribe.txt --languages cn
```

Each non-empty line should use this format:

```text
"URL" "VIDEO_TITLE"
```

Quotes are required so titles can contain spaces unambiguously.

The transcript is written to:

```text
transcription/<video_title_with_underscores>.md
```

## Package Layout

```text
youtube_transcript_tool/
├── __main__.py   # enables python -m youtube_transcript_tool
├── cli.py        # command-line interface and batch orchestration
├── batch.py      # quoted batch file parsing
├── video_id.py   # YouTube URL to video ID extraction
├── fetch.py      # youtube-transcript-api integration and retries
├── clean.py      # caption cleanup and paragraph building
├── render.py     # Markdown rendering
├── paths.py      # output path and filename handling
└── models.py     # small internal data model
```

Tests are in `tests/`.

## Validation

Run the offline tests:

```bash
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests
```

## Limitations

- Videos without captions in the requested language cannot be transcribed.
- YouTube/network errors may occur. Single-video mode reports the failure; batch mode reports the failed item and continues with the remaining videos.
- The generated `transcription/` directory, local batch input, and secrets are intentionally ignored by git.
