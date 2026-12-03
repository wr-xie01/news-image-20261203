#!/usr/bin/env python3
"""Entry point for make.fun news-image-20261203.

Copies the pre-generated entry.png (1024x1024, <= 1 MiB) to
$MAKEFUN_OUTPUT_DIR (default /output) after verifying its size and
PNG/IHDR dimensions. Deterministic: the same entry.png is copied every run.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024
EXPECTED_W, EXPECTED_H = 1024, 1024


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isfile(src):
        print("missing entry.png", file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    with open(src, "rb") as f:
        data = f.read(33)
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if data[12:16] != b"IHDR":
        print("entry.png has no IHDR chunk", file=sys.stderr)
        return 1
    w, h = struct.unpack(">II", data[16:24])
    if (w, h) != (EXPECTED_W, EXPECTED_H):
        print(f"entry.png is {w}x{h}, expected 1024x1024", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    print(f"copied entry.png ({size} bytes, {w}x{h}) to {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
