"""Write a one-line excuse for replying "k" to a three-paragraph message.

The entry is a single punchline-shaped excuse: the sender read the
whole heartfelt message, drafted a reply in their head, and then
their thumb panicked and filed it under "k". The program writes
that one line to entry.txt inside the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "I read all three paragraphs, cried a little, drafted a whole "
    "heartfelt reply in my head, then my thumb panicked and filed "
    "the entire thing under k."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise ValueError("entry must be 1-280 non-blank characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
