"""Compare BC1/2/3 tiled and linear texture uploads to known palette patterns."""

from pathlib import Path
import struct
import subprocess
import sys
import tempfile

from ..copperwing.guest import VIDEO_IMPORTS
from ..xex import pack_guest
from .assemble import Pipeline, assemble, fetch, move, sample

WIDTH, HEIGHT = 135, 133
PITCH = 256


def address(column, row, block_bytes, tiled):
    if not tiled:
        return (row * (PITCH // 4) + column) * block_bytes
    # Construct addresses from a per-bit table, independently of the
    # emulator's byte addressing. Each tile holds 32 by 32 blocks.
    across = [column >> bit & 1 for bit in range(5)]
    down = [row >> bit & 1 for bit in range(5)]
    pipe = across[4] ^ down[3]
    if block_bytes == 8:
        order = [
            across[0],
            down[0],
            across[1],
            across[3],
            pipe,
            across[2],
            down[1],
            down[2],
            down[4],
            down[3],
        ]
    else:
        order = [
            down[0],
            across[0],
            across[3],
            pipe,
            across[1],
            across[2],
            down[1],
            down[4],
            down[2],
            down[3],
        ]
    page = (row // 32) * (PITCH // 128) + column // 32
    return (page * 1024 + sum(value << bit for bit, value in enumerate(order))) * block_bytes


def block(format_id, column, row):
    pattern = column * 3 + row
    reverse = pattern % 2
    endpoints = (0x07E0, 0xF800) if reverse else (0xF800, 0x07E0)
    indices = sum(((pattern + slot) % 4) << (2 * slot) for slot in range(16))
    colors = struct.pack("<HHI", *endpoints, indices)
    if format_id == 18:
        return colors
    if format_id == 19:
        alpha = sum(((slot + pattern) & 15) << (4 * slot) for slot in range(16))
    else:
        first, second = (20, 220) if reverse else (220, 10)
        alpha = first | second << 8 | sum(((slot + pattern) & 7) << (16 + 3 * slot) for slot in range(16))
    return alpha.to_bytes(8, "little") + colors


def expected(format_id):
    image = bytearray()
    for row in range(HEIGHT):
        for column in range(WIDTH):
            pattern = column // 4 * 3 + row // 4
            code = pattern + column % 4 + row % 4 * 4
            red, green = [(255, 0), (0, 255), (170, 85), (85, 170)][code % 4]
            alpha = 255
            if pattern % 2:
                red, green = green, red
                if format_id == 18 and code % 4 == 2:
                    red = green = 128
                if format_id == 18 and code % 4 == 3:
                    red = green = alpha = 0
            if format_id == 19:
                alpha = (code % 16) * 17
            if format_id == 20:
                alpha = (
                    [20, 220, 60, 100, 140, 180, 0, 255]
                    if pattern % 2
                    else [220, 10, 190, 160, 130, 100, 70, 40]
                )[code % 8]
            image.extend((red, green, alpha))
    return f"P6\n{WIDTH} {HEIGHT}\n255\n".encode() + image


def guest(format_id, tiled):
    scene = Pipeline(WIDTH, HEIGHT, 1)
    vertex = assemble([[fetch(1, 6, 0), fetch(2, 6, 4, 2)], [move("o62", "r1"), move("o0", "r2")]])
    # Export alpha through blue to observe it in a P6 image.
    pixel = assemble([[sample(2)], [move("o0", "r2.xyww")]], pixel=True)
    scene.upload(vertex)
    scene.upload(pixel, pixel=True)
    block_bytes = 8 if format_id == 18 else 16
    rows = 64 if tiled else (HEIGHT + 3) // 4
    data = bytearray(PITCH // 4 * rows * block_bytes)
    for row in range((HEIGHT + 3) // 4):
        for column in range((WIDTH + 3) // 4):
            start = address(column, row, block_bytes, tiled)
            data[start : start + block_bytes] = block(format_id, column, row)
    if tiled:
        data[::2], data[1::2] = data[1::2], data[::2]
    scene.image.extend(bytes(-len(scene.image) % 4096))
    base = scene.append(data)
    scene.commands.extend(
        [
            0x54806,
            0x4802 | PITCH // 32 << 22 | tiled << 31,
            base | format_id | tiled << 6,
            WIDTH - 1 | (HEIGHT - 1) << 13,
            0x1000D10,
            0,
            0x200,
        ]
    )
    scene.draw(
        [(-1, 1, 0, 1, 0, 0), (1, 1, 0, 1, 1, 0), (1, -1, 0, 1, 1, 1), (-1, -1, 0, 1, 0, 1)],
        [0, 1, 2, 0, 2, 3],
    )
    return pack_guest(scene.link(), imports=VIDEO_IMPORTS)


def verify(probe, directory):
    path = directory / "blocks.xex"
    for encoding in (18, 19, 20):
        reference = expected(encoding)
        for tiled in (False, True):
            path.write_bytes(guest(encoding, tiled))
            actual = subprocess.check_output([probe, "--stream", "1", path], timeout=60)
            if actual != reference:
                first = next(
                    index
                    for index, (observed, wanted) in enumerate(zip(actual, reference))
                    if observed != wanted
                )
                raise AssertionError(
                    (encoding, tiled, first, actual[first : first + 12], reference[first : first + 12])
                )
        print(f"BC{encoding - 17} matched both layouts, including partial blocks")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        verify(Path(sys.argv[1]).resolve(), Path(folder))
