"""Convert a chd_probe --dump-field or --dump-opaque report to a lossless PNG."""

import argparse
import hashlib
from pathlib import Path
import re
import struct
import sys
import zlib


def chunk(kind, data):
    return (struct.pack(">I", len(data)) + kind + data
            + struct.pack(">I", zlib.crc32(kind + data)))


def capture(lines):
    pixels = bytearray()
    size = None
    for line in lines:
        if line.startswith("ARGB "):
            pixels.extend(bytes.fromhex(line[5:]))
        elif line.startswith(("Dreamcast scanout width=", "Dreamcast opaque replay width=")):
            match = re.match(r"Dreamcast (?:scanout|opaque replay) width=0x([0-9a-fA-F]+) height=0x([0-9a-fA-F]+)", line)
            if not match or size is not None:
                raise ValueError("expected one valid field report")
            size = tuple(int(number, 16) for number in match.groups())
    if not size or not all(size) or len(pixels) != 4 * size[0] * size[1]:
        raise ValueError("missing or incomplete field")
    return size, pixels


def png(size, pixels):
    width, height = size
    header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    rows = bytearray()
    for row in range(height):
        rows.append(0)
        start = row * width * 4
        for offset in range(start, start + width * 4, 4):
            rows.extend(pixels[offset + 1:offset + 4])
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
            + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        size, pixels = capture(sys.stdin)
        image = png(size, pixels)
        with args.output.open("xb") as output:
            output.write(image)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(f"{size[0]}x{size[1]} ARGB SHA-256 {hashlib.sha256(pixels).hexdigest()}")


if __name__ == "__main__":
    main()
