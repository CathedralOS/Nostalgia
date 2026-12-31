"""Write the two-pad inputs for the comparisons in README.md and compatibility.md."""

import argparse
from pathlib import Path


UP, DOWN, LEFT, RIGHT, BUTTON_B, BUTTON_C, BUTTON_A, START = 1, 2, 4, 8, 16, 32, 64, 128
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


def exhibitions():
    """Compare one pitch on NTSC and a friendly match on PAL."""
    batter = intro(3480)
    for field in range(1370, 3051, 120):
        press(batter, field, 6, BUTTON_B)
    yield "hardball-watch-3480", batter
    swing = batter.copy()
    press(swing, 3232, 30, BUTTON_B)
    yield "hardball-swing-3480", swing

    # National teams, Friendly, Malta (P1) against Nigeria (CPU).
    match = intro(7350)
    for field in (1130, 1190, 1250, *range(1540, 1750, 35)):
        press(match, field, 6, UP)
    for field in (2250, 2690):
        press(match, field, 6, DOWN)
    for field in (1370, 1800, 2050, 2400, 2600, 2820):
        press(match, field, 6, BUTTON_B)
    press(match, 2920, 5, RIGHT)
    for field in range(2960, 3201, 40):
        press(match, field, 5, DOWN)
    for field in (*range(3300, 4621, 220), 5060, 5280):
        press(match, field, 6, BUTTON_B)
    for field in (*range(5760, 6181, 140), *range(6460, 7161, 140)):
        press(match, field, 10, BUTTON_B)
    for side, direction in (("left", LEFT), ("right", RIGHT)):
        branch = match.copy()
        for field, duration in ((4801, 149), (5531, 170), (6301, 105)):
            press(branch, field, duration, direction)
        yield f"sensible-pal-{side}-7350", branch


def directions(name, tape, *holds):
    """Branch the same recording on one or more P1 direction holds."""
    for side, direction in (("left", LEFT), ("right", RIGHT)):
        branch = tape.copy()
        for first, duration in holds:
            press(branch, first, duration, direction)
        yield f"{name}-{side}-{len(tape) // 2}", branch


def tournament():
    """Play both Blockbuster events and exercise the smaller standalone board."""
    starts = (*START_FIELDS, *range(2460, 4261, 180))
    hoops = intro(6300, starts)
    for field in range(4370, 5200, 120):
        press(hoops, field, 6, BUTTON_B)
    press(hoops, 5500, 12, BUTTON_C)
    basketball = dict(directions("blockbuster", hoops, (5281, 125), (5731, 200)))
    yield from basketball.items()

    # Finish the same quarter on both runs, then steer in the second game.
    dredd = basketball["blockbuster-right-6300"] + bytearray(2 * (18000 - 6300))
    for field in range(6500, 13000, 120):
        press(dredd, field, 8, BUTTON_B)
    press(dredd, 15380, 6, START)
    press(dredd, 15800, 8, BUTTON_B)
    press(dredd, 16100, 6, BUTTON_B)
    press(dredd, 16500, 6, BUTTON_C)
    press(dredd, 17220, 15, BUTTON_B)
    press(dredd, 17660, 10, BUTTON_C)
    yield from directions("blockbuster-dredd", dredd, (16951, 245), (17311, 180))

    jam = intro(9000, (*starts, 5590, 5870, 6120))
    for field in range(4370, 5300, 120):
        press(jam, field, 6, BUTTON_B)
    press(jam, 8000, 12, BUTTON_C)
    yield from directions("jam-te", jam, (7701, 220), (8221, 200))


def delayed_audio():
    """Use the same pad for Foreman and Williams. Pull back to putt in Zany Golf."""
    tape = intro(6200, (*START_FIELDS, *range(3000, 4410, 200)))
    for field in range(4520, 5101, 100):
        press(tape, field, 6, BUTTON_A)
    press(tape, 5580, 9, BUTTON_B)
    yield from directions("foreman-williams", tape, (5201, 300), (5701, 230))
    # Move down from Defender once per entry before confirming the game.
    for entry, title in enumerate(("defender-ii", "joust", "robotron", "sinistar")):
        press(tape, 2260 + 90 * entry, 6, DOWN)
        yield from directions(title, tape, (5201, 300), (5701, 230))

    golf = intro(3900)
    press(golf, 1400, 8, BUTTON_A)
    press(golf, 2010, 185, BUTTON_A)
    press(golf, 2165, 30, DOWN)
    putts = dict(directions("zany-pull", golf, (2065, 130)))
    yield from putts.items()

    second = putts["zany-pull-left-3900"] + bytearray(2 * (5700 - 3900))
    press(second, 4010, 140, BUTTON_A)
    press(second, 4115, 35, DOWN)
    yield from directions("zany-second", second, (4065, 85))


