"""Write the two-pad inputs for the comparisons in README.md and compatibility.md."""

import argparse
from pathlib import Path


LEFT, RIGHT, BUTTON_B, BUTTON_C, START = 4, 8, 16, 32, 128
START_FIELDS = range(300, 1021, 90)
ANCHORS = {
    "sonic": ((600,), 980),
    "ristar": ((600, 700, 800, 900, 1000), 1390),
    "shinobi-iii": ((600, 700, 900), 1630),
    "gunstar-heroes": (range(600, 1301, 100), 1470),
}


def press(tape, first, duration, buttons):
    """Add P1 buttons starting at a one-based field. Leave P2 released."""
    if first < 1 or duration < 1 or first + duration - 1 > len(tape) // 2:
        raise ValueError("press outside recording")
    for field in range(first, first + duration):
        tape[2 * (field - 1)] |= buttons


def intro(fields, starts=START_FIELDS):
    tape = bytearray(2 * fields)
    for field in starts:
        press(tape, field, 6, START)
    return tape


def comparisons():
    control = intro(1800)
    yield "control-1800", control
    movement = control.copy()
    for field in range(1350, 1801):
        press(movement, field, 1, RIGHT | (BUTTON_B if field % 37 < 6 else 0))
    yield "move-1800", movement

    common = intro(4200)
    for field in range(1370, 3891, 70):
        press(common, field, 6, BUTTON_B)
    for name, direction in (("left", LEFT), ("right", RIGHT)):
        branch = common.copy()
        press(branch, 3951, 250, direction)
        yield name + "-4200", branch

    extended = common + bytearray(2 * (6060 - 4200))
    press(extended, 3951, 250, RIGHT)
    for field in range(4300, 5801, 100):
        press(extended, field, 76, RIGHT | (BUTTON_C if field % 200 else 0))
    for name, direction in (("left", LEFT), ("right", RIGHT)):
        branch = extended.copy()
        press(branch, 5941, 120, direction)
        yield name + "-6060", branch


def anchors():
    for name, (starts, movement) in ANCHORS.items():
        tape = intro(6000, starts)
        press(tape, movement, 6001 - movement, RIGHT)
        press(tape, movement + 140, 10, BUTTON_C)
        for field in range(1801, 6001):
            offset = field - 1801
            if offset % 47 < 6:
                press(tape, field, 1, BUTTON_B)
            if offset % 97 < 12:
                press(tape, field, 1, BUTTON_C)
        yield name + "-6000", tape


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="new directory for .pad files")
    directory = parser.parse_args().directory
    if directory.exists():
        parser.error(f"{directory} already exists")
    directory.mkdir(parents=True)
    for name, tape in (*comparisons(), *anchors()):
        with (directory / (name + ".pad")).open("xb") as output:
            output.write(tape)


if __name__ == "__main__":
    main()
