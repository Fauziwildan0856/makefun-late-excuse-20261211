#!/usr/bin/env python3
"""Write the one-line excuse entry for make.fun.

The gate accepts UTF-8 text of 1 to 200 characters in
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry I'm late: our elevator's inspection certificate expired at 8:04, "
    "so 14 of us queued for the stairs behind a man carrying a wardrobe "
    "— who now has my parking spot."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 199:
        print(f"entry length {len(ENTRY)} leaves no room for the newline", file=sys.stderr)
        return 1
    if "\n" in ENTRY or not ENTRY.strip():
        print("entry must be one non-empty line", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY + "\n" or not 1 <= len(written) <= 200:
        print("read-back verification failed", file=sys.stderr)
        return 1

    print(f"wrote {output_path} ({len(ENTRY)} characters plus newline)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
