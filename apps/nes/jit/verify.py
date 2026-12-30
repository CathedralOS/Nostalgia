"""Compare one ROM across reference, burst, decoded and native execution."""
import argparse
import ctypes
import os
from pathlib import Path
import shutil
import statistics
import subprocess
import tempfile
import time


def run(args, tier, check, directory):
    pack = tempfile.mkdtemp(dir=directory) if tier == 2 else directory
    command = [
        str(args.runner), str(tier), str(args.warm), str(args.frames),
        str(args.render), str(int(check)), str(args.pads), str(args.image),
        args.omega, pack, args.cache or directory,
    ]
    start = time.perf_counter()
    cycles = ctypes.c_ulonglong()
    warm_cycles = ctypes.c_ulonglong()
    with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) as process:
        if args.cpu is not None:
            kernel = ctypes.WinDLL("kernel32", use_last_error=True)
            handle = ctypes.c_void_p(int(process._handle))
            if not kernel.SetProcessAffinityMask(handle, ctypes.c_size_t(1 << args.cpu)):
                raise ctypes.WinError(ctypes.get_last_error())
        lines = []
        for line in process.stdout:
            lines.append(line)
            if line.strip() == "measuring" and args.cpu is not None:
                if not kernel.QueryProcessCycleTime(handle, ctypes.byref(warm_cycles)):
                    raise ctypes.WinError(ctypes.get_last_error())
        output = "".join(lines)
        process.wait()
        if args.cpu is not None and not kernel.QueryProcessCycleTime(handle, ctypes.byref(cycles)):
            raise ctypes.WinError(ctypes.get_last_error())
    elapsed = time.perf_counter() - start
    if process.returncode:
        raise SystemExit(output)
    lines = output.splitlines()
    report = next(line for line in lines if line.startswith("slot="))
    data = {
        key: int(value)
        for line in lines if line.startswith(("ticks=", "compile_ticks="))
        for key, value in (item.split("=") for item in line.split())
    }
    if tier == 2 and not data["native_ops"]:
        raise SystemExit("No native instructions retired. Check warmup, compiler and ROM.\n" + output)
    if tier == 1 and not data["cached_ops"]:
        raise SystemExit("No cached instructions retired.\n" + output)
    if tier == 2 and getattr(args, "expect_hit", None) is not None:
        if data["cache_hit"] != args.expect_hit:
            raise SystemExit(f"Unexpected cache result {output}")
    if tier == 2 and getattr(args, "expect_profile", None) is not None:
        if data["profile_hit"] != args.expect_profile:
            raise SystemExit(f"Unexpected profile result {output}")
    if tier == 2 and getattr(args, "require_links", False) and not data["links"]:
        raise SystemExit(f"No compiled transfers {output}")
    seconds = data["ticks"] / data["hz"]
    build = data.get("compile_ticks", 0) / data["hz"]
    cpu = f" parent_Mcycles={cycles.value / 1e6:.3f}" if args.cpu is not None else ""
    if warm_cycles.value:
        cpu += f" measured_Mcycles={(cycles.value - warm_cycles.value) / 1e6:.3f}"
    print(f"tier={tier} audit={int(check)} run={seconds:.4f}s build={build:.4f}s{cpu} "
          f"process={elapsed:.4f}s hit={data.get('cache_hit', 0)} "
          f"profile={data.get('profile_hit', 0)} links={data['links']} cached={data['cached_ops']} native={data['native_ops']}", flush=True)
    return report, data["digest"], seconds


