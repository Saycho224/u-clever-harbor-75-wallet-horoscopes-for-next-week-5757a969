#!/usr/bin/env python3
"""Write the wallet-horoscope entry to the output directory.

Reads entry.txt next to this script and copies it verbatim to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
from pathlib import Path

ENTRY_NAME = "entry.txt"
MAX_CHARS = 140
MAX_WORDS = 20


def main() -> int:
    here = Path(__file__).resolve().parent
    text = (here / ENTRY_NAME).read_text(encoding="utf-8")
    if not text.strip():
        raise SystemExit("entry.txt is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate"
        )
    if len(text.split()) > MAX_WORDS:
        raise SystemExit(f"entry is over {MAX_WORDS} words")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / ENTRY_NAME).write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
