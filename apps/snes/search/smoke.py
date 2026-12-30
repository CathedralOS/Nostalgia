"""Exercise native SNES search and rollback using a generated LoROM."""
from pathlib import Path
import subprocess
import argparse
import tempfile


def cartridge(path, program, table=0):
    image = bytearray(32768)
    image[:len(program)] = program
    image[0x100:0x102] = table.to_bytes(2, "little")
    image[0x7FD5:0x7FD9] = bytes([0x20, 2, 5, 1])  # LoROM, 2 KiB battery RAM
    image[0x7FFC:0x7FFE] = bytes([0, 0x80])
    path.write_bytes(image)


def main(executable, folder, omega):
    rom = folder / "pad.sfc"
    tape = folder / "warm.sgc"
    tape.write_text("SGC1 32076\n1 0000 0000\npower\n3 0000 0000\n", encoding="ascii")
    # Repeatedly latch pad one and store B in WRAM[0]. An earlier branch
    # holding B must not leave its sticky SRAM bit set in the next trial.
    cartridge(rom, bytes.fromhex(
        "78 a9 01 8d 16 40 9c 16 40 ad 16 40 29 01 "
        "0f 00 00 70 8f 00 00 70 85 00 4c 01 80"))

    def run(mode, threads, count=33, fields=2, offset=0, status=0, cache=None, share=False, warm=2):
        command = [executable, mode, count, fields, threads, warm, offset, tape, rom]
        with tempfile.TemporaryDirectory(dir=folder) as directory:
            if mode in ("tier2", "verify2"):
                command.extend([omega, Path(directory).resolve()])
                if cache:
                    command.extend(["--pack-cache", cache])
            if share:
                command.append("--share-prefix")
            result = subprocess.run(list(map(str, command)), capture_output=True, text=True, timeout=120)
        if result.returncode != status:
            raise RuntimeError((command, result.returncode, result.stdout, result.stderr))
        return dict(word.split("=", 1) for word in result.stdout.split()) if not status else {}

    expected = None
    for mode in ("full", "compact", "tier1", "verify"):
        for threads in (1, 4):
            row = run(mode, threads)
            signature = tuple(row[key] for key in ("best_ticket", "buttons", "score", "lowest", "digest"))
            if expected is None:
                expected = signature
            if (signature != expected or signature[:4] != ("1", "49408", "1", "0")
                    or "dispatch_ticks" not in row or row["completed"] != "33" or row["mismatches"] != "0"
                    or (int(row["tier1_ops"]) > 0) != (mode in ("tier1", "verify"))
                    or row["verified"] != ("33" if mode == "verify" else "0")
                    or row["compact"] != ("0" if mode == "full" else "1")):
                raise RuntimeError(row)
    diagnostic = run("profile", 1)
    if (diagnostic["digest"] != expected[-1] or diagnostic["completed"] != "33"
            or diagnostic["mismatches"] != "0" or int(diagnostic["sound_cycles"]) <= 0
            or int(diagnostic["timed_windows"]) != 66 or int(diagnostic["dsp_median_permille"]) > 1001
            or diagnostic["errors"] != "0" or diagnostic["skipped"] != "0"
            or not 0 < int(diagnostic["sampled"]) <= int(diagnostic["sound_cycles"])
            or min(int(diagnostic[key]) for key in ("apu", "dsp")) <= 0
            or int(diagnostic["steps"]) < 66 or diagnostic["port_cycles"] != "0"):
        raise RuntimeError(diagnostic)
    run("profile", 2, status=2)
    run("compact", 1, offset=131072, status=2)
    run("compact", 1, count=4097, status=2)
    run("compact", 1, fields=0, status=2)
    run("compact", 0, status=2)
    # Read B while strobe is still high. Sharing up to the falling
    # edge would commit the first ticket's live bit for all candidates.
    cartridge(rom, bytes.fromhex("ea a9 01 8d 16 40 ad 16 40 29 01 85 10 80 fe"))
    high = run("verify", 2, count=8, offset=16, share=True, warm=0)
    if (high["score"] != "1" or high["lowest"] != "0" or high["mismatches"] != "0"
            or int(high["prefix_cycles"]) == 0):
        raise RuntimeError(high)
    held = run("verify", 2, count=8, offset=16, share=True)
    if held["prefix_cycles"] != "0" or held["mismatches"] != "0":
        raise RuntimeError(held)

    # A port-heavy branch forces audio synchronization inside CPU steps.
    cartridge(rom, bytes.fromhex("a9 01 8d 40 21 ad 41 21 85 10 4c 00 80"))
    audio = run("profile", 1, count=4, offset=16)
    if (audio["digest"] != run("compact", 1, count=4, offset=16)["digest"]
            or min(int(audio[key]) for key in ("reads", "writes", "port_cycles", "ports")) <= 0
            or int(audio["port_cycles"]) > int(audio["sound_cycles"])):
        raise RuntimeError(audio)

    # No controller observation. Resume before the final step, including
    # the partially executed sound instruction and the original PCM cursor.
    shared = run("verify", 2, count=4, offset=16, share=True)
    if (shared["digest"] != audio["digest"] or shared["verified"] != "4"
            or int(shared["prefix_cycles"]) < 300000 or shared["mismatches"] != "0"):
        raise RuntimeError(shared)

    # Switch from emulation to native mode. Call a 16-bit WRAM increment
    # subroutine in a loop, crossing refresh and field boundaries.
    cartridge(rom, bytes.fromhex(
        "78 18 fb c2 30 a2 00 00 20 10 80 e8 80 fa ea ea "
        "a5 10 18 69 01 00 85 10 60"))
    stack = run("verify", 2, count=8, fields=3, offset=16)
    if (stack["verified"] != "8" or stack["mismatches"] != "0"
            or int(stack["tier1_ops"]) < 100000 or int(stack["tier1_misses"]) < 1):
        raise RuntimeError(stack)

    if omega:
        calls = run("verify2", 4, count=8, fields=3, offset=16)
        if calls["digest"] != stack["digest"] or int(calls["tier2_ops"]) < 1000:
            raise RuntimeError(calls)
        # Require real native execution across widths, subroutines, stacked
        # registers, indexed transfers, flags, branches and deadline exits.
        for program in (
                "a9 80 48 4c 06 80 68 85 10 4c 00 80",
                "78 18 fb c2 30 a2 01 80 da 4c 0c 80 fa e8 86 10 4c 08 80",
                "a5 10 18 69 01 85 10 e8 8a 45 10 85 11 4c 00 80",
                "78 18 fb c2 30 a2 02 00 b5 10 38 e9 03 00 95 10 0a 90 f5 4c 08 80"):
            cartridge(rom, bytes.fromhex(program))
            reference = run("verify", 1, count=8, fields=3, offset=16)
            for mode, workers in (("tier2", 1), ("verify2", 4)):
                row = run(mode, workers, count=8, fields=3, offset=16)
                if (row["digest"] != reference["digest"] or row["mismatches"] != "0"
                        or int(row["tier2_ops"]) < 1000 or int(row["tier2_calls"]) == 0
                        or row["verified"] != ("8" if mode == "verify2" else "0")):
                    raise RuntimeError(row)
        # Decimal arithmetic and wrapped direct-page reads must decline
        # before mutation. Other entries in the loop can still run.
        for program in ("f8 a5 10 18 69 01 85 10 4c 01 80",
                        "a2 01 b5 ff 18 69 01 95 ff 4c 02 80"):
            cartridge(rom, bytes.fromhex(program))
            guarded = run("verify2", 2, count=4, offset=16)
            if (guarded["mismatches"] != "0" or guarded["verified"] != "4"
                    or int(guarded["tier2_calls"]) <= int(guarded["tier2_ops"])):
                raise RuntimeError(guarded)
        # Native loops must cross successor edges without returning to the
        # worker. Exercise both directions, page-cross timing and mode changes.
        for program in ("a2 01 bd ff 00 18 69 01 9d ff 00 4c 02 80",
                        "a9 7f 48 ab ad 00 80 1a 8d 00 80 85 10 4c 04 80",
                        "78 18 fb c2 30 a9 01 00 5b a5 10 2a 6a 85 10 4c 09 80",
                        "78 18 fb a9 01 c2 30 a9 00 80 aa e2 30 e8 86 10 4c 03 80",
                        "a2 00 e8 86 10 d0 fb a9 00 85 11 4c 02 80"):
            cartridge(rom, bytes.fromhex(program))
            chained = run("verify2", 2, count=4, offset=16)
            if (chained["mismatches"] != "0" or chained["verified"] != "4"
                    or int(chained["tier2_links"]) < 100):
                raise RuntimeError(chained)
        # The same generated source must read the current cartridge even
        # when a new process reuses the previous process's compiled pack.
        cache = folder / "images"
        cache.mkdir()
        indexed = bytes.fromhex("a2 01 bd ff 80 85 10 4c 02 80")
        for value, hit in ((43, "0"), (79, "1")):
            cartridge(rom, indexed, value)
            table = run("verify2", 2, count=4, offset=16, cache=cache)
            if (table["score"] != str(value) or table["pack_hit"] != hit
                    or table["mismatches"] != "0" or int(table["tier2_ops"]) < 1000):
                raise RuntimeError(table)

        # The checksum covers the image. Damage must force a fresh build.
        artifact, = cache.iterdir()
        data = bytearray(artifact.read_bytes())
        data[-1] ^= 1
        artifact.write_bytes(data)
        rebuilt = run("verify2", 2, count=4, offset=16, cache=cache)
        if rebuilt["pack_hit"] != "0" or rebuilt["digest"] != table["digest"]:
            raise RuntimeError(rebuilt)

        # The shared cache publishes a replacement alongside the damaged
        # slot. It must be reusable without overwriting another publisher.
        repaired = set(cache.iterdir())
        reused = run("verify2", 2, count=4, offset=16, cache=cache)
        if (len(repaired) != 2 or artifact.read_bytes() != data
                or reused["pack_hit"] != "1" or reused["digest"] != table["digest"]
                or set(cache.iterdir()) != repaired):
            raise RuntimeError(reused)

        # Native width changes the emitted source and cache key. Consume
        # the high byte so a one-byte table implementation cannot pass.
        cartridge(rom, bytes.fromhex(
            "18 fb c2 20 a2 01 bd ff 80 85 10 4c 06 80"), 0x9581)
        wide = run("verify2", 2, count=4, offset=17, cache=cache)
        if (wide["pack_hit"] != "0" or wide["mismatches"] != "0" or wide["score"] != "149"
                or len(set(cache.iterdir()) - repaired) != 1 or int(wide["tier2_ops"]) < 1000):
            raise RuntimeError(wide)

        # Single-op polling loop needs no compiler or image.
        cartridge(rom, bytes.fromhex("80 fe"))
        fallback = run("verify2", 2, count=4)
        if (fallback["verified"] != "4" or fallback["tier2_ops"] != "0"
                or fallback["tier2_slots"] != "0" or fallback["mismatches"] != "0"):
            raise RuntimeError(fallback)

    cartridge(rom, bytes([0xDB]))  # STP during warm-up
    run("verify", 2, status=3)
    tape.write_text("invalid", encoding="ascii")
    cartridge(rom, bytes.fromhex("80 fe"))
    run("compact", 1, status=3)
    print("SNES branch search smoke passed")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporary:
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument("executable", type=Path)
        parser.add_argument("--omega", type=Path)
        options = parser.parse_args()
        main(options.executable, Path(temporary), options.omega.resolve(strict=True) if options.omega else None)
