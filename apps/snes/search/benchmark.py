"""Compare scored SNES branches across restore modes and workers. Run at repo root."""
import argparse
import csv
import hashlib
import platform
from pathlib import Path
from statistics import median
import subprocess
import sys
import tempfile


def cache_directory(options):
    # Namespace executable content by the actual compiler and host ABI. The
    # host keys each image within it by the emitted source and build plan.
    digest = hashlib.sha256(f"{sys.platform}/{platform.machine()}".encode())
    for path in (options.omega, options.executable):
        with path.open("rb") as stream:
            binary = hashlib.sha256()
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                binary.update(chunk)
            digest.update(binary.digest())
    folder = options.pack_cache.resolve() / digest.hexdigest()
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    return folder


def execute(options, mode, workers):
    command = [options.executable, mode, options.count, options.fields, workers,
               options.warmup, options.offset, options.tape, options.image]
    extra = ["--share-prefix"] if options.share_prefix and mode not in ("full", "profile") else []
    if mode in ("tier2", "verify2", "compare2"):
        with tempfile.TemporaryDirectory(prefix="snes-pack-") as folder:
            command.extend([options.omega.resolve(strict=True), Path(folder).resolve()])
            if mode == "compare2":
                command.append(options.rounds)
            if options.pack_cache:
                command.extend(["--pack-cache", options.pack_cache])
            output = subprocess.check_output(list(map(str, command + extra)), text=True)
    else:
        output = subprocess.check_output(list(map(str, command + extra)), text=True)
    return output


def parse(options, mode, workers, output):
    row = {name: int(value) for name, value in
           (token.split("=", 1) for token in output.split())}
    if (row["mismatches"] or row["completed"] != options.count or
            row["threads"] != workers or row["fields_each"] != options.fields or
            row["verified"] != (options.count if mode in ("verify", "verify2") else 0) or
            row["ticks"] <= 0 or row["hz"] <= 0):
        raise RuntimeError(output)
    return row


def run(options, mode, workers):
    return parse(options, mode, workers, execute(options, mode, workers))


def measurements(options, modes, thread_counts):
    if options.reuse_pack:
        for workers in thread_counts:
            lines = execute(options, "compare2", workers).splitlines()
            if len(lines) != len(modes) * options.rounds:
                raise RuntimeError("Incomplete comparison series")
            for index, line in enumerate(lines):
                trial, position = divmod(index, len(modes))
                mode = modes[-1 - position] if trial % 2 else modes[position]
                row = parse(options, mode, workers, line)
                engine = mode.removeprefix("base-")
                if bool(row["tier2_slots"]) != (engine in ("single", "tier2")) or (engine == "compact" and row["tier1_ops"]):
                    raise RuntimeError(f"Unexpected mode in {line}")
                yield trial, mode, workers, row
    else:
        cases = [(mode, workers) for workers in thread_counts for mode in modes]
        for trial in range(options.rounds):
            for mode, workers in (reversed(cases) if trial % 2 else cases):
                yield trial, mode, workers, run(options, mode, workers)


