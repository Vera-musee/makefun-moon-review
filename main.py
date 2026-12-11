"""One Line: The Moon's Review of Earth.

Writes one line (max 140 characters) to <output_dir>/entry.txt.
Standard library only, deterministic.
"""

import os
from pathlib import Path

LINE = (
    "Four billion years watching: you invented tides of light, then "
    "stared back — five stars, would pull your oceans again."
)
LIMIT = 140


def build_line() -> str:
    """Return the line, rejecting accidental double spaces."""
    text = LINE.strip()
    if "  " in text:
        raise ValueError("line contains a double space")
    return text


def main() -> None:
    text = build_line()
    if not text or len(text) > LIMIT or "\n" in text:
        raise ValueError(f"line must be 1-{LIMIT} characters, one line")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
