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


def press(tape, first, duration, buttons, *, player=1):
    """Add buttons to one pad starting at a one-based field."""
    if player not in (1, 2):
        raise ValueError("select player 1 or 2")
    if first < 1 or duration < 1 or first + duration - 1 > len(tape) // 2:
        raise ValueError("press outside recording")
    for field in range(first, first + duration):
        tape[2 * (field - 1) + player - 1] |= buttons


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


def followups():
    """Change direction later when the first comparison ends during a transition."""
    originals = dict(comparisons())
    move = originals["move-1800"] + bytearray(2 * (3600 - 1800))
    for field in range(1830, 3580, 70):
        press(move, field, 6, BUTTON_B)
    press(move, 2020, 130, RIGHT)
    press(move, 2360, 18, BUTTON_C)
    press(move, 3080, 16, BUTTON_C)
    yield from directions("move", move, (2701, 200), (3270, 280))

    late = originals["right-6060"] + bytearray(2 * (7200 - 6060))
    press(late, 6150, 135, RIGHT)
    press(late, 6350, 20, BUTTON_C)
    press(late, 6420, 25, BUTTON_B)
    press(late, 6770, 22, BUTTON_C)
    press(late, 6970, 20, BUTTON_B)
    yield from directions("late", late, (6451, 210), (6810, 110), (7020, 134))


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


def command_simulation():
    """Choose New Game and turn the submarine during the Pearl Harbor simulation."""
    tape = intro(6000, (*START_FIELDS, 1200, 1420, 1680, 1910, 2250, 2410, 2700, 3100))
    for field in range(3260, 4200, 120):
        press(tape, field, 6, BUTTON_C)
    press(tape, 4630, 8, BUTTON_B)
    press(tape, 4715, 170, UP)
    press(tape, 5000, 200, BUTTON_C)
    press(tape, 5350, 20, BUTTON_A)
    press(tape, 5451, 300, BUTTON_B)
    yield from directions("seaquest", tape, (4300, 250), (5000, 200), (5451, 300))


def boulder():
    """Run past the boulder in 3 Ninjas Kick Back, then reverse or keep going."""
    tape = intro(5400, (*START_FIELDS, 1500, 1800, 2090, 2300, 2550))
    press(tape, 2830, 1300, RIGHT)
    for field in range(3040, 4060, 180):
        press(tape, field, 14, BUTTON_B)
    press(tape, 4460, 10, BUTTON_C)
    press(tape, 4570, 210, BUTTON_B)
    press(tape, 5070, 8, BUTTON_A)
    yield from directions("ninjas", tape, (4181, 190), (4570, 210), (4900, 100))


def development_games():
    """Test the treehouse, cave, river, stairs and Moon mission."""
    dizzy = intro(3600, (*START_FIELDS, 1200))
    press(dizzy, 1700, 24, BUTTON_B)
    press(dizzy, 1930, 60, BUTTON_C)
    press(dizzy, 2160, 45, UP)
    press(dizzy, 2290, 10, BUTTON_A)
    press(dizzy, 2800, 80, UP)
    press(dizzy, 3110, 80, BUTTON_B)
    yield from directions("dizzy-pal", dizzy, (1441, 140), (1930, 60), (2500, 120), (3110, 80))

    party = intro(3600, (300,))
    press(party, 2100, 90, DOWN | BUTTON_C)
    press(party, 2250, 90, DOWN)
    press(party, 2520, 30, UP)
    press(party, 2650, 10, BUTTON_A)
    press(party, 2810, 90, BUTTON_C)
    press(party, 2980, 15, BUTTON_B)
    press(party, 3100, 100, DOWN)
    yield from directions("lufia", party, (2401, 70), (2810, 90), (3300, 80))

    for side, horizontal, vertical in (("left", LEFT, UP), ("right", RIGHT, DOWN)):
        river = intro(3000, (300, 390, 480, 570))
        press(river, 1001, 55, vertical)
        press(river, 1150, 80, horizontal)
        press(river, 1300, 90, horizontal | BUTTON_C)
        press(river, 1510, 18, BUTTON_A)
        press(river, 1740, 65, vertical | BUTTON_B)
        press(river, 2020, 45, horizontal)
        press(river, 2200, 150, horizontal | BUTTON_C)
        yield f"congo-{side}-3000", river

        angel = intro(3600)
        press(angel, 1250, 30, RIGHT)
        press(angel, 1300, 10, BUTTON_A)
        press(angel, 1350, 45, DOWN)
        press(angel, 1450, 100, RIGHT)
        press(angel, 1600, 15, BUTTON_C)
        press(angel, 1700, 70, UP)
        press(angel, 1810, 60, LEFT)
        press(angel, 1920, 24, BUTTON_A)
        press(angel, 2000, 90, RIGHT | BUTTON_B)
        press(angel, 2200, 18, BUTTON_C)
        press(angel, 2400, 75, DOWN)
        press(angel, 2600, 70, horizontal)
        press(angel, 2750, 100, RIGHT)
        press(angel, 2970, 14, BUTTON_C)
        press(angel, 3100, 100, vertical)
        yield f"baby-{side}-3600", angel

        moon = intro(4200, (*START_FIELDS, 1200))
        press(moon, 1800, 55, UP)
        press(moon, 1920, 56, BUTTON_B)
        press(moon, 2101, 150, horizontal)
        press(moon, 2350, 150, vertical | BUTTON_B)
        press(moon, 2630, 100, horizontal | BUTTON_C)
        press(moon, 2900, 130, horizontal)
        press(moon, 3150, 13, BUTTON_A)
        press(moon, 3300, 130, horizontal | BUTTON_B)
        press(moon, 3600, 80, vertical)
        press(moon, 3800, 140, horizontal)
        yield f"moon-{side}-4200", moon


