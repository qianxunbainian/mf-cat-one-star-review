#!/usr/bin/env python3
"""One-star review, written by the cat.

Writes the entry text to /output/entry.txt (or the path in
ENTRY_OUTPUT_PATH, defaulting to /output/entry.txt).
Python 3.13, standard library only, no network access.
"""

import os
from pathlib import Path

# SPDX-License-Identifier: MIT

REVIEW = (
    "One star. He bought a standing desk and stands all day. "
    "My lap is unemployed. "
    "I now sleep on his keyboard during every call."
)


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
    except PermissionError:
        # Local dry run as an unprivileged user: fall back to ./output.
        output_path = Path("output/entry.txt")
        output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
