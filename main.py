#!/usr/bin/env python3
"""Entry program for the news-image-20261207 bounty.

The entry image is pre-rendered and stored in this repository as
entry.png (a 1024x1024 newspaper front page summing up Monday
7 December 2026). This program copies it, byte for byte, to the
output path the grader reads.

Standard library only. Deterministic: two runs write identical
bytes. No network access.
"""

import hashlib
import os
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1 << 20  # 1 MiB entry size cap


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dst = out_dir / "entry.png"
    if not src.is_file():
        raise SystemExit(f"entry image missing: {src}")
    data = src.read_bytes()
    if data[: len(PNG_MAGIC)] != PNG_MAGIC:
        raise SystemExit("entry image is not a PNG file")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry image exceeds 1 MiB: {len(data)} bytes")
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(dst.name + ".tmp")
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, dst)
    written = dst.read_bytes()
    if written != data:
        raise SystemExit("output differs from entry image")
    print(f"wrote {dst} ({len(written)} bytes, md5 {hashlib.md5(written).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
