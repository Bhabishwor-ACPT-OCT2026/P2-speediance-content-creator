from __future__ import annotations

import re
from html import unescape
from pathlib import Path

import markdown


def load_markdown_file(path: Path | str) -> dict[str, str]:
    """Read a UTF-8 Markdown file and return clean plain-text content."""
    file_path = Path(path)
    if not file_path.exists() or not file_path.is_file():
        raise FileNotFoundError(f"Markdown file not found: {file_path}")

    raw_text = file_path.read_text(encoding="utf-8")
    html = markdown.markdown(raw_text, extensions=["extra", "sane_lists"])
    plain_text = re.sub(r"<[^>]+>", " ", html)
    plain_text = unescape(plain_text)

    cleaned_lines = [
        re.sub(r"[ \t]+", " ", line).strip()
        for line in plain_text.splitlines()
    ]
    compact_text = "\n".join(line for line in cleaned_lines if line)
    compact_text = re.sub(r"\n{3,}", "\n\n", compact_text).strip()

    return {
        "filename": file_path.name,
        "content": compact_text,
    }