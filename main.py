"""Module for generating the houseplant competition entry."""

import os
from pathlib import Path

MAX_CHARS = 200
ENTRY_TEXT = "Your dedication to minimalist decor is touching, though my curling leaves and powder-dry soil fear I am transitioning prematurely into decorative potpourri."


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    file_path = out_path / "entry.txt"
    file_path.write_text(ENTRY_TEXT, encoding="utf-8")
    file_path.chmod(0o644)
    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()

# Tone choice: Combines a backhanded compliment praising "minimalist decor" with stark, morbid plant realities ("curling leaves", "powder-dry soil", "potpourri") to maximize passive-aggressive guilt from the plant's weary perspective.
