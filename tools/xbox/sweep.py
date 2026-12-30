"""Inventory Xbox archives, verify XISO preload and optionally run a firmware reset."""
import argparse
import hashlib
import json
import lzma
from pathlib import Path, PureWindowsPath
import re
import subprocess
import tempfile
import zlib

import py7zr

import firmware


ARCHIVE_ERRORS = (OSError, ValueError, EOFError, lzma.LZMAError, py7zr.exceptions.ArchiveError)
ERRORS = {
    1: "read failed", 2: "probe arguments", 3: "invalid XDVDFS volume",
    4: "invalid root directory", 5: "no default.xbe", 6: "XBE size limit",
    7: "allocation failed", 8: "invalid XBE header", 9: "invalid XBE section",
    10: "overlapping sections", 11: "unmapped region", 12: "section count limit",
}
SUMMARY = re.compile(
    r"default\.xbe offset=(\d+) size=(\d+)\s+"
    r"preload loaded=(\d+) deferred=(\d+) copied_bytes=(\d+) zeroed_bytes=(\d+)"
)
FIELDS = ("offset", "size", "loaded", "deferred", "copied_bytes", "zeroed_bytes")


def group_images(names):
    """Only .1.iso + .2.iso are parts. Separate named discs each get a probe."""
    groups = {}
    for name in names:
        path = PureWindowsPath(name)
        if (path.name != name or path.is_reserved() or ":" in name or
                path.suffix.lower() != ".iso" or "/" in name or "\\" in name):
            raise ValueError(f"unsupported member {name!r}")
        split = re.fullmatch(r"(.+)\.(\d+)", path.stem)
        base, part = (split[1], split[2]) if split else (path.stem, "single")
        parts = groups.setdefault(base.casefold(), {})
        if part in parts:
            raise ValueError(f"duplicate disc member {name!r}")
        parts[part] = name
    if not groups:
        raise ValueError("empty archive")
    result = []
    for base, parts in groups.items():
        if parts.keys() == {"single"}:
            result.append([parts["single"]])
        elif parts.keys() == {"1", "2"}:
            result.append([parts["1"], parts["2"]])
        else:
            raise ValueError(f"incomplete or ambiguous split image {base!r}")
    return result


def describe(archive):
    members = archive.list()
    if any(not item.is_file or item.is_symlink or item.uncompressed <= 0 for item in members):
        raise ValueError("expected regular nonempty disc images")
    if sum(item.uncompressed for item in members) > 16 * 1024**3:
        raise ValueError("archive exceeds 16 GiB scratch limit")
    groups = group_images(item.filename for item in members)
    return {item.filename: dict(bytes=item.uncompressed, crc32=item.crc32)
            for item in members}, groups


def inventory(path):
    row = dict(archive=path.name, bytes=path.stat().st_size, discs=[])
    if path.suffix.lower() == ".part":
        return dict(row, status="incomplete", blocker="partial download")
    try:
        with py7zr.SevenZipFile(path) as archive:
            row["members"], groups = describe(archive)
        for images in groups:
            row["discs"].append(dict(images=images, milestone="listed", boot="untested",
                                     framebuffer=None, input_response=None, gameplay="untested"))
        return dict(row, status="listed")
    except ARCHIVE_ERRORS as error:
        return dict(row, status="unavailable", blocker=str(error) or type(error).__name__)


def preload(probe, paths, disc):
    command = [probe, *(["--split"] if len(paths) == 2 else []), *paths]
    try:
        run = subprocess.run(command, capture_output=True, text=True, timeout=90)
    except subprocess.TimeoutExpired:
        disc["blocker"] = "preload timeout"
        return
    disc["exit_code"] = run.returncode
    summary = SUMMARY.fullmatch(run.stdout.strip())
    if run.returncode or not summary:
        disc.update(blocker=ERRORS.get(run.returncode, "unexpected probe result"),
                    diagnostic=(run.stdout + run.stderr).strip()[:1024])
        return
    disc.update(milestone="XBE preloaded", preload=dict(zip(FIELDS, map(int, summary.groups()))),
                blocker="firmware run pending")


def matching_files(path, members):
    # A split disc is usable only when every part matches the archive.
    for name, member in members.items():
        image = path.parent / name
        if (image.is_symlink() or not image.is_file() or member["crc32"] is None or
                image.stat().st_size != member["bytes"]):
            return False
        before = image.stat().st_mtime_ns
        checksum = 0
        with image.open("rb") as stream:
            for chunk in iter(lambda: stream.read(4 << 20), b""):
                checksum = zlib.crc32(chunk, checksum)
        if checksum != member["crc32"] or before != image.stat().st_mtime_ns:
            return False
    return True


