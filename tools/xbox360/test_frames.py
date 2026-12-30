"""End-to-end presentation, coverage, depth and replay checks for xbox360_probe."""

from pathlib import Path
import random
import struct
import subprocess
import sys
import tempfile

from xex import pack_guest

WIDTH, HEIGHT = 96, 64
HEADER = b"P6\n96 64\n255\n"


def words(*values):
    return struct.pack(f">{len(values)}I", *values)


def fixture(triangles, *, bad_packet=False):
    # r8 is the zero-extended virtual base. The guest changes the first
    # vertex color on every frame, before submitting the same command buffer.
    code = words(0x3D008200, 0x79080020, 0x38000360, 0x38681040, 0x3880000D,
                 0x38A86000, 0x38C00000 | WIDTH, 0x38E00000 | HEIGHT,
                 0x8128108C, 0x39290021, 0x9128108C, 0x44000002, 0x4BFFFFF0)
    count = len(triangles) * 3
    command = words(0x2000, WIDTH, 0x1200E, 0, HEIGHT << 16 | WIDTH, 0x2200, 0x16,
                    0xC0022D00, 0x10000, 0x1083, count * 16 | 2,
                    0xC0007F00 if bad_packet else 0xC0003600, count << 16 | 0x84)
    records = b"".join(struct.pack(">fffI", *vertex) for tri in triangles for vertex in tri)
    return pack_guest(code.ljust(64, b"\0") + command.ljust(64, b"\0") + records)


def edge(start, end, point):
    return ((end[0] - start[0]) * (point[1] - start[1])
            - (end[1] - start[1]) * (point[0] - start[0]))


def reference(triangles, frame):
    # Evaluate at half-pixel centers in floating point, independently of
    # the interpreter's incremental fixed-point coverage and packed depth.
    result = bytearray(WIDTH * HEIGHT * 3)
    depth = [1.0] * (WIDTH * HEIGHT)
    for number, vertices in enumerate(triangles):
        ordered = list(vertices)
        if not number:
            horizontal, vertical, distance, color = ordered[0]
            ordered[0] = (horizontal, vertical, distance, color + frame * 33)
        area = edge(*ordered)
        if not area:
            continue
        if area < 0:
            ordered.reverse()
        edges = [(ordered[index - 2], ordered[index - 1]) for index in range(3)]
        for row in range(HEIGHT):
            for column in range(WIDTH):
                slot = row * WIDTH + column
                center = column + 0.5, row + 0.5
                values = [edge(start, end, center) for start, end in edges]
                if min(values) < 0:
                    continue
                if any(value == 0 and (end[1], -end[0]) >= (start[1], -start[0])
                       for value, (start, end) in zip(values, edges)):
                    continue
                distance = sum(weight * point[2] for weight, point in zip(values, ordered)) / abs(area)
                if distance >= depth[slot]:
                    continue
                depth[slot] = distance
                for channel, shift in enumerate((16, 8, 0)):
                    total = sum(weight * ((point[3] >> shift) & 255)
                                for weight, point in zip(values, ordered))
                    result[slot * 3 + channel] = int(total / abs(area) + 0.5)
    return HEADER + result


def verify(probe, directory):
    guest = directory / "draw.xex"
    image = directory / "test.ppm"
    rng = random.Random(360)
    triangles = [[(0, 0, 0.125, 0xFFFC3000), (42, 1, 0.125, 0xFFA0FF70),
                  (1, 38, 0.125, 0xFF5070BF)]]
    for number in range(25):
        distance = rng.randrange(2, 8) / 8
        triangles.append([(rng.randrange(-20, WIDTH + 20), rng.randrange(-20, HEIGHT + 20),
                           distance, 0xFF000000 | rng.getrandbits(24)) for _ in range(3)])
    guest.write_bytes(fixture(triangles))
    expected = [reference(triangles, frame) for frame in (1, 2, 3)]
    assert len(set(expected)) == 3
    for mode, count in [("--capture", 1), ("--replay", 3)]:
        run = subprocess.run([probe, mode, str(count), guest, image], capture_output=True,
                             timeout=30, check=True)
        if mode == "--replay":
            assert b"Replay matched" in run.stdout
        assert image.read_bytes() == expected[count - 1], run.stdout
    stream = subprocess.run([probe, "--stream", "3", guest], capture_output=True, timeout=30, check=True)
    assert stream.stdout == b"".join(expected)
    guest.write_bytes(fixture(triangles, bad_packet=True))
    bad = subprocess.run([probe, "--capture", "1", guest, image], capture_output=True, timeout=30)
    assert bad.returncode == 15 and b"unknown packet" in bad.stdout
    assert image.read_bytes() == expected[-1]


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporary:
        verify(Path(sys.argv[1]).resolve(), Path(temporary))
    print("Three full frames matched the independent pixel reference")
