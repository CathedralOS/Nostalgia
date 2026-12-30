"""PPC application fixture shared by the process and disc checks."""

from pathlib import Path
import subprocess
import sys
import tempfile

from ..copperwing.guest import ENTRY, Code, d_form, words
from ..xex import pack_guest

WORKER = 0x1200
DATA = 0x1800
BASE = 0x82000000


class Program(Code):
    """r31 is the shared data page. r14 holds the virtual buffer."""

    def __init__(self):
        super().__init__()
        self.bindings = {}
        self.emit(0x3D008200, 0x79080020, d_form(14, 31, 8, DATA))

    def set(self, register, value, base=0):
        self.emit(d_form(14, register, base, value))

    def load(self, register, offset, base=31):
        self.emit(d_form(32, register, base, offset))

    def store(self, register, offset, base=31):
        self.emit(d_form(36, register, base, offset))

    def constant(self, register, value):
        self.emit(d_form(15, register, 0, value >> 16), d_form(24, register, register, value & 65535))

    def expect(self, value=0):
        if value >= 32768:
            self.constant(12, value)
            self.emit(0x7C036000)  # cmpw r3,r12
        else:
            self.emit(0x2C030000 | value)
        self.emit(0x41820008, 0)

    def call(self, ordinal, *, check=True):
        index = len(self.bindings)
        _, _, thunk = self.bindings.setdefault(ordinal, (ordinal, 0x1400 + index * 4, 0x1500 + index * 16))
        self.emit(0x48000001 | (thunk - ENTRY - 4 * len(self.data)))
        if check:
            self.expect()

    def pages(self, ordinal, flags, protection=0):
        self.set(3, 0, 31)
        self.set(4, 4, 31)
        self.set(5, 0)
        self.emit(d_form(24, 5, 5, flags))
        self.set(6, protection, 31 if ordinal == 0xE1 else 0)
        self.set(7, 0)
        self.call(ordinal)

    def allocate(self, size=4097):
        self.set(9, 0)
        self.store(9, 0)
        self.constant(9, size)
        self.store(9, 4)
        self.pages(0xCC, 0x3000, 4)
        self.load(14, 0)
        self.load(3, 4)
        self.expect((size + 4095) & ~4095)
        self.load(3, 0, 14)
        self.expect()

    def spawn(self):
        self.set(3, 8, 31)
        self.set(4, 0)
        self.set(5, 12, 31)
        self.set(6, 0)
        self.set(7, WORKER - DATA, 31)
        self.set(8, 0, 31)
        self.set(9, 1)
        self.call(0xD)
        self.load(3, 8)
        self.set(4, 16, 31)
        self.call(0xF5)
        self.load(3, 16)
        self.expect(1)
        self.load(3, 8)
        for register in (4, 5, 6):
            self.set(register, 0)
        self.call(0xFD)
        self.load(3, 8)
        self.call(0xCF)

    def worker(self):
        if ENTRY + len(self.data) * 4 > WORKER:
            raise ValueError("parent too long")
        self.data.extend([0] * ((WORKER - ENTRY) // 4 - len(self.data)))
        self.set(31, 0, 3)
        self.load(14, 0)

    def image(self, payload=b"", *, xam=()):
        code = words(*self.data)
        if len(code) > 0x400:
            raise ValueError("worker too long")
        return pack_guest(
            code.ljust(DATA - ENTRY, b"\0") + payload.ljust(512, b"\0"),
            imports=list(self.bindings.values()),
            xam=xam,
        )


def guest(mode):
    code = Program()
    code.allocate()
    code.spawn()
    code.pages(0xE1, 2, 20)
    code.load(3, 20)
    code.expect(4)
    code.load(3, 4096, 14)
    code.expect(42)
    if mode == "readonly":
        code.store(3, 4096, 14)
    code.set(9, 0)
    code.store(9, 4)
    code.pages(0xDC, 0x8000)
    if mode == "released":
        code.load(3, 4096, 14)
    code.allocate()
    code.load(3, 4096, 14)
    code.expect()
    code.set(3, 42)
    code.emit(0x44000002)
    code.worker()
    code.set(3, 42)
    code.store(3, 4096, 14)
    code.store(3, 0, 1)
    if mode == "return":
        code.emit(0x4E800020)
    else:
        code.call(0x19, check=False)
    return code.image()


def verify(probe, folder):
    path = folder / "worker.xex"
    for mode in ("exit", "return", "readonly", "released"):
        path.write_bytes(guest(mode))
        result = subprocess.run([probe, path], capture_output=True, text=True, timeout=60)
        expected = 0 if mode in ("exit", "return") else 12
        assert result.returncode == expected, (mode, result)
        assert ("r3 42" if expected == 0 else "access fault") in result.stdout, (mode, result)
    print("Worker return, explicit exit, read-only protection, release faults and zero-fill passed")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        verify(Path(sys.argv[1]).resolve(), Path(directory))
