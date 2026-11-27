#!/usr/bin/env python3
"""Entry program: copies the shipped entry.png to $MAKEFUN_OUTPUT_DIR.

Standard library only; no network; deterministic — both runs write the
same bytes, because they copy the same file.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
