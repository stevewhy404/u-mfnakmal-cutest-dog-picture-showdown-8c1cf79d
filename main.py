#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry.

Copies the entry image (entry.png, in this repository) to the output
location the grader reads, after verifying it is inside the gate:
a PNG of at most 1 MiB whose width and height are each at most 1024.
The file bytes are written unchanged.
"""

import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(out_dir, "entry.txt")

    with open(source, "rb") as handle:
        data = handle.read()

    # The gate rejects anything over 1 MiB or 1024x1024, so check first:
    # a bad file should fail loudly here instead of silently entering.
    if data[:8] != PNG_SIGNATURE:
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("entry.png exceeds 1 MiB", file=sys.stderr)
        return 1

    # IHDR chunk: length (4) + type (4) + width (4) + height (4).
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print("entry.png exceeds 1024x1024", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
