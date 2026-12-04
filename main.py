#!/usr/bin/env python3
"""Entry point for news-image-20261204: copy the front-page image to output.

The image (entry.png, drawn in this session by draw.py from SPEC.md) is
copied byte-for-byte to /output/entry.png. Standard library only, no
network, deterministic: the same bytes are written on every run.
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = SRC.read_bytes()
    # Guard: refuse to ship anything that is not a whole PNG within the
    # competition limits (magic, <=1 MiB, <=1024x1024 from the IHDR).
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    if len(data) > 1_048_576:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        raise SystemExit(f"entry.png is {width}x{height}, over the 1024x1024 limit")
    with open(out_dir / "entry.png", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
