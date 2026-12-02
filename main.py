#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes the clock's one-line excuse to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic: the same
bytes on every run. Standard library only.
"""

import os
from pathlib import Path

ENTRY = "I rang at 6 AM. You hit snooze nine times, so I quit \u2014 even clocks have a breaking point."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