def test_image(directory):
    """NROM with an eight-op loop, a repeated zero-page cell and a finite branch."""
    program = bytearray(32768)
    # SEI, enable rendering, clear carry, reset $42.
    setup = bytes.fromhex("78 a9 18 8d 01 20 18 a9 00 85 42")
    # LDA, ORA, AND, EOR, ADC, SBC, STA, CMP, BNE to loop head.
    loop = bytes.fromhex("a5 42 09 00 29 ff 49 00 69 02 e9 00 85 42 c9 78 d0 ee")
    # X=1 makes $ff,X wrap to $00. DEY and DEX terminate separate loops.
    indexed = bytes.fromhex("a2 01 a0 80 b5 ff 69 01 95 ff 88 d0 f7")
    countdown = bytes.fromhex("a2 00 ca d0 fd a0 00 c8 d0 fd a2 00 e8 d0 fd")
    # Enter through a JMP. The first prefix stops at eight instructions.
    # A forward branch and a non-looping JMP exercise both one-shot exits.
    prefix = bytes.fromhex("a6 42 8a 18 69 01 a8 84 43 a4 43 98")
    forward = bytes.fromhex("aa 86 44 38 b0 02 a9 80")
    seed = setup + loop + indexed + countdown
    entry = len(seed) + 3
    jump = bytes([0x4c, entry, 0x80])
    # Jump over a pair of NOPs so the forward branch has its own entry.
    link = bytes([0x4c, entry + len(prefix) + 5, 0x80, 0xea, 0xea])
    code = seed + jump + prefix + link + forward + bytes.fromhex("4c 01 80")
    program[:len(code)] = code
    program[-6:] = bytes.fromhex("00 80") * 3
    image = Path(directory) / "loop.nes"
    image.write_bytes(b"NES\x1a\x02\x01" + bytes(10) + program + bytes(8192))
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runner", type=Path)
    parser.add_argument("image", type=Path, nargs="?", help="omit for the built-in NROM loop")
    parser.add_argument("--cache", type=Path, help="trusted private cache root, temporary by default")
    parser.add_argument("--omega", default=shutil.which("omega"))
    parser.add_argument("--pads", type=Path, default=Path("tests/nes/fleet/run.pads"))
    parser.add_argument("--render", type=int, choices=(0, 1), default=0)
    parser.add_argument("--warm", type=int, default=480)
    parser.add_argument("--frames", type=int, default=500)
    parser.add_argument("--pairs", type=int, default=0, help="balanced forward/reverse rounds after parity")
    parser.add_argument("--cpu", type=int, help="pin to a Windows logical CPU and report parent process cycles")
    args = parser.parse_args()
    if args.cpu is not None and (os.name != "nt" or not 0 <= args.cpu < ctypes.sizeof(ctypes.c_size_t) * 8):
        parser.error("--cpu needs a Windows logical processor index in the current affinity mask")
    if not args.omega or args.warm <= 0 or args.frames <= 0 or args.pairs < 0:
        parser.error("Supply an Omega compiler, positive warmup and frames, and nonnegative pairs")
    args.runner = args.runner.resolve(strict=True)
    args.omega = str(Path(args.omega).resolve(strict=True))
    if args.cache:
        args.cache = args.cache.resolve()
        args.cache.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="nes-jit-") as directory:
        if args.image is None:
            args.image = test_image(directory)
        expected, digest, _ = run(args, 3, True, directory)
        for tier in (0, 1, 2):
            report, actual, _ = run(args, tier, True, directory)
            if (report, actual) != (expected, digest):
                raise SystemExit(f"Tier {tier} mismatch at digest {actual} vs {digest}\n{report}\n{expected}")
        print(f"Parity passed. Digest {digest}\n{expected}")
        args.expect_hit = True
        args.expect_profile = True
        timings = [[], [], []]
        for pair in range(args.pairs):
            for tier in ((2, 1, 0, 0, 1, 2) if pair % 2 else (0, 1, 2, 2, 1, 0)):
                report, _, seconds = run(args, tier, False, directory)
                if report != expected:
                    raise SystemExit(f"Tier {tier} endpoint changed during benchmark")
                timings[tier].append(seconds)
        if args.pairs:
            for tier, samples in enumerate(timings):
                print(f"tier={tier} measured_fps={args.frames / statistics.mean(samples):.2f}")


if __name__ == "__main__":
    main()
