"""Run a frozen local Dreamcast inventory through chd_probe, one process per image."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

from field import capture, png


PROFILE = ["--gdrom-g2apro-zero-pad-extended", "--with-flash", "--dump-field"]
ENTRY = re.compile(
    r"Dreamcast direct entry\. Retired=(0x\w+) PC=(0x\w+)"
    r"(?: opcode=(0x\w+) address=(0x\w+))? (.+)"
)


def identify(path):
    with path.open("rb") as stream:
        header = stream.read(124)
    if (len(header) != 124 or header[:8] != b"MComprHD" or
            int.from_bytes(header[8:12], "big") != 124 or int.from_bytes(header[12:16], "big") != 5):
        return "invalid header", ""
    return "v5", header[84:104].hex()


def inventory(library, destination):
    paths = sorted((path for path in library.iterdir()
                    if path.suffix.casefold() == ".chd" and path.is_file()),
                   key=lambda path: path.name.casefold())
    if not paths:
        raise ValueError("no CHD images found")
    with destination.open("x", newline="", encoding="utf8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["image", "bytes", "header_status", "chd_sha1", "disc",
                         "revision", "demo_tag", "unlicensed_tag"])
        for path in paths:
            size = 0
            try:
                size = path.stat().st_size
                status, digest = identify(path)
            except OSError:
                status, digest = "unreadable", ""
            disc = re.search(r"\(Disc (\d+)", path.name, re.I)
            revision = re.search(r"\(Rev ([^)]+)", path.name, re.I)
            writer.writerow([path.name, size, status, digest, disc[1] if disc else "",
                             revision[1] if revision else "", int("(Demo" in path.name),
                             int("(Unl)" in path.name)])


def describe(output):
    lines = output.splitlines()
    entry = next((ENTRY.fullmatch(line) for line in reversed(lines)
                  if line.startswith("Dreamcast direct entry.")), None)
    if not entry:
        if len(lines) >= 2 and lines[-1] == "Failed to inspect CHD":
            return {"stop": "rejected", "detail": lines[-2][:200]}
        return {"stop": "no entry", "detail": lines[-1][:200] if lines else ""}
    retired, pc, opcode, address, reason = entry.groups()
    stop = reason.split(" at PC=")[0]
    if stop == "bus fault":
        stop += " " + address
    elif stop == "unsupported instruction":
        stop += " " + opcode
    result = dict(stop=stop, retired=int(retired, 16), pc=pc, opcode=opcode,
                  address=address, reason=reason)
    if reason == "unsupported instruction" and opcode == "0x0000":
        registers = re.search(
            r"^Dreamcast GD-ROM services enabled\..* unhandled R4=(0x[\da-fA-F]+)"
            r" R5=0x[\da-fA-F]+ R6=(0x[\da-fA-F]+) R7=(0x[\da-fA-F]+)", output, re.M)
        if registers:
            argument, group, selector = (int(word, 16) for word in registers.groups())
            result["gd_group"] = group
            result["gd_selector"] = selector
            if group == selector == 0:
                result["gd_command"] = argument
    return result


def observe(output, destination):
    if not re.search(r"^Dreamcast scanout width=", output, re.M):
        return {"field": "unavailable"}
    try:
        size, pixels = capture(output.splitlines())
    except ValueError:
        return {"field": "incomplete"}
    if pixels == pixels[:4] * (size[0] * size[1]):
        return {"field": "uniform", "size": size}
    temporary = destination.with_suffix(".png.tmp")
    temporary.write_bytes(png(size, pixels))
    temporary.replace(destination)
    return {"field": "candidate", "size": size,
            "argb_sha256": hashlib.sha256(pixels).hexdigest()}


def launch_profile(args):
    profile = PROFILE.copy()
    if args.with_zero_sq:
        profile.insert(-1, "--with-zero-sq")
    if args.with_romfont:
        profile.insert(-1, "--with-romfont")
    return profile


def probe_image(args, row, destination):
    path = args.library / row["image"]
    try:
        status, digest = identify(path)
        if status != row["header_status"] or digest != row["chd_sha1"] or (
                path.stat().st_size != int(row["bytes"])):
            return {"stop": "image changed"}
    except OSError as error:
        return {"stop": "unreadable", "detail": type(error).__name__}
    if status != "v5":
        return {"stop": status}
    # The probe emits thousands of short writes per field. A pipe can stall
    # the child behind the reader under load, skewing host timeout results.
    with tempfile.TemporaryFile(dir=destination.parent) as stream:
        try:
            result = subprocess.run([args.probe, path, str(args.steps), *launch_profile(args)],
                                    stdout=stream, stderr=subprocess.STDOUT,
                                    timeout=args.timeout)
        except subprocess.TimeoutExpired:
            return {"stop": "timeout"}
        stream.seek(0)
        output = stream.read().decode("utf8", errors="replace")
    report = describe(output)
    report["exit"] = result.returncode
    if result.returncode and report["stop"] != "rejected":
        report["stop"] = "probe error"
    elif report["stop"] not in ("no entry", "rejected"):
        report.update(observe(output, destination.with_suffix(".png")))
    return report


def save(path, report):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(report, indent=2) + "\n", encoding="utf8")
    temporary.replace(path)


def execute(args, row, destination):
    result = probe_image(args, row, destination)
    save(destination, {"image": row["image"], **result})
    if result.get("field") != "candidate":
        destination.with_suffix(".png").unlink(missing_ok=True)
    return result["stop"]


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def configure(args):
    settings = dict(probe=fingerprint(args.probe), inventory=fingerprint(args.inventory),
                    steps=args.steps, timeout=args.timeout, profile=launch_profile(args), input=[])
    library = args.probe.with_name("chdr.dll")
    if library.is_file():
        settings["chdr"] = fingerprint(library)
    args.out.mkdir(parents=True, exist_ok=True)
    config = args.out / "run.json"
    if config.exists():
        if json.loads(config.read_text(encoding="utf8")) != settings:
            raise ValueError("run settings changed, choose a new output directory")
    elif any(args.out.iterdir()):
        raise ValueError("expected an empty output directory")
    else:
        save(config, settings)


def read_settings(path, inventory_path):
    settings = json.loads((path / "run.json").read_text(encoding="utf8"))
    if fingerprint(inventory_path) != settings["inventory"]:
        raise ValueError("inventory changed")
    return settings


def run(args, rows):
    if args.previous:
        read_settings(args.previous, args.inventory)
    configure(args)
    pending = []
    for index, row in enumerate(rows):
        if args.match and not re.search(args.match, row["image"], re.I):
            continue
        path = args.out / f"{index:05}.json"
        if args.previous:
            previous = args.previous / path.name
            if not previous.exists():
                continue
            before = json.loads(previous.read_text(encoding="utf8"))
            if before["image"] != row["image"]:
                raise ValueError(f"unexpected result at {previous}")
            if before["stop"] not in args.stop:
                continue
        if not path.exists() or args.retry:
            pending.append((row, path))
    print(f"Running {len(pending)} of {len(rows)} images", flush=True)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures = [pool.submit(execute, args, row, path) for row, path in pending]
        try:
            for count, future in enumerate(as_completed(futures), 1):
                stop = future.result()
                if count % 25 == 0 or count == len(pending):
                    print(f"{count}/{len(pending)} latest stop {stop}", flush=True)
        finally:
            for future in futures:
                future.cancel()


def report(args, rows):
    settings = read_settings(args.out, args.inventory)
    print("Launch profile", *settings["profile"])
    stops, fields = Counter(), Counter()
    for index, row in enumerate(rows):
        path = args.out / f"{index:05}.json"
        if path.exists():
            result = json.loads(path.read_text(encoding="utf8"))
            if result["image"] != row["image"]:
                raise ValueError(f"unexpected result at {path}")
            stop = result["stop"]
            if "gd_command" in result:
                stop = f"GD-ROM command {result['gd_command']}"
            elif "gd_selector" in result:
                stop = f"GD-ROM group {result['gd_group']} selector {result['gd_selector']}"
            elif stop == "rejected":
                stop += " " + result["detail"]
            stops[stop] += 1
            fields[result.get("field", "no observation")] += 1
    print(f"{sum(stops.values())}/{len(rows)} images observed, {args.out}")
    for counts in (fields, stops):
        for name, count in counts.most_common():
            print(f"{count:5}  {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    catalog = actions.add_parser("inventory")
    catalog.add_argument("--library", required=True, type=Path)
    catalog.add_argument("--inventory", required=True, type=Path)
    runner = actions.add_parser("run")
    runner.add_argument("--probe", required=True, type=Path)
    runner.add_argument("--library", required=True, type=Path)
    runner.add_argument("--steps", type=int, default=65_000_000)
    runner.add_argument("--jobs", type=int, default=2)
    runner.add_argument("--timeout", type=int, default=180)
    runner.add_argument("--match", help="case-insensitive image name regex")
    runner.add_argument("--previous", type=Path, help="select a cohort from a previous run")
    runner.add_argument("--stop", action="append", help="exact previous stop, repeat to include more")
    runner.add_argument("--with-zero-sq", action="store_true",
                        help="start with both SH-4 store queues cleared before direct entry")
    runner.add_argument("--with-romfont", action="store_true",
                        help="install the synthetic ROM font vector without glyph data")
    runner.add_argument("--retry", action="store_true")
    for command in (runner, actions.add_parser("report")):
        command.add_argument("--out", type=Path, required=True)
        command.add_argument("--inventory", type=Path, required=True)
    args = parser.parse_args()
    if args.action == "inventory":
        inventory(args.library, args.inventory)
        return
    with args.inventory.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if not rows or any(not row["image"] or Path(row["image"]).name != row["image"]
                       for row in rows):
        parser.error("expected an inventory of local filenames")
    if args.action == "run":
        if not 0 < args.steps <= 0xFFFFFFFF or min(args.jobs, args.timeout) < 1:
            parser.error("expected a positive 32-bit budget, worker count and timeout")
        if bool(args.previous) != bool(args.stop):
            parser.error("use --previous and --stop together")
        if args.previous and args.previous.resolve() == args.out.resolve():
            parser.error("choose a separate output directory for the new run")
        args.probe = args.probe.resolve(strict=True)
        run(args, rows)
    report(args, rows)


if __name__ == "__main__":
    main()
