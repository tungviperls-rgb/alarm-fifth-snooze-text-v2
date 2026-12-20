#!/usr/bin/env python3
"""Write the one-line entry for the fifth-snooze alarm clock bounty.

The entry is a single line of text. This script writes it, followed by
a newline, to ``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (falling back to
``/output`` when the variable is unset), creating that directory if
needed, and prints the line to stdout.
"""

import os
from pathlib import Path

ENTRY = "Snooze #5, 7:42: I filed a missing-person report. Description: adult, horizontal, ignoring me since 7:00."


def main() -> None:
    # Treat an empty MAKEFUN_OUTPUT_DIR the same as an unset one, so the
    # fallback is used instead of writing into the current directory.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