def run_discs(row, directory, probe, boot):
    for disc in row["discs"]:
        paths = [directory / name for name in disc["images"]]
        preload(probe, paths, disc)
        if boot and "preload" in disc:
            firmware.attempt(probe, paths, disc, boot)
    row["status"] = "checked"


def check(path, row, probe, scratch, boot=None, loose=False):
    use_loose = False
    if loose:
        try:
            use_loose = matching_files(path, row["members"])
        except OSError:
            pass  # A missing or busy loose part falls back to the source archive.
    if use_loose:
        row["source"] = "matching loose images"
        run_discs(row, path.parent, probe, boot)
        return
    with tempfile.TemporaryDirectory(dir=scratch) as directory:
        with py7zr.SevenZipFile(path) as archive:
            members, _ = describe(archive)
            if members != row["members"]:
                raise ValueError("archive changed after inventory")
            archive.extract(path=directory, targets=list(row["members"]))
        for name, member in row["members"].items():
            if (Path(directory) / name).stat().st_size != member["bytes"]:
                raise ValueError("extracted length mismatch")
        run_discs(row, Path(directory), probe, boot)


def save(path, report):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf8") as file:
        json.dump(report, file, indent=2, ensure_ascii=False)
        file.write("\n")
    Path(file.name).replace(path)


def restore(report, previous):
    if previous.get("firmware_run") or report.get("firmware_run"):
        return
    if any(report[key] != previous.get(key) for key in ("library", "probe_sha256")):
        return
    checked = {row["archive"]: row for row in previous["archives"] if row["status"] == "checked"}
    for row in report["archives"]:
        saved = checked.get(row["archive"])
        if (saved and row["status"] == "listed" and row["bytes"] == saved["bytes"]
                and row["members"] == saved["members"]
                and all(item["crc32"] is not None for item in row["members"].values())):
            row.update(saved)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("probe", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--resume", action="store_true",
                        help="reuse checked rows with matching probe, sizes and member CRCs")
    parser.add_argument("--archive", help="only preload this archive, keeping the full inventory")
    parser.add_argument("--boot", nargs=4, type=Path, metavar=("FLASH", "MCPX", "EEPROM", "HDD"),
                        help="boot firmware with the disc mounted after successful preload")
    parser.add_argument("--steps", type=int, default=40_000_000)
    parser.add_argument("--expanded", action="store_true", help="use the 128 MiB reset profile")
    parser.add_argument("--loose", action="store_true",
                        help="reuse adjacent ISO files after length and CRC checks")
    args = parser.parse_args()
    if args.boot and args.resume:
        parser.error("firmware observations require a fresh report")
    if not 1 <= args.steps <= 100_000_000:
        parser.error("steps must be between 1 and 100000000")
    boot = firmware.Boot(*args.boot, steps=args.steps, expanded=args.expanded) if args.boot else None
    if args.boot and any(not path.is_file() for path in args.boot):
        parser.error("expected four readable firmware input files")
    library = args.library.resolve(strict=True)
    probe = args.probe.resolve(strict=True)
    output = args.output.resolve()
    if output.suffix.lower() != ".json" or output.is_relative_to(library):
        parser.error("choose a JSON report outside the library")
    if output.exists() and not args.resume:
        parser.error("report exists, choose a new output file or use --resume")
    output.parent.mkdir(parents=True, exist_ok=True)
    paths = sorted((path for path in library.iterdir()
                    if path.is_file() and path.suffix.lower() in {".7z", ".part"}),
                   key=lambda path: (path.stat().st_size, path.name))
    if not paths or (args.archive and args.archive not in {path.name for path in paths}):
        parser.error("no matching archives")
    rows = [inventory(path) for path in paths]
    report = dict(probe=str(probe), probe_sha256=hashlib.sha256(probe.read_bytes()).hexdigest(),
                  library=str(library), archives=rows)
    if boot:
        report["firmware_run"] = dict(steps=boot.steps, ram_mib=128 if boot.expanded else 64)
    if args.resume and output.is_file():
        previous = json.loads(output.read_text(encoding="utf8"))
        if previous.get("firmware_run"):
            parser.error("choose a separate preload report to preserve firmware results")
        restore(report, previous)
    save(output, report)
    for path, row in zip(paths, rows):
        if row["status"] != "listed" or (args.archive and path.name != args.archive):
            continue
        print("Checking", path.name, flush=True)
        try:
            check(path, row, probe, output.parent, boot, args.loose)
        except ARCHIVE_ERRORS as error:
            row.update(status="unavailable", blocker=str(error) or type(error).__name__)
        save(output, report)
        print(row["status"], [disc["milestone"] for disc in row["discs"]], flush=True)


if __name__ == "__main__":
    main()
