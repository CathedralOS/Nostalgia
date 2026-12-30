"""Synthetic XDVDFS launch fixtures. No commercial content is needed."""

import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

from ..xex import pack_guest, stack_guest
from ..xenos.verify import fixture
from .sweep import launch

MAGIC = b"MICROSOFT*XBOX*MEDIA"


def disc(path, guest, partition=0, sector=40):
    with path.open("wb") as image:
        if os.name == "nt" and sector >= 0x200000:
            subprocess.run(["fsutil", "sparse", "setflag", path], capture_output=True, check=True)
        image.seek(partition + 65536)
        image.write(MAGIC + struct.pack("<II", 36, 2048))
        image.seek(partition + 65536 + 2028)
        image.write(MAGIC)
        image.seek(partition + 36 * 2048)
        image.write(struct.pack("<HHIIBB", 0, 0, sector, len(guest), 0, 11) + b"Default.XEX")
        image.seek(partition + sector * 2048)
        image.write(guest)


def verify(probe, folder):
    target = folder / "test.ISO"
    guest = pack_guest(stack_guest())
    for partition, sector in [(0, 40), (0x02080000, 40), (0x0FD90000, 0x200001)]:
        disc(target, guest, partition, sector)
        run = subprocess.run([probe, target], check=True, text=True, capture_output=True, timeout=40)
        assert f"XGD partition {partition}" in run.stdout and "r3 42" in run.stdout, run
        target.unlink()
    encrypted = bytearray(guest)
    encrypted[0x65] = 1
    disc(target, encrypted)
    stop = launch(probe, target, folder, 30)
    assert stop["launch_code"] == 6 and "retired" not in stop["diagnostic"] and not stop["presented"], stop
    disc(target, b"invalid!" * 32)
    assert launch(probe, target, folder, 30)["launch_code"] == 8
    target.write_bytes(guest)
    assert launch(probe, target, folder, 30)["launch_code"] == 19
    payload = fixture(True, True, True)
    flat = folder / "direct.xex"
    flat.write_bytes(payload)
    disc(target, payload)
    report = launch(probe, target, folder, 30)
    assert (
        report["presented"] and report["frame_sha256"] == launch(probe, flat, folder, 30)["frame_sha256"]
    ), report

    def stream(source):
        return subprocess.check_output([probe, "--stream", "2", source], timeout=30)

    assert stream(flat) == stream(target)
    print("Three disc layouts, >4 GiB extent, encrypted and malformed stops, stream and replay matched")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        verify(Path(sys.argv[1]).resolve(), Path(directory))
