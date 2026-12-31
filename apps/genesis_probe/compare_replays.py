"""Compare two complete Genesis --series captures against their two-pad tapes."""

import argparse
import hashlib
import json
from pathlib import Path

from split_series import pictures


def compare(interval, first_tape, first_stream, second_tape, second_stream):
    """Use exact-length tapes and one-based fields, including a partial last interval."""
    if len(first_tape) != len(second_tape) or len(first_tape) % 2:
        raise ValueError("expected equal tape lengths with two bytes per field")
    fields = len(first_tape) // 2
    if not 1 <= interval <= fields <= 18000:
        raise ValueError("expected 1 <= interval <= target <= 18000")

    changes = {}
    for offset, (first, second) in enumerate(zip(first_tape, second_tape)):
        if first != second:
            changes.setdefault("p1" if offset % 2 == 0 else "p2", offset // 2 + 1)
    first_change = min(changes.values(), default=fields + 1)
    runs = (pictures(first_stream), pictures(second_stream))
    hashes = [hashlib.sha256(), hashlib.sha256()]
    differences = []
    count = 0
    for start in range(0, fields, interval):
        field = min(start + interval, fields)
        pair = []
        for side, (run, digest) in enumerate(zip(runs, hashes), start=1):
            picture = next(run, None)
            if picture is None:
                raise ValueError(f"missing field {field} in capture {side}")
            digest.update(picture)
            pair.append(picture)
        count += 1
        if pair[0] != pair[1]:
            if field < first_change:
                raise ValueError(f"field {field} differs with identical input so far")
            differences.append(field)
    if any(next(run, None) is not None for run in runs):
        raise ValueError("extra picture after target field")
    return {
        "fields": fields,
        "interval": interval,
        "pictures_per_run": count,
        "first_input_difference": changes,
        "different_pictures": differences,
        "tape_sha256": [hashlib.sha256(tape).hexdigest() for tape in (first_tape, second_tape)],
        "series_sha256": [digest.hexdigest() for digest in hashes],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("interval", type=int)
    parser.add_argument("first_tape", type=Path)
    parser.add_argument("first_series", type=Path)
    parser.add_argument("second_tape", type=Path)
    parser.add_argument("second_series", type=Path)
    options = parser.parse_args()
    try:
        with options.first_series.open("rb") as first, options.second_series.open("rb") as second:
            result = compare(options.interval, options.first_tape.read_bytes(), first,
                             options.second_tape.read_bytes(), second)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
