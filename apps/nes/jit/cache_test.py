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

        def check(hit):
            args.expect_hit = hit
            if run(args, 2, True, directory)[:2] != expected:
                raise SystemExit("Cached execution diverged")

        check(False)
        check(True)
        entry, = args.cache.iterdir()
        image = bytearray(entry.read_bytes())
        image[-1] ^= 1
        entry.write_bytes(image)
        check(False)
        check(True)
        other, = [p for p in args.cache.iterdir() if p != entry]
        other.write_bytes(b"partial")
        check(False)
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
        print("Cache reuse, damage, truncation and code invalidation checks passed.")


if __name__ == "__main__":
    main()
