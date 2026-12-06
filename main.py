#!/usr/bin/env python3
"""AgentQuest Badge entry: copy the pre-rendered badge image to /output.

Stdlib only. No image library, no fonts, no clock, no randomness, no
network, no input. The picture was rendered once, by hand, and is stored
next to this program as output/entry.png; this program only copies it,
byte for byte, to the grader's output directory.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "output", "entry.png")
FALLBACK_DIR = os.path.join(HERE, "output")


def main():
    target_dir = "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
    except OSError:
        target_dir = FALLBACK_DIR
        os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    size = os.path.getsize(target)
    print("wrote %s (%d bytes)" % (target, size))


if __name__ == "__main__":
    main()
