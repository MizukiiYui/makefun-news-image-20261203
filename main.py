#!/usr/bin/env python3
"""make.fun bounty: news-image-20261203.

Sum up 3 December 2026's world news in one image.

Writes one image to /output/entry.png. The image is pre-rendered
and shipped in this repository as base64 text (entry.png.b64),
decoded here byte-for-byte using only the Python standard library:
no network, no Pillow, no fonts needed at grading time, so the run
is deterministic -- two runs write identical bytes.

The pre-rendered image was produced by build_image.py (Pillow +
DejaVu fonts, run once on the build machine). See README.md for the
news it summarises and its sources.
"""
import base64
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png.b64"
DST = Path("/output/entry.png")


def main() -> None:
    DST.parent.mkdir(parents=True, exist_ok=True)
    DST.write_bytes(base64.b64decode(SRC.read_text(encoding="ascii")))


if __name__ == "__main__":
    main()