def bouts():
    """Change movement during round one of both expansion register checks."""
    fight = intro(4500, (300, 390, 480, 570))
    for field in range(710, 1300, 50):
        press(fight, field, 8, BUTTON_B)
    press(fight, 1480, 12, BUTTON_C)
    press(fight, 1550, 105, BUTTON_B)
    press(fight, 1730, 10, BUTTON_A)
    press(fight, 1870, 80, UP)
    press(fight, 1980, 16, BUTTON_B)
    press(fight, 2100, 90, BUTTON_C)
    press(fight, 2290, 10, BUTTON_A)
    for field in range(2400, 4400, 45):
        press(fight, field, 12, BUTTON_B)
    yield from directions("bout", fight, (1351, 95), (1550, 105), (1870, 80), (2100, 90))


def phantasy_star_ii():
    """Start a new game, leave home with Nei and compare two walks."""
    town = intro(6600, (300, 390))
    # Accept the default name by wrapping to End with Up and Left.
    press(town, 600, 6, BUTTON_C)
    press(town, 920, 6, BUTTON_C)
    press(town, 1100, 5, UP)
    press(town, 1140, 5, LEFT)
    press(town, 1360, 6, BUTTON_C)
    for field in range(1480, 4370, 22):
        press(town, field, 6, BUTTON_C)
    for field in range(4400, 4560, 27):
        press(town, field, 5, BUTTON_B)
    for first, duration in ((4580, 74), (4780, 138), (5020, 320), (5500, 460)):
        press(town, first, duration, DOWN)
    press(town, 6140, 95, UP)
    press(town, 6450, 5, BUTTON_C)
    yield from directions(
        "mota", town, (4661, 115), (4920, 98), (5380, 120), (5970, 156), (6260, 160)
    )


def streets():
    """Compare Stage 1 and two-player Battle across the Streets of Rage 3 revisions."""
    for late in (False, True):
        # The April 8 and later introductions need more Start presses.
        starts = (*START_FIELDS, 1200, 1400, 1600) if late else START_FIELDS[:6]
        stage = intro(4500 if late else 3600, starts)
        for field in (range(1760, 2550, 70) if late else range(1000, 2060, 70)):
            press(stage, field, 8, BUTTON_B)
        delay = 600 if late else 0
        press(stage, 2270 + delay, 16, BUTTON_C)
        press(stage, 2400 + delay, 140, BUTTON_B)
        press(stage, 2690 + delay, 80, DOWN)
        press(stage, 3170 + delay, 15, BUTTON_A)
        holds = [(2101 + delay, 130), (2400 + delay, 140), (2900 + delay, 180)]
        if late:
            press(stage, 3980, 170, BUTTON_B)
            holds.append((3980, 170))
        yield from directions("streets", stage, *holds)

        delay = 360 if late else 0
        starts = START_FIELDS[:7] if late else START_FIELDS[:3]
        battle = intro(4050 if late else 3600, starts)
        for field in (580, 628, 676):
            press(battle, field + delay, 6, DOWN)
        for field in (750, 900, 1100, 1250):
            press(battle, field + delay, 6, START)
        press(battle, 1750 + delay, 95, RIGHT)
        press(battle, 2010 + delay, 20, BUTTON_C)
        for field in range(2150, 3100, 90):
            press(battle, field + delay, 10, BUTTON_B)
        press(battle, 3220 + delay, 110, LEFT)

        # Choose Skate on pad two. Only this pad changes between the runs.
        for field in (905, 1110, 1250):
            press(battle, field + delay, 6, START, player=2)
        press(battle, 950 + delay, 12, RIGHT, player=2)
        press(battle, 1810 + delay, 12, BUTTON_C, player=2)
        press(battle, 1920 + delay, 140, BUTTON_B, player=2)
        press(battle, 2160 + delay, 30, UP, player=2)
        press(battle, 2470 + delay, 9, BUTTON_A, player=2)
        press(battle, 2570 + delay, 90, BUTTON_C, player=2)
        press(battle, 2820 + delay, 10, BUTTON_B, player=2)
        turns = ((1651, 120), (1920, 140), (2380, 60), (2570, 90), (3100, 50))
        for side, direction in (("toward", LEFT), ("away", RIGHT)):
            branch = battle.copy()
            for first, duration in turns:
                press(branch, first + delay, duration, direction, player=2)
            yield f"streets-battle-{side}-{len(battle) // 2}", branch


def gameplay():
    """Paired routes from compatibility.md."""
    yield from followups()
    yield from exhibitions()
    yield from tournament()
    yield from delayed_audio()
    yield from racing()
    yield from resume_play()
    yield from adventures()
    yield from command_simulation()
    yield from boulder()
    yield from development_games()
    yield from bouts()
    yield from phantasy_star_ii()
    yield from streets()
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
