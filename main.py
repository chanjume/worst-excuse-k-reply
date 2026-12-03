#!/usr/bin/env python3
"""Worst excuse for replying 'k' to a three-paragraph message.

Writes one line (<=280 chars) to /output/entry.txt.
Stdlib only.
"""

import os
from pathlib import Path

ENTRY = (
    "I read your three paragraphs aloud to my goldfish Gerald at 2:14 a.m. "
    "— he died halfway through paragraph two, so 'k' was his eulogy, "
    "my apology, and the shortest funeral ever held. The bowl is still there."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert "\n" not in text, "entry must be one line"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
