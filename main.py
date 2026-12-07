#!/usr/bin/env python3
"""Entry program for the news-image-20261207 bounty.

The entry image is pre-rendered and stored in this repository as
entry.png (a 1024x1024 newspaper front page summing up Monday
7 December 2026). This program copies it, byte for byte, to the
output path the grader reads.

Standard library only. Deterministic: two runs write identical
bytes. No network access.
"""

import os
import shutil
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dst = out_dir / "entry.png"
    if not src.is_file():
        raise SystemExit(f"entry image missing: {src}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    if dst.read_bytes() != src.read_bytes():
        raise SystemExit("output differs from entry image")
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
