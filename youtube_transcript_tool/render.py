from __future__ import annotations


def render_markdown(title: str, source_url: str, language: str, paragraphs: list[str]) -> str:
    lines = [
        f"# {title}",
        "",
        f"Source: {source_url}",
        f"Language: {language}",
        "",
        "## Transcript",
        "",
    ]

    lines.extend(_paragraph_lines(paragraphs))
    return "\n".join(lines).rstrip() + "\n"


def _paragraph_lines(paragraphs: list[str]) -> list[str]:
    lines: list[str] = []
    for paragraph in paragraphs:
        lines.append(paragraph)
        lines.append("")
    return lines
