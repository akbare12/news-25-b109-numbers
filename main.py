#!/usr/bin/env python3
"""Grader entry point for the 25 Nov 2026 one-page newspaper.

Standard library only (os, shutil): copies the pre-rendered front page
entry.png (built at build time by gen.py) into the grader output dir.
The grader runs this with a read-only repo, a different cwd, and
MAKEFUN_OUTPUT_DIR pointing at an empty directory. No image library is
imported here on purpose: the grading image is stdlib-only, so PIL,
numpy and friends must never appear in this file.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise FileNotFoundError("entry.png missing next to main.py: %s" % src)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
    return dst


if __name__ == "__main__":
    print(main())
