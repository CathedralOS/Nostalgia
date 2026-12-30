"""Compare guest-allocated resolves with the original linear scanout."""

from pathlib import Path
import subprocess
import sys
import tempfile

from ..apogee.build import build
from ..copperwing.guest import words


def verify(probe, folder):
    guest = folder / "color.xex"
    capture = folder / "capture.ppm"
    width, height = 480, 270
    header = f"P6\n{width} {height}\n255\n".encode()
    frames = 4
    size = len(header) + width * height * 3

    def stream(program):
        guest.write_bytes(program)
        output = subprocess.check_output([probe, "--stream", str(frames + 1), guest], timeout=240)
        assert len(output) == size * (frames + 1) and output[:size] == output[-size:]
        return [output[start : start + size] for start in range(0, len(output), size)]

    reference = stream(build(width, frames))
    program = build(width, frames, resolve=True)
    resolved = stream(program)
    for index, (linear, tiled) in enumerate(zip(reference, resolved, strict=True)):
        colors = bytearray(linear[len(header) :])
        if index in (2, 3):
            colors[0::3], colors[2::3] = colors[2::3], colors[0::3]
        assert header + colors == tiled, index
    print("Four full frames plus wrap matched byte for byte on both shader paths")
    subprocess.run([probe, "--replay", "3", guest, capture], timeout=180, check=True)
    assert capture.read_bytes() == resolved[2]

    def replace(before, after):
        needle = words(*before)
        assert program.count(needle) == 1
        return program.replace(needle, words(*after))

    capture.write_bytes(b"unchanged")
    for before, after in [
        ((0x2001, 7, 0x2208), (0x2001, 2047, 0x2208)),
        ((0x32318, 0, 0), (0x32318, 256, 0)),
        ((height << 16 | width, 0x300), (height << 16 | width - 1, 0x300)),
        ((0x300, 0xC0003600, 0x30088), (0x380, 0xC0003600, 0x30088)),
        ((0xC0003600, 0x30088), (0xC0003600, 0x30084)),
        ((26, 0x2208, 6, 0x32318), (22, 0x2208, 6, 0x32318)),
    ]:
        guest.write_bytes(replace(before, after))
        result = subprocess.run([probe, "--capture", "1", guest, capture], timeout=90, capture_output=True)
        assert result.returncode == 15 and capture.read_bytes() == b"unchanged", (before, result)
    print("Six rejected copy configurations left the output intact")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        verify(Path(sys.argv[1]).resolve(), Path(directory))
