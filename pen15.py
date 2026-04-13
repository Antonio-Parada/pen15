#!/usr/bin/env python3
"""Underwhelming pen15 markdown printer (soft vs. hard mode)."""

import signal
import sys
import time
from pathlib import Path

signal.signal(signal.SIGPIPE, signal.SIG_DFL)

DOC = Path(__file__).with_name("pen15.md").read_text(encoding="utf-8")


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "soft"
    if mode == "hard":
        try:
            while True:
                sys.stdout.write(DOC + "\n")
                sys.stdout.flush()
                time.sleep(0.25)
        except (KeyboardInterrupt, BrokenPipeError):
            return 0
    sys.stdout.write(DOC)
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
