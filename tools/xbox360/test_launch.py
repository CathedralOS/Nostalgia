"""Check real file I/O and precise stops with a built xbox360_probe."""

from pathlib import Path
import struct
import subprocess
import sys
import tempfile

from xex import HEADER_SIZE, IMAGE_BASE, ENTRY_OFFSET, pack_guest, stack_guest


def verify(probe: Path, directory: Path) -> None:
    guest = directory / "launch.xex"

    def expect(image: bytes, code: int, fragment: str) -> None:
        guest.write_bytes(image)
        result = subprocess.run([probe, guest], capture_output=True, text=True, timeout=20)
        message = result.stdout + result.stderr
        if result.returncode != code or fragment not in message:
            raise AssertionError((code, fragment, result.returncode, message))

    for basic in [False, True]:
        image = pack_guest(stack_guest(), basic=basic)
        expect(image, 0, f"sc retired 7 PC {IMAGE_BASE + ENTRY_OFFSET + 28}")
        expect(image, 0, "r3 42")
        expect(image[:-1], 8, "unsupported XEX")
        for offset, value in [
            (0x34, 7),
            (0x210, 0),
            (HEADER_SIZE + 60, 0xFFFFFFFF),
            (HEADER_SIZE + 0x98 + 224 + 36, 0),
        ]:
            invalid = bytearray(image)
            struct.pack_into(">I", invalid, offset, value)
            expect(invalid, 8, "unsupported XEX")
        encrypted = bytearray(image)
        encrypted[0x65] = 1
        expect(encrypted, 6, "Encrypted")
    # A valid import record references a word in the mapped image.
    linked = bytearray(pack_guest(stack_guest()))
    struct.pack_into(">I", linked, 20, 6)
    struct.pack_into(">II", linked, 64, 0x103FF, 0x400)
    struct.pack_into(">III8s", linked, 0x400, 64, 8, 1, b"xam.xex")
    struct.pack_into(">I", linked, 0x414, 44)
    struct.pack_into(">HHI", linked, 0x438, 0, 1, IMAGE_BASE + ENTRY_OFFSET)
    expect(linked, 7, "imports")
    linked[0x43F] = 1
    expect(linked, 8, "unsupported XEX")
    # Malformed bindings fail at load. Unused ordinals may remain unresolved.
    stub = stack_guest().ljust(128, b"\0")
    slot = ENTRY_OFFSET + 48
    thunk = ENTRY_OFFSET + 64
    video = pack_guest(stub, imports=[(0x1C3, slot, thunk)])
    expect(video, 0, "r3 42")
    expect(pack_guest(stub, imports=[(0x1C3, slot, 0x800)]), 7, "imports")
    short_section = bytearray(video)
    struct.pack_into("<I", short_section, HEADER_SIZE + 0x98 + 224 + 8, 72)
    expect(short_section, 7, "imports")
    for offset in (0x40C, HEADER_SIZE + slot + 3, HEADER_SIZE + thunk):
        invalid = bytearray(video)
        invalid[offset] ^= 1
        expect(invalid, 7, "imports")
    expect(pack_guest(stub, imports=[(0x1C4, slot, thunk)]), 0, "r3 42")
    expect(pack_guest(stub, imports=[(0x1C3, slot, thunk), (0x1C3, slot + 4, thunk + 16)]), 7, "imports")
    expect(pack_guest(stub, imports=[(0x1C3, slot, thunk), (0x1B6, slot + 4, thunk + 8)]), 7, "imports")
    # 768 records, descending thunk PCs, equal ordinals in different libraries.
    pairs = [(index + 1, 0x1200 + 4 * index, 0x4000 - 16 * index) for index in range(383)]

    def call(target):
        return struct.pack(">II", 0x48000001 | (target - ENTRY_OFFSET), 0x44000002).ljust(0x4000, b"\0")

    title = [(0x1CF, 0x1900, 0x4100)]
    expect(pack_guest(call(0x4100), imports=pairs, xam=title), 0, f"r3 {0x4E535447}")
    expect(pack_guest(call(0x4000), imports=pairs, xam=title), 11, "xboxkrnl.exe ordinal 1")
    expect(pack_guest(call(0x4100), imports=pairs, xam=[(1, 0x1900, 0x4100)]), 11, "xam.xex ordinal 1")
    expect(pack_guest(call(0x4100), imports=pairs, xam=title + [(2, 0x1904, 0x4110)]), 7, "imports")
    expect(pack_guest(call(0x4100), imports=pairs, xam=[(0x1CF, 0x1900, 0x4000)]), 7, "imports")
    expect(pack_guest(bytes.fromhex("80600000")), 12, "access fault retired 0")
    expect(pack_guest(bytes(4)), 11, "unsupported retired 0")
    expect(pack_guest(bytes.fromhex("48000000")), 10, "budget retired 100000")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporary:
        verify(Path(sys.argv[1]).resolve(), Path(temporary))
    print("XEX launch checks passed")
