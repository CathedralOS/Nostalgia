"""Verify a full Copperwing loop, then replay a middle frame from a checkpoint."""

import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile

from build import build


def read_frame(stream, width):
    height = width * 9 // 16
    header = f"P6\n{width} {height}\n255\n".encode()
    if stream.read(len(header)) != header:
        raise ValueError("Missing or malformed P6 frame")
    pixels = stream.read(width * height * 3)
    if len(pixels) != width * height * 3:
        raise ValueError("Truncated P6 data")
    return hashlib.sha256(header + pixels).digest()


def loop(probe, guest, width, frames):
    hashes = []
    with subprocess.Popen([probe, "--stream", str(frames + 1), guest], stdout=subprocess.PIPE) as process:
        try:
            for _ in range(frames + 1):
                hashes.append(read_frame(process.stdout, width))
            if process.stdout.read(1) or process.wait(timeout=30):
                raise ValueError("Expected exactly one loop and the first frame")
        finally:
            if process.poll() is None:
                process.kill()
    if len(set(hashes[:-1])) != frames or hashes[0] != hashes[-1]:
        raise ValueError("Frame sequence failed the uniqueness or rollover check")
    return hashes


def verify(probe, directory, width=960, frames=180):
    guest = directory / "copperwing.xex"
    reference = directory / "direct.xex"
    checkpoint = directory / "restored.ppm"
    guest.write_bytes(build(width, frames))
    reference.write_bytes(build(width, frames, ring=False))
    hashes = loop(probe, guest, width, frames)
    if hashes != loop(probe, reference, width, frames):
        raise ValueError("Ring and direct presentation differ")
    middle = frames // 2
    subprocess.run([probe, "--replay", str(middle), guest, checkpoint], check=True, timeout=120)
    if hashlib.sha256(checkpoint.read_bytes()).digest() != hashes[middle - 1]:
        raise ValueError("Stream and replay disagree")
    print(
        f"{frames} distinct frames match on both submission paths, exact rollover and matching checkpoint capture"
    )
    print("First frame SHA-256", hashes[0].hex())


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporary:
        verify(Path(sys.argv[1]).resolve(), Path(temporary))
