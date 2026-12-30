"""Exercise kernel imports through linked PPC calls in a fresh XEX."""

from pathlib import Path
import subprocess
import sys
import tempfile

from ..copperwing.guest import Code, ENTRY, d_form, words
from ..xex import pack_guest


def guest(last):
    code = Code()
    imports = {}

    def argument(register, immediate=0, base=0):
        code.emit(d_form(14, register, base, immediate))

    def call(ordinal):
        index = len(imports)
        _, _, thunk = imports.setdefault(ordinal, (ordinal, 0x1400 + 4 * index, 0x1500 + 16 * index))
        code.emit(0x48000001 | (thunk - ENTRY - 4 * len(code.data)))

    argument(3)
    argument(4, 4097)
    argument(5, 4)
    call(0xB9)
    argument(14, base=3)
    argument(4, 64)
    argument(5, 12345)
    call(0x126)
    argument(3, base=14)
    if last == 0x11A:
        argument(4, 4, 14)
        argument(5, 64)
    elif last == 0xBD:
        argument(3)
        argument(4, base=14)
        call(last)
        argument(3, base=14)
        last = 0xC5
    elif last == 0x126:
        argument(4, 3)
    call(last)
    code.emit(0x44000002)
    return pack_guest(words(*code.data).ljust(0x700, b"\0"), imports=list(imports.values()))


def verify(probe, path):
    for ordinal, expected in [
        (0xC5, 8192),
        (0xBF, 1),
        (0x11B, 16),
        (0x11A, 62),
        (0xBD, 0),
        (0x126, None),
        (0xFFF, None),
    ]:
        path.write_bytes(guest(ordinal))
        result = subprocess.run([probe, path], text=True, capture_output=True, timeout=45)
        status = {0x126: 11, 0xFFF: 11}.get(ordinal, 0)
        assert result.returncode == status, (ordinal, result)
        if expected is not None:
            assert str(expected) == result.stdout.split("r3 ")[-1].split()[0], (ordinal, result)
    print("Kernel XEX allocation, validity, fill, compares, release and bad calls passed")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        verify(Path(sys.argv[1]).resolve(), Path(folder) / "kernel.xex")
