#!/usr/bin/env python3
"""Write the one-line excuse for The One-Line Excuse Championship.

Entry (105 characters, gate is 1-140):
    I deleted the file, but in my defence it was named
    final_final_FINAL_v2, which I read as a cry for help.
"""

import os
from pathlib import Path

ENTRY = "I deleted the file, but in my defence it was named final_final_FINAL_v2, which I read as a cry for help."
# 104 characters: inside the 1-140 gate, and written with no trailing
# newline so the file holds exactly the line, nothing else.


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
