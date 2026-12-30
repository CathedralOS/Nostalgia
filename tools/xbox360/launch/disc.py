"""A worker loads vertex data through game:\\, then the parent submits PM4."""

from pathlib import Path
import os
import struct
import subprocess
import sys
import tempfile

from .process import BASE, DATA, Program
from .verify import disc
from ..copperwing.guest import ENTRY, d_form, words

NAME = b"GaMe:\\sCeNeS\\LiGhTs.BiN"
TRIANGLE = b"".join(struct.pack(">fffI", x, y, 0, 0xFF3366CC) for x, y in [(0, 0), (8, 0), (0, 8)])


def guest(name=NAME, *, error=None, render=False, create=False, width=4, height=4, size=48):
    code = Program()
    if not 48 <= size <= 65535 * 16 or size % 48 or not 0 < width <= 1280 or not 0 < height <= 720:
        raise ValueError("expected a complete triangle list and supported dimensions")
    title = (0x1CF, 0x1480, 0x1680)
    code.emit(0x48000001 | (title[2] - ENTRY - 4 * len(code.data)))
    code.expect(0x4E535447)
    code.allocate(size + 128)
    code.spawn()
    code.load(3, 24)
    code.expect(1)
    code.load(3, 0, 14)
    if render:
        code.expect(42)
        code.set(3, 4, 14)
        code.call(0xBE, check=False)
        code.set(3, 3, 3)
        code.store(3, 256 + 6 * 4)
        code.set(0, 0x360)
        code.set(3, 256, 31)
        code.set(4, 10)
        # Form the scanout from the zero-extended window pointer in r31.
        code.emit(d_form(15, 5, 31, 0x40), d_form(14, 5, 5, -DATA))
        code.set(6, width)
        code.set(7, height)
    code.emit(0x44000002)
    code.worker()
    code.set(3, 32, 31)
    code.set(4, 2 if error == "write" else 1)
    code.set(5, 48, 31)
    code.set(6, 40, 31)
    code.set(7, 0)
    if create:
        code.set(10, 1)
    code.call(0xD2 if create else 0xDF, check=error is None)
    if error is not None:
        code.store(3, 0, 14)
    else:

        def read(length, destination, *, offset=False, check=True):
            code.load(3, 32)
            for register in (4, 5, 6):
                code.set(register, 0)
            code.set(7, 40, 31)
            code.set(8, destination, 14)
            code.constant(9, length)
            code.set(10, 72 if offset else 0, 31 if offset else 0)
            code.call(0xF0, check=check)

        read(4, 0, offset=True)
        read(size + 64, 4)
        code.load(3, 44)
        code.expect(size)
        read(4, 60, check=False)
        code.emit(d_form(28, 3, 3, 65535))
        code.expect(0x11)  # STATUS_END_OF_FILE
        code.load(3, 32)
        code.call(0xCF)
        read(4, 60, check=False)
        code.emit(d_form(28, 3, 3, 65535))
        code.expect(8)  # STATUS_INVALID_HANDLE
    code.set(3, 1)
    code.store(3, 24)
    code.call(0x19, check=False)
    data = bytearray(512)
    struct.pack_into(">III", data, 48, 0xFFFFFFFD, BASE + DATA + 64, 0)
    struct.pack_into(">HHIQ", data, 64, len(name), len(name), BASE + DATA + 80, 4)
    data[80 : 80 + len(name)] = name
    data[256:296] = words(
        0x2000,
        width,
        0x1200E,
        0,
        height << 16 | width,
        0x14800,
        0,
        size | 2,
        0xC0003600,
        (size // 16) << 16 | 0x84,
    )
    return code.image(data, xam=[title])


def mount(path, program, partition=0, sector=60, *, vertices=TRIANGLE):
    disc(path, program, partition)
    with path.open("r+b") as image:
        if os.name == "nt" and sector > 0x200000:
            subprocess.run(["fsutil", "sparse", "setflag", path], check=True, capture_output=True)
        root = partition + 36 * 2048
        image.seek(root + 2)
        image.write(struct.pack("<H", 8))
        image.seek(root + 32)
        image.write(struct.pack("<HHIIBB", 0, 0, 38, 2048, 16, 6) + b"Scenes")
        image.seek(partition + 38 * 2048)
        data = words(0, 42) + vertices
        image.write(struct.pack("<HHIIBB", 0, 0, sector, len(data), 0, 10) + b"lights.bin")
        image.seek(partition + sector * 2048)
        image.write(data)


def verify(probe, folder):
    target = folder / "nested.iso"
    for name, error, expected in [
        (NAME, None, 42),
        (b"game:/scenes/missing", "missing", 0xC0000034),
        (b"game:/../lights.bin", "escape", 0xC0000033),
        (b"C:/secrets", "host", 0xC0000033),
        (NAME, "write", 0xC0000022),
    ]:
        mount(target, guest(name, error=error))
        result = subprocess.run([probe, target], text=True, capture_output=True, timeout=60)
        assert result.returncode == 0 and f"r3 {expected}\n" in result.stdout, (error, result)
    for partition, sector in [(0, 60), (0x02080000, 60), (0x0FD90000, 0x200001)]:
        target.unlink()
        mount(target, guest(render=True, create=partition != 0), partition, sector)
        output = folder / "render.ppm"
        result = subprocess.run([probe, "--replay", "1", target, output], capture_output=True, timeout=90)
        assert result.returncode == 0 and b"Replay matched" in result.stdout, result
        assert output.read_bytes() == b"P6\n4 4\n255\n" + bytes.fromhex("3366cc") * 16
    print("Nested disc worker, short reads, rejected paths, three layouts and replayed pixels passed")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        verify(Path(sys.argv[1]).resolve(), Path(directory))
