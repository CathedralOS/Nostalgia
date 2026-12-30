"""Run each local Xbox 360 disc or XEX in a fresh bounded probe process."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile


STOPS = {
    0: "system call",
    3: "allocation failed",
    4: "read error or file too large",
    6: "encrypted payload",
    7: "unresolved imports",
    8: "unsupported XEX layout",
    10: "instruction budget",
    11: "unsupported instruction",
    12: "access fault",
    13: "invalid board",
    14: "CPU stop before present",
    15: "GPU stop",
    16: "output error",
    17: "replay mismatch",
    18: "GPU submission",
    19: "invalid disc or missing default.xex",
}
METADATA = re.compile(r"XGD partition (\d+) title (\d+) entry (\d+) records (\d+) compression (\d+)")
PARTITIONS = {0: "partition", 0x0FD90000: "XGD2", 0x02080000: "XGD3"}


def launch(probe, path, directory, timeout):
    record = {"file": path.name, "presented": False}
    try:
        result = subprocess.run([probe, path], text=True, capture_output=True, timeout=timeout)
        match = METADATA.search(result.stdout)
        if match:
            partition, title, entry, records, compression = map(int, match.groups())
            record.update(
                layout=PARTITIONS.get(partition, "unknown"),
                title_id=f"{title:08X}",
                entry=f"{entry:08X}",
                imports=records,
                compression=compression,
            )
        record["launch_code"] = result.returncode
        record["diagnostic"] = METADATA.sub("", result.stdout + result.stderr).strip()
        stop = STOPS.get(result.returncode, "probe failure")
        if result.returncode == 18 or (
            result.returncode == 0 and result.stdout.splitlines()[-1].startswith("sc ")
        ):
            # Only claim a frame if the frame runner actually produced one.
            capture = directory / "first.ppm"
            capture.unlink(missing_ok=True)
            replay = subprocess.run(
                [probe, "--replay", "1", path, capture], text=True, capture_output=True, timeout=timeout
            )
            record["frame_code"] = replay.returncode
            record["frame_diagnostic"] = (replay.stdout + replay.stderr).strip()
            if replay.returncode == 0 and capture.is_file() and "Replay matched" in replay.stdout:
                record.update(presented=True, frame_sha256=hashlib.sha256(capture.read_bytes()).hexdigest())
                stop = "first frame replayed"
            elif result.returncode == 18 or replay.returncode != 14:
                stop = (
                    STOPS.get(replay.returncode, "probe failure")
                    if replay.returncode
                    else "missing capture"
                )
        record["stop"] = stop
    except subprocess.TimeoutExpired:
        record["stop"] = "probe timeout"
    return record


def run(probe, root, timeout):
    images = sorted(
        item for item in root.rglob("*") if item.is_file() and item.suffix.lower() in (".iso", ".xex")
    )
    if not images:
        raise ValueError("No ISO or XEX files found")
    with tempfile.TemporaryDirectory() as scratch:
        results = []
        for path in images:
            result = launch(probe, path, Path(scratch), timeout)
            result["file"] = str(path.relative_to(root))
            results.append(result)
        return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    parser.add_argument("root", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--timeout", type=int, default=120)
    args = parser.parse_args()
    data = json.dumps(run(args.probe.resolve(), args.root.resolve(), args.timeout), indent=2)
    if args.output:
        with args.output.open("x", encoding="utf-8") as report:
            report.write(data + "\n")
    print(data)
