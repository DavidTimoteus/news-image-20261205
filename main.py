"""Emit the news-image-20261205 entry image.

The front page is already drawn: a finished 1024x1024 PNG produced by
build_news_image.py ("The world in one day - 5 December 2026", 30 stories).
This entrypoint does no drawing and no network calls. It only checks the
finished image against its known hashes and places a verified copy where
the grader reads the output, so two runs always emit the same bytes.

Standard library only.
"""

import hashlib
import os
import sys

ENTRY = "entry.png"

EXPECTED = {
    "sha256": "7d869f9c4981899d597c74a87641cd99c9208fe0fac04d46b2c50ce3c346190e",
    "md5": "c8c14e49bf04cf41ffffdf6087215434",
    "bytes": 191413,
}


def _digest(path, algo):
    h = hashlib.new(algo)
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def checked_source():
    root = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(root, ENTRY)
    if not os.path.isfile(src):
        raise RuntimeError(f"missing source image: {src}")
    size = os.path.getsize(src)
    if size != EXPECTED["bytes"]:
        raise RuntimeError(f"entry.png size {size} != expected {EXPECTED['bytes']}")
    sha = _digest(src, "sha256")
    if sha != EXPECTED["sha256"]:
        raise RuntimeError("entry.png sha256 mismatch: refusing to emit")
    return src


def main():
    src = checked_source()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, ENTRY)
    with open(src, "rb") as fh:
        payload = fh.read()
    with open(dest, "wb") as fh:
        fh.write(payload)
    if _digest(dest, "md5") != EXPECTED["md5"]:
        raise RuntimeError("output md5 mismatch after write")
    print(f"entry.png ready: {len(payload)} bytes at {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
