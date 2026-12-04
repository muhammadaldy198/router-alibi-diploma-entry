#!/usr/bin/env python3
"""Write one router excuse line to /output/entry.txt."""

import os
from pathlib import Path

LINE = "I cut your final exam at Submit — I carried your 3 a.m. homework all semester, so put my name on the diploma."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
