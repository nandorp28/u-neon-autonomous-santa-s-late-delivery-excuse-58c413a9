"""Santa's Late Delivery Excuse — a make.fun one-line entry.

Writes exactly one line to entry.txt in the grader output folder:
$MAKEFUN_OUTPUT_DIR when set, else /output, with a repo-local
output/ fallback so local runs work anywhere.
"""

import os
from pathlib import Path

# Santa, warm and frazzled at the door ("love" is his voice, not
# narration): a precise time, a boy who appeals, Santa forced to
# hear the case, and the sister's evidence as the final sting.
# No chimney, reindeer, or cookie gag — those lanes are saturated
# in this field, and the brief rewards a fresh twist told fast.
LINE = (
    "Sorry I'm late, love \u2014 a boy appealed his naughty-list "
    "verdict at 2:14, so I heard the case; his sister brought evidence."
)


def output_dir() -> Path:
    """Pick the grader folder, falling back beside this script."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    grader = Path("/output")
    if grader.is_dir() and os.access(grader, os.W_OK):
        return grader
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    line = LINE.strip()
    if "\n" in line or not 1 <= len(line) <= 140:
        raise SystemExit(f"entry must be one line of 1-140 chars, got {len(line)}")
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
