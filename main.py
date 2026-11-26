#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261126.

The entry image (entry.png, beside this file) sums up the world news of
Thursday 26 November 2026. This program copies it to /output/entry.png,
exactly as the program/v1 harness expects. Standard library only, no
network, deterministic: every run writes the same bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