def profile_components(options, checked):
    output = execute(options, "profile", 1)
    row = dict((key, int(value)) for key, value in
               (token.split("=", 1) for token in output.split()))
    if (row["completed"] != options.count or row["mismatches"] or
            row["fields_each"] != options.fields or row["digest"] != checked["digest"] or
            row["errors"] or row["sampled"] > row["sound_cycles"]):
        raise RuntimeError(output)
    groups = ("restore", "cpu", "dma", "ports", "poll", "finish", "pcm")
    total = sum(row[name] for name in groups)
    if total <= 0 or row["hz"] <= 0 or row["steps"] < options.count * options.fields:
        raise RuntimeError(output)
    print("Serial profile", row, file=sys.stderr)
    for name in groups:
        us = row[name] * 1e6 / (options.count * options.fields * row["hz"])
        print(f"  {name:<8} {row[name] / total:6.2%} {us:9.2f} us/field", file=sys.stderr)
    restore = row["restore_median_us"]
    print("  Median serial restore", f"{restore} us" if restore <= 1000 else ">1000 us",
          file=sys.stderr)
    if row["timed_windows"] and row["apu"]:
        share = row["dsp_median_permille"] / 1000
        print(f"  Paired APU replay covered {row['sampled'] / row['sound_cycles']:.2%} of sound cycles,"
              f" skipped {row['skipped']} fields. Aggregate DSP/APU {row['dsp'] / row['apu']:.2%}.",
              file=sys.stderr)
        if share <= 1:
            print(f"  Median window DSP/APU {share:.1%}, estimated SPC700 and bus {1 - share:.1%}.",
                  file=sys.stderr)
        else:
            print("  DSP replay exceeded combined time in the median window. Repeat under lighter load.",
                  file=sys.stderr)
    else:
        print("  No measurable paired sound window.", file=sys.stderr)
    print("Profile includes timer overhead. Throughput runs use ordinary execution.",
          file=sys.stderr, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path)
    parser.add_argument("image", type=Path)
    parser.add_argument("--tape", default="tests/snes/island.sgc")
    parser.add_argument("--warmup", type=int, default=2934)
    parser.add_argument("--offset", type=int, default=148)
    parser.add_argument("--count", type=int, default=1024)
    parser.add_argument("--fields", type=int, default=1)
    parser.add_argument("--threads", type=int, default=8)
    parser.add_argument("--rounds", type=int, default=3)
    parser.add_argument("--share-prefix", action="store_true",
                        help="share the input-independent part of the first field across compact branches")
    parser.add_argument("--profile", action="store_true",
                        help="also measure a separate serial breakdown of compact execution")
    parser.add_argument("--parallel-only", action="store_true", help="time only the requested thread count")
    parser.add_argument("--skip-full", action="store_true", help="omit full restore from timed trials")
    parser.add_argument("--omega", type=Path, help="also compile, verify and time a fresh Tier 2 pack per batch")
    parser.add_argument("--pack-cache", type=Path,
                        help="reuse compiled images across runs in a trusted private directory")
    parser.add_argument("--reuse-pack", action="store_true",
                        help="share one checkpoint and library across timed rounds per worker count")
    options = parser.parse_args()
    if options.reuse_pack and (not options.omega or not options.skip_full or options.rounds > 65535):
        parser.error("--reuse-pack needs --omega, --skip-full and at most 65535 rounds")
    if options.rounds < 1 or options.threads < 2:
        parser.error("Use positive rounds and at least two threads")

    if options.pack_cache:
        if not options.omega:
            parser.error("--pack-cache needs --omega")
        options.pack_cache = cache_directory(options)

    checked = run(options, "verify", options.threads)
    if options.share_prefix:
        print(f"Shared {checked['prefix_cycles']} master clocks per branch,"
              f" verification setup {1000 * checked['prefix_ticks'] / checked['hz']:.2f} ms", file=sys.stderr)
    if options.profile:
        profile_components(options, checked)
    if options.omega:
        native = run(options, "verify2", options.threads)
        if any(native[key] != checked[key] for key in ("best_ticket", "buttons", "score", "lowest", "digest")):
            raise RuntimeError("Tier 2 verification disagrees with Tier 1")
        if not native["tier2_ops"] or not native["tier2_calls"]:
            raise RuntimeError("No native instructions retired. This workload only exercised fallback.")
        print("Verified live pack", native, file=sys.stderr, flush=True)
    if not checked["compact"]:
        print("This image uses full rollback in all modes.", file=sys.stderr)
    print("Verified against serial execution", checked, file=sys.stderr, flush=True)
    report = csv.DictWriter(sys.stdout, ["round", "mode", *checked], lineterminator="\n")
    report.writeheader()
    modes = ["compact", "tier1"] if options.skip_full else ["full", "compact", "tier1"]
    if options.omega:
        if options.reuse_pack:
            modes.append("single")
        modes.append("tier2")
    if options.share_prefix and options.reuse_pack:
        modes = [case for mode in modes for case in ("base-" + mode, mode)]
    thread_counts = [options.threads] if options.parallel_only else [1, options.threads]
    cases = [(mode, workers) for workers in thread_counts for mode in modes]
    samples = {case: [] for case in cases}
    for trial, mode, workers, row in measurements(options, modes, thread_counts):
        engine = mode.removeprefix("base-")
        expected_prefix = 0 if mode.startswith("base-") or mode == "full" else checked.get("prefix_cycles")
        if options.share_prefix and row["prefix_cycles"] != expected_prefix:
            raise RuntimeError("The shared input boundary changed between runs")
        if mode == "tier1" and bool(row["tier1_ops"]) != bool(checked["tier1_ops"]):
            raise RuntimeError(f"Different lifting coverage for {mode} at {workers} threads")
        if engine == "single" and row["tier2_links"]:
            raise RuntimeError("Unexpected link in single-block control")
        if engine in ("tier2", "single") and (not row["tier2_ops"] or not row["tier2_calls"] or not row["compile_ticks"]):
            raise RuntimeError("Tier 2 was not exercised")
        for key in ("best_ticket", "buttons", "score", "lowest", "digest"):
            if row[key] != checked[key]:
                raise RuntimeError(f"{mode} {workers} mismatch in {key}: {row[key]} vs {checked[key]}")
        samples[mode, workers].append(row)
        report.writerow({"round": trial + 1, "mode": mode, **row})
        sys.stdout.flush()
    rates = {}
    for case, rows in samples.items():
        trials = [row["completed"] * row["hz"] / row["ticks"] for row in rows]
        rate = median(trials)
        rates[case] = rate
        if options.share_prefix and rows[0]["prefix_cycles"]:
            amortized = median(row["completed"] * row["hz"] / (row["ticks"] + row["prefix_ticks"])
                               for row in rows)
            print(f"{case} including one prefix setup per batch {amortized:.1f} candidates/s,"
                  f" {amortized * options.fields:.1f} fields/s", file=sys.stderr)
        probe = median(row["probe_ticks"] / row["ticks"] for row in rows)
        dispatch = median(row["dispatch_ticks"] / row["ticks"] for row in rows)
        print(f"{case} median {rate:.1f} candidates/s, {rate * options.fields:.1f} fields/s,"
              f" probe/batch {probe:.2%}, dispatch/batch {dispatch:.2%}, range {min(trials) * options.fields:.1f}"
              f"-{max(trials) * options.fields:.1f} fields/s", file=sys.stderr)
    for workers in thread_counts:
        if options.share_prefix and options.reuse_pack:
            for engine in ("compact", "tier1", "single", "tier2"):
                speedup = rates[engine, workers] / rates["base-" + engine, workers]
                print(f"Workers {workers}, {engine} shared / baseline {speedup:.3f}x", file=sys.stderr)
        for mode in ("tier1", "tier2") if options.omega else ("tier1",):
            speedup = rates[mode, workers] / rates["compact", workers]
            print(f"Workers {workers}, {mode} / compact {speedup:.3f}x", file=sys.stderr)
        if options.omega:
            rows = samples["tier2", workers]
            compile_ms = median(1000 * row["compile_ticks"] / row["hz"] for row in rows)
            if options.pack_cache:
                print(f"Workers {workers}, pack cache hits {sum(row['pack_hit'] for row in rows)}/{len(rows)}"
                      " timed rows (one preparation per process)", file=sys.stderr)
            share = median(row["tier2_ops"] / (row["tier2_ops"] + row["tier1_ops"]) for row in rows)
            per_call = median(row["tier2_ops"] / row["tier2_calls"] for row in rows)
            links = median(row["tier2_links"] / row["tier2_calls"] for row in rows)
            relative = rates["tier2", workers] / rates["tier1", workers]
            print(f"Workers {workers}, tier2 / tier1 {relative:.3f}x", file=sys.stderr)
            if options.reuse_pack:
                chained = rates["tier2", workers] / rates["single", workers]
                baseline = samples["single", workers]
                saved = median(1 - row["tier2_calls"] / control["tier2_calls"]
                               for row, control in zip(rows, baseline))
                print(f"Workers {workers}, tier2 / single {chained:.3f}x, "
                      f"native calls avoided {saved:.2%}", file=sys.stderr)
            print(f"Pack preparation {compile_ms:.1f} ms, native share of lifted ops {share:.2%},"
                  f" {per_call:.2f} native instructions per call, {links:.3f} links per call", file=sys.stderr)


if __name__ == "__main__":
    main()
