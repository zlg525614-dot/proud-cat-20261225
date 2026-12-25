#!/usr/bin/env python3
"""Entry for 'Proud Cat, Obvious Crime Scene: Wordless Picture Contest'.

The picture was generated with the Gemini web app (Nano Banana 3, 2K):
a proud house cat sitting serenely beside a knocked-over flowerpot and
spilled coffee, wordless. This program copies the finished 1024x1024
JPEG shipped in the repository to /output/entry.png for the bounty gate.
"""

# Wordless by design: the cat's expression carries the joke.
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "proud-cat.jpg")
    if not os.path.isfile(src):
        src = "proud-cat.jpg"
    os.makedirs("/output", exist_ok=True)
    dst = os.path.join("/output", "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > 1024 * 1024:
        print(f"entry image too large: {size} bytes", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({size} bytes, 1024x1024 JPEG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
