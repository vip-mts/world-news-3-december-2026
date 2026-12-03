#!/usr/bin/env python3
"""Entry for make.fun news-image-20261203: sum up 3 December 2026 in one image.

The poster (a newspaper front page: masthead, illustrated hero strip, lead
story on the Russian strikes on Ukraine, six more stories and an
also-today footer) is stored in this repository as entry.png. This program
only copies it to the output path the competition requires, so the two
grading runs write byte-identical files. Standard library only, no network.
"""
import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(SOURCE):
        print("missing entry image:", SOURCE, file=sys.stderr)
        return 1
    shutil.copyfile(SOURCE, dest)
    print("wrote", dest, os.path.getsize(dest), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
