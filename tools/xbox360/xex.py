"""Package original, position-dependent PPC code in an unsigned test XEX2.

The guest starts at 0x82001000. The single PE section is already in image
order. The XEX basic block supplies any trailing zero-filled pages.
"""

import argparse
from pathlib import Path
import struct

IMAGE_BASE = 0x82000000
ENTRY_OFFSET = 0x1000
HEADER_SIZE = 0x1000
STACK = 0x10000


def pack_guest(program: bytes, *, basic: bool = True, imports=(), xam=()) -> bytes:
    if not 4 <= len(program) <= 0xF00000 or len(program) % 4:
        raise ValueError("Provide an aligned guest from 4 bytes through 15 MiB")
    image_size = (ENTRY_OFFSET + len(program) + 65535) & ~65535
    stored_size = ENTRY_OFFSET + len(program) if basic else image_size
    image = bytearray(stored_size)
    image[:2] = b"MZ"
    struct.pack_into("<I", image, 60, 0x80)
    struct.pack_into("<4sHHIIIHH", image, 0x80, b"PE\0\0", 0x1F2, 1, 0, 0, 0, 224, 0x102)
    optional = 0x98
    struct.pack_into(
        "<HBBIIIIII", image, optional, 0x10B, 8, 0, len(program), 0, 0, ENTRY_OFFSET, ENTRY_OFFSET, 0
    )
    struct.pack_into("<III", image, optional + 28, IMAGE_BASE, 4096, 512)
    struct.pack_into("<II", image, optional + 56, image_size, ENTRY_OFFSET)
    struct.pack_into("<H", image, optional + 68, 14)
    struct.pack_into("<IIIIII", image, optional + 72, STACK, 4096, STACK, 4096, 0, 16)
    struct.pack_into(
        "<8sIIIIIIII",
        image,
        optional + 224,
        b".text",
        image_size - ENTRY_OFFSET,
        ENTRY_OFFSET,
        image_size - ENTRY_OFFSET,
        ENTRY_OFFSET,
        0,
        0,
        0,
        0xE0000020,
    )
    image[ENTRY_OFFSET : ENTRY_OFFSET + len(program)] = program

    header = bytearray(HEADER_SIZE)
    security = 0x100
    records = [
        (0x3FF, 0x60),
        (0x10100, IMAGE_BASE + ENTRY_OFFSET),
        (0x10201, IMAGE_BASE),
        (0x20200, STACK),
        (0x40006, 0x80),
    ]
    libraries = [
        (name, entries) for name, entries in ((b"xboxkrnl.exe", imports), (b"xam.xex", xam)) if entries
    ]
    if libraries:
        records.append((0x103FF, 0x400))
        strings = b"".join(name.ljust((len(name) + 4) & ~3, b"\0") for name, _ in libraries)
        size = 12 + len(strings) + sum(40 + 8 * len(entries) for _, entries in libraries)
        if 0x400 + size > len(header):
            header.extend(bytes(((0x400 + size + 4095) & ~4095) - len(header)))
        struct.pack_into(">III", header, 0x400, size, len(strings), len(libraries))
        header[0x40C : 0x40C + len(strings)] = strings
        struct.pack_into(">I", header, security + 0x128, len(libraries))
        row = 0x40C + len(strings)
        for key, (_, entries) in enumerate(libraries):
            length = 40 + 8 * len(entries)
            struct.pack_into(">I", header, row, length)
            struct.pack_into(">HH", header, row + 36, key, len(entries) * 2)
            for index, (ordinal, slot, thunk) in enumerate(entries):
                struct.pack_into(">II", header, row + 40 + index * 8, IMAGE_BASE + slot, IMAGE_BASE + thunk)
                struct.pack_into(">I", image, slot, ordinal)
                struct.pack_into(">I", image, thunk, 0x01000000 | ordinal)
            row += length
    struct.pack_into(">4sIIIII", header, 0, b"XEX2", 1, len(header), 0, security, len(records))
    for index, (key, value) in enumerate(records):
        struct.pack_into(">II", header, 24 + index * 8, key, value)
    if basic:
        struct.pack_into(">IHHII", header, 0x60, 16, 0, 1, stored_size, image_size - stored_size)
    else:
        struct.pack_into(">IHH", header, 0x60, 8, 0, 0)
    struct.pack_into(">IIII4BI", header, 0x80, 0, 1, 1, 0x4E535447, 2, 0, 1, 1, 0)
    struct.pack_into(">II", header, security, 0x19C, image_size)
    struct.pack_into(">I", header, security + 0x110, IMAGE_BASE)
    struct.pack_into(">II", header, security + 0x180, 1, (image_size >> 16) << 4 | 1)
    return bytes(header + image)


def stack_guest() -> bytes:
    # Reserve 32 bytes, store 42, copy a vector between stack slots, reload r3.
    return bytes.fromhex("3821FFE0 3860002A 90610000 100008CF 38810010 100021CF 80610010 44000002")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--program", type=Path, help="flat guest linked for 0x82001000")
    parser.add_argument("--raw", action="store_true", help="store all zero pages explicitly")
    args = parser.parse_args()
    payload = args.program.read_bytes() if args.program else stack_guest()
    args.output.write_bytes(pack_guest(payload, basic=not args.raw))
