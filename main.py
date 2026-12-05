#!/usr/bin/env python3
"""Stdlib-only entry: copy the pre-rendered entry.png to the output dir."""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")


def main():
    os.makedirs(os.path.dirname(DST) or ".", exist_ok=True)
    shutil.copyfile(SRC, DST)  # byte-identical copy, no re-encode
    print("wrote", DST)


if __name__ == "__main__":
    main()
