"""Integration checks for the native cache. Mutate only a private test directory."""
import argparse
import sys
from pathlib import Path
import tempfile

sys.dont_write_bytecode = True
from verify import run, test_image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runner", type=Path)
    parser.add_argument("--omega", required=True, type=Path)
    args = parser.parse_args()
    args.runner = args.runner.resolve(strict=True)
    args.omega = str(args.omega.resolve(strict=True))
    args.cpu, args.warm, args.frames, args.render = None, 10, 30, 0
    args.pads = Path("tests/nes/fleet/run.pads")
    with tempfile.TemporaryDirectory(prefix="mos-pack-") as directory:
        args.cache = Path(directory) / "cache"
        args.image = test_image(directory)
        expected = run(args, 3, True, directory)[:2]

        def check(hit, profile=None):
            args.expect_hit = hit
            args.expect_profile = hit if profile is None else profile
            if run(args, 2, True, directory)[:2] != expected:
                raise SystemExit("Cached execution diverged")

        check(False)
        check(True)
        entry, = (p for p in args.cache.iterdir() if not p.suffix)
        records, = args.cache.glob("*.profile")
        records.write_bytes(b"truncated")
        check(True, False)
        check(True)
        # A restored profile should be enough to start with zero warmup.
        args.warm, args.frames = 0, 40
        check(True)
        args.warm, args.frames = 10, 30
        image = bytearray(entry.read_bytes())
        image[-1] ^= 1
        entry.write_bytes(image)
        check(False, True)
        check(True)
        other, = [p for p in args.cache.iterdir() if p != entry and not p.suffix]
        other.write_bytes(b"partial")
        check(False, True)
        check(True)
        # Change a lifted immediate while keeping the ROM path fixed.
        rom = args.image.read_bytes()
        changed = rom.replace(bytes.fromhex("b5 ff 69 01"), bytes.fromhex("b5 ff 69 02"))
        if changed == rom:
            raise SystemExit("Test instruction missing")
        args.image.write_bytes(changed)
        expected = run(args, 3, True, directory)[:2]
        check(False)
        check(True)
        # Link two direct transfers with the same zero-page read/write
        # layout. The second block consumes the first block's stored value.
        code = bytes.fromhex("78 a9 18 8d 01 20 4c 0b 80 ea ea "
                             "a5 42 69 01 85 42 4c 16 80 ea ea "
                             "a5 42 49 55 85 42 4c 01 80")
        args.image.write_bytes(rom[:16] + code + rom[16 + len(code):])
        expected = run(args, 3, True, directory)[:2]
        args.require_links = True
        check(False)
        check(True)
        # Different layouts must write through before the target loads.
        # With X=1, $ff,X aliases $00. The target reads it as a plain
        # zero-page operand and writes a different cell.
        code = bytes.fromhex("78 a9 18 8d 01 20 a2 01 4c 0d 80 ea ea "
                             "b5 ff 69 01 95 ff 4c 18 80 ea ea "
                             "a5 00 49 55 85 42 4c 01 80")
        args.image.write_bytes(rom[:16] + code + rom[16 + len(code):])
        expected = run(args, 3, True, directory)[:2]
        check(False)
        check(True)
        # A changing index and overlapping absolute loads and stores.
        # The loop itself is the sole candidate for native execution.
        args.require_links = False
        code = bytes.fromhex("78 a9 18 8d 01 20 a2 00 a0 00 "
                             "a9 5a 99 00 02 bd 00 02 9d 01 03 e8 c8 d0 f1 "
                             "4c 01 80")
        args.image.write_bytes(rom[:16] + code + rom[16 + len(code):])
        expected = run(args, 3, True, directory)[:2]
        check(False)
        check(True)
        code = bytes.fromhex("78 a9 18 8d 01 20 a9 80 85 42 a2 00 a0 00 "
                             "e8 e0 7f d0 fb c8 c4 42 d0 fb 4c 01 80")
        args.image.write_bytes(rom[:16] + code + rom[16 + len(code):])
        expected = run(args, 3, True, directory)[:2]
        args.require_links = True
        check(False)
        check(True)
        print("Profile, pack, corruption, zero-warmup, RAM and compiled link checks passed.")


if __name__ == "__main__":
    main()
