from __future__ import annotations

import shlex
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class BatchEntry:
    line_number: int
    url: str
    title: str


def read_batch_file(path: Path) -> list[BatchEntry]:
    entries: list[BatchEntry] = []
    for line_number, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        try:
            parts = shlex.split(line)
        except ValueError as exc:
            raise ValueError(f"{path}:{line_number}: could not parse quoted URL and title: {exc}.") from exc

        if len(parts) != 2:
            raise ValueError(f'{path}:{line_number}: expected \'"URL" "VIDEO_TITLE"\'.')

        entries.append(BatchEntry(line_number=line_number, url=parts[0], title=parts[1]))

    return entries