def racing():
    """Start the Beginner course and steer under power after pit exit."""
    drive = intro(4500, (*START_FIELDS, 1200))
    press(drive, 1700, 2801, BUTTON_B)
    press(drive, 3500, 6, BUTTON_A)
    turns = dict(directions("virtua", drive, (2291, 86), (2911, 65), (3801, 85)))
    yield from turns.items()
    extended = turns["virtua-right-4500"] + bytes((BUTTON_B, 0)) * 5100
    yield "virtua-right-9600", extended


def resume_play():
    """Resume a paused game, leave character select or continue an encounter."""
    resumed = intro(3600, (*START_FIELDS, 1200))
    for field in range(1370, 2170, 35):
        press(resumed, field, 6, BUTTON_B)
    press(resumed, 2350, 14, BUTTON_C)
    press(resumed, 2461, 145, BUTTON_B)
    press(resumed, 2880, 8, BUTTON_B)
    yield from directions("resume", resumed, (2191, 120), (2461, 145), (2711, 120), (3061, 155))

    max_stage = intro(6300, (*START_FIELDS, 1560, 1800, 2050, 2300, 2600))
    for field in range(2740, 4091, 150):
        press(max_stage, field, 6, BUTTON_C)
    press(max_stage, 4810, 10, BUTTON_B)
    yield from directions("mighty-max", max_stage, (4511, 160), (5201, 180))

    storm = intro(3900)
    for field in range(1370, 2551, 70):
        press(storm, field, 6, BUTTON_B)
    press(storm, 2820, 18, BUTTON_B)
    press(storm, 3330, 10, BUTTON_C)
    yield from directions("alien-storm", storm, (2571, 170), (3051, 160))


def adventures():
    """Advance the opening text and choose a direction in Phantasy Star II."""
    tape = intro(4500)
    for field in range(1370, 3300, 75):
        press(tape, field, 6, BUTTON_C)
    for field in (3450, 3550, 3650, 3750, 4050, 4150, 4250):
        press(tape, field, 6, BUTTON_C)
    press(tape, 3850, 6, BUTTON_B)
    press(tape, 3950, 6, DOWN)
    for side, direction in (("north", UP), ("east", RIGHT)):
        branch = tape.copy()
        press(branch, 3350, 6, direction)
        yield f"adventure-{side}-4500", branch


def gameplay():
    """Paired routes from compatibility.md."""
    yield from exhibitions()
    yield from tournament()
    yield from delayed_audio()
    yield from racing()
    yield from resume_play()
    yield from adventures()
    for side, direction in (("left", LEFT), ("right", RIGHT)):
        tape = intro(5400, (*START_FIELDS, 1200, 1450, 1670))
        press(tape, 1900, 500, RIGHT)
        for field in range(2410, 3700, 65):
            press(tape, field, 10, RIGHT | BUTTON_B)
        press(tape, 4701, 700, direction)
        yield f"phantom-{side}-5400", tape

        tape = intro(5400, (*START_FIELDS, 1150, 1450, 1700, 1950, 2700))
        press(tape, 4701, 700, direction)
        yield f"frankenstein-{side}-5400", tape

        tape = intro(6300, (*START_FIELDS, 1800, 2120, 2360, 2620, 2850))
        for field in (*range(2900, 3370, 100), *range(3920, 4580, 90)):
            press(tape, field, 6, BUTTON_B)
        press(tape, 3451, 450, RIGHT)
        press(tape, 4701, 270, RIGHT)
        press(tape, 4811, 45, BUTTON_B)
        press(tape, 5551, 180, direction)
        yield f"pirates-{side}-6300", tape

        tape = intro(4900, (150, 350))
        for field in (530, 680, 1040, 1710):
            press(tape, field, 6, BUTTON_C)
        press(tape, 940, 8, RIGHT)
        press(tape, 1410, 6, BUTTON_B)
        press(tape, 2450, 200, direction)
        press(tape, 3100, 12, BUTTON_C)
        press(tape, 3450, 120, UP)
        press(tape, 3850, 10, BUTTON_C)
        press(tape, 4201, 120, RIGHT)
        yield f"tomato-{side}-4900", tape

    for side, direction in (("up", UP), ("down", DOWN)):
        tape = intro(7200)
        for field in range(1370, 3891, 70):
            press(tape, field, 6, BUTTON_B)
        for field, duration in ((4100, 45), (4330, 10), (4630, 80)):
            press(tape, field, duration, BUTTON_A)
        press(tape, 5100, 130, LEFT)
        press(tape, 5401, 42, direction)
        for field, duration in ((5540, 8), (5690, 10), (5910, 6), (6160, 8)):
            press(tape, field, duration, BUTTON_A)
        yield f"pool-{side}-7200", tape


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gameplay", action="store_true", help="write paired gameplay recordings")
    parser.add_argument("directory", type=Path, help="new directory for .pad files")
    options = parser.parse_args()
    directory = options.directory
    if directory.exists():
        parser.error(f"{directory} already exists")
    directory.mkdir(parents=True)
    recordings = gameplay() if options.gameplay else (*comparisons(), *anchors())
    for name, tape in recordings:
        with (directory / (name + ".pad")).open("xb") as output:
            output.write(tape)


if __name__ == "__main__":
    main()
