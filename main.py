#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Writes the entry picture to /output/entry.png. The artwork ships as a
plain image file next to this script; the program copies its bytes
verbatim so every run is byte-for-byte identical. No network, no
randomness, no clock.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "image.jpg")
DESTINATION = "/output/entry.png"


def emit(source=SOURCE, destination=DESTINATION):
    if not os.path.isfile(source):
        raise FileNotFoundError(f"missing artwork file: {source}")
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Copy raw bytes: deterministic output, identical on every run.
    with open(source, "rb") as src, open(destination, "wb") as dst:
        shutil.copyfileobj(src, dst, length=64 * 1024)
    return destination


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else DESTINATION
    written = emit(destination=target)
    size = os.path.getsize(written)
    if size == 0 or size > 1_048_576:
        raise ValueError(f"entry size out of bounds: {size} bytes")
    print(written)
