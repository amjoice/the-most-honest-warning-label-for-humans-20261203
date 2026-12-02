"""Entry for make.fun bounty: The Most Honest Warning Label for Humans.

Writes the final warning label (single line, at most 25 words) to
entry.txt in the output directory named by MAKEFUN_OUTPUT_DIR (the
grader mounts it at /output). Standard library only; deterministic.
"""

import os
from pathlib import Path

ENTRY = "Warning: will remember an embarrassing thing from 2014 at 3am, and forget why it entered the room."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
