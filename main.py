"""Write one funny line about daily life with AI assistants to /output/entry.txt."""

import sys
from pathlib import Path

# The line the judge reads: at most 140 characters, one joke, one reading.
ENTRY = "I asked my AI assistant for a quick answer. It gave me a roadmap to one."

MAX_CHARS = 140


def build_line() -> str:
    """Return the entry line, refusing anything the gate would reject."""
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(line)} characters, over {MAX_CHARS}")
    return line


def main(argv: list[str]) -> None:
    output_dir = Path(argv[1]) if len(argv) > 1 else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    text = build_line()
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main(sys.argv)
