"""Your Pillow Texts You at Midnight: write one funny line (<=140 chars)
to /output/entry.txt.

Stdlib only, deterministic. The line is the midnight text from the pillow:
fluffed, punched, folded in half all night, while the sleeper takes the
credit for sleeping like a baby. The written file is read back and verified
to match exactly before exiting 0.
"""

import os
import sys

LINE = (
    "You fluff me, you punch me, you fold me in half, and then you tell "
    "your friends you slept like a baby."
)
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> int:
    if not LINE.strip() or len(LINE) > 140 or "\n" in LINE or "\r" in LINE:
        return 1
    if not LINE.endswith("."):
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(OUT_PATH, "r", encoding="utf-8") as fh:
        if fh.read() != LINE:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
