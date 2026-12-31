"""Run with python -m unittest discover -s apps/genesis_probe."""

import hashlib
import io
import unittest

import compare_replays
import replays
import split_series


class ReplayTests(unittest.TestCase):
    def test_series_comparison(self):
        narrow = b"P6\n256 224\n255\n" + bytes(256 * 224 * 3)
        wide = b"P6\n320 240\n255\n" + bytes(320 * 240 * 3)
        first = narrow + wide + narrow
        second = narrow + narrow + narrow
        tape = bytearray(10)
        replays.press(tape, 4, 1, replays.RIGHT, player=2)
        replays.press(tape, 5, 1, replays.LEFT)
        result = compare_replays.compare(2, bytes(10), io.BytesIO(first), tape, io.BytesIO(second))
        self.assertEqual(result["first_input_difference"], {"p2": 4, "p1": 5})
        self.assertEqual(result["different_pictures"], [4])
        self.assertEqual(result["pictures_per_run"], 3)
        self.assertEqual(result["series_sha256"], [hashlib.sha256(run).hexdigest() for run in (first, second)])
        self.assertEqual(result["tape_sha256"][1], hashlib.sha256(tape).hexdigest())

    def test_invalid_comparisons(self):
        frame = b"P6\n256 224\n255\n" + bytes(256 * 224 * 3)
        changed = frame[:-1] + b"\x01"
        for interval, tape, other in (
            (0, bytes(4), frame), (3, bytes(4), frame), (2, bytes(2), frame), (2, bytes(4), b""),
            (2, bytes(4), frame + frame), (2, bytes(4), changed),
            (2, bytes((0, 0, 8, 0)), frame[:-1]),
        ):
            with self.assertRaises(ValueError):
                compare_replays.compare(interval, bytes(4), io.BytesIO(frame), tape, io.BytesIO(other))
        with self.assertRaisesRegex(ValueError, "identical input"):
            compare_replays.compare(1, bytes(4), io.BytesIO(frame * 2),
                                    bytes((0, 0, 8, 0)), io.BytesIO(changed * 2))
        with self.assertRaises(ValueError):
            compare_replays.compare(1, bytes(3), io.BytesIO(frame), bytes(3), io.BytesIO(frame))

    def test_series_dimensions_and_partial_writes(self):
        narrow = b"P6\n256 224\n255\n" + bytes(256 * 224 * 3)
        wide = b"P6\n320 240\n255\n" + b"P6\n" * (320 * 240)
        stream = io.BytesIO(narrow + wide)
        self.assertEqual(list(split_series.pictures(stream)), [narrow, wide])
        for partial in (wide[:14], wide[:-1], b"P6\n320 999\n255\n"):
            pictures = split_series.pictures(io.BytesIO(narrow + partial))
            self.assertEqual(next(pictures), narrow)
            with self.assertRaises(ValueError):
                next(pictures)

    def test_branch_fields(self):
        tapes = dict(replays.comparisons())
        for fields, first in ((4200, 3951), (6060, 5941)):
            left = tapes[f"left-{fields}"]
            right = tapes[f"right-{fields}"]
            prefix = 2 * (first - 1)
            self.assertEqual(left[:prefix], right[:prefix])
            self.assertEqual(left[prefix:], bytes((4, 0)) * (fields - first + 1))
            self.assertEqual(right[prefix:], bytes((8, 0)) * (fields - first + 1))
        self.assertEqual(tapes["left-6060"][:8400], tapes["right-4200"])

    def test_gameplay_branches(self):
        tapes = dict(replays.gameplay())
        self.assertEqual(len(tapes), 75)
        for title, fields, first, duration in (
            ("phantom", 5400, 4701, 700),
            ("frankenstein", 5400, 4701, 700),
            ("pirates", 6300, 5551, 180),
            ("tomato", 4900, 2450, 200),
            ("pool", 7200, 5401, 42),
        ):
            with self.subTest(title=title):
                sides = ("up", "down") if title == "pool" else ("left", "right")
                pair = [tapes[f"{title}-{side}-{fields}"] for side in sides]
                for tape in pair:
                    self.assertEqual(len(tape), 2 * fields)
                    self.assertFalse(any(tape[1::2]))
                changed = [index for index in range(2 * fields) if pair[0][index] != pair[1][index]]
                start = 2 * (first - 1)
                self.assertEqual(changed, list(range(start, start + 2 * duration, 2)))

    def test_exhibition_controls(self):
        tapes = dict(replays.exhibitions())
        for first, second, fields, branches in (
            ("hardball-watch", "hardball-swing", 3480, [(3232, 30, 0, 16)]),
            ("sensible-pal-left", "sensible-pal-right", 7350,
             [(4801, 149, 4, 8), (5531, 170, 4, 8), (6301, 105, 4, 8)]),
        ):
            control = tapes[f"{first}-{fields}"].copy()
            self.assertEqual(len(control), 2 * fields)
            self.assertFalse(any(control[1::2]))
            for field, duration, before, after in branches:
                offset = 2 * (field - 1)
                span = slice(offset, offset + duration * 2, 2)
                self.assertEqual(control[span], bytes([before]) * duration)
                control[span] = bytes([after]) * duration
            self.assertEqual(control, tapes[f"{second}-{fields}"])

    def test_followup_prefixes(self):
        originals = dict(replays.comparisons())
        tapes = dict(replays.followups())
        for title, length, prefix in (("move", 3600, "move-1800"), ("late", 7200, "right-6060")):
            for side in ("left", "right"):
                self.assertTrue(tapes[f"{title}-{side}-{length}"].startswith(originals[prefix]))

    def test_direction_holds(self):
        tapes = dict(replays.gameplay())
        for title, length, holds in (
            ("move", 3600, [(2701, 200), (3270, 280)]),
            ("late", 7200, [(6451, 210), (6810, 110), (7020, 134)]),
            ("mota", 6600, [(4661, 115), (4920, 98), (5380, 120), (5970, 156), (6260, 160)]),
            ("streets", 3600, [(2101, 130), (2400, 140), (2900, 180)]),
            ("streets", 4500, [(2701, 130), (3000, 140), (3500, 180), (3980, 170)]),
            ("bout", 4500, [(1351, 95), (1550, 105), (1870, 80), (2100, 90)]),
            ("seaquest", 6000, [(4300, 250), (5000, 200), (5451, 300)]),
            ("ninjas", 5400, [(4181, 190), (4570, 210), (4900, 100)]),
            ("dizzy-pal", 3600, [(1441, 140), (1930, 60), (2500, 120), (3110, 80)]),
            ("lufia", 3600, [(2401, 70), (2810, 90), (3300, 80)]),
            ("resume", 3600, [(2191, 120), (2461, 145), (2711, 120), (3061, 155)]),
            ("mighty-max", 6300, [(4511, 160), (5201, 180)]),
            ("alien-storm", 3900, [(2571, 170), (3051, 160)]),
            ("blockbuster", 6300, [(5281, 125), (5731, 200)]),
            ("blockbuster-dredd", 18000, [(16951, 245), (17311, 180)]),
            ("jam-te", 9000, [(7701, 220), (8221, 200)]),
            ("foreman-williams", 6200, [(5201, 300), (5701, 230)]),
            ("zany-pull", 3900, [(2065, 130)]),
            ("zany-second", 5700, [(4065, 85)]),
        ):
            left = tapes[f"{title}-left-{length}"]
            right = tapes[f"{title}-right-{length}"]
            with self.subTest(title=title):
                self.assertEqual(len(left), 2 * length)
                self.assertFalse(any(left[1::2]))
                expected = left.copy()
                for first, duration in holds:
                    for field in range(first, first + duration):
                        index = 2 * (field - 1)
                        mask = replays.LEFT | replays.RIGHT
                        self.assertEqual(left[index] & mask, replays.LEFT)
                        expected[index] ^= mask
                self.assertEqual(right, expected)

    def test_two_pad_presses(self):
        tape = bytearray(4)
        replays.press(tape, 1, 2, replays.START, player=2)
        replays.press(tape, 2, 1, replays.BUTTON_C)
        replays.press(tape, 2, 1, replays.RIGHT, player=2)
        self.assertEqual(tape, bytes((0, 128, 32, 136)))
        for player in (0, 3):
            with self.assertRaises(ValueError):
                replays.press(tape, 1, 1, replays.LEFT, player=player)

    def test_battle_isolates_player_two(self):
        tapes = dict(replays.streets())
        for fields, delay in ((3600, 0), (4050, 360)):
            toward = tapes[f"streets-battle-toward-{fields}"]
            away = tapes[f"streets-battle-away-{fields}"]
            self.assertEqual(len(toward), 2 * fields)
            self.assertEqual(toward[::2], away[::2])
            expected = toward[1::2]
            self.assertEqual(expected[949 + delay], replays.RIGHT)
            for first, duration in ((1651, 120), (1920, 140), (2380, 60), (2570, 90), (3100, 50)):
                start = first + delay - 1
                for field in range(start, start + duration):
                    self.assertEqual(expected[field] & 15, replays.LEFT)
                    expected[field] ^= replays.LEFT | replays.RIGHT
            self.assertEqual(expected, away[1::2])

    def test_development_directions(self):
        tapes = dict(replays.development_games())
        for title, length, horizontal, vertical in (
            ("baby", 3600, [(2600, 70)], [(3100, 100)]),
            ("congo", 3000, [(1150, 80), (1300, 90), (2020, 45), (2200, 150)],
             [(1001, 55), (1740, 65)]),
            ("moon", 4200, [(2101, 150), (2630, 100), (2900, 130), (3300, 130), (3800, 140)],
             [(2350, 150), (3600, 80)]),
        ):
            with self.subTest(title=title):
                expected = tapes[f"{title}-left-{length}"].copy()
                self.assertEqual(len(expected), 2 * length)
                self.assertFalse(any(expected[1::2]))
                for holds, before, after in ((horizontal, replays.LEFT, replays.RIGHT),
                                             (vertical, replays.UP, replays.DOWN)):
                    for first, duration in holds:
                        for field in range(first, first + duration):
                            offset = 2 * (field - 1)
                            self.assertEqual(expected[offset] & 15, before)
                            expected[offset] ^= before | after
                self.assertEqual(expected, tapes[f"{title}-right-{length}"])

    def test_resume_and_character_selection(self):
        tapes = dict(replays.resume_play())
        for title, length, starts in (
            ("resume", 3600, (1200,)),
            ("mighty-max", 6300, (1560, 1800, 2050, 2300, 2600)),
            ("alien-storm", 3900, ()),
        ):
            with self.subTest(title=title):
                tape = tapes[f"{title}-left-{length}"]
                actual = [field for field, buttons in enumerate(tape[::2], 1)
                          if buttons & replays.START]
                expected = [field for first in (*replays.START_FIELDS, *starts)
                            for field in range(first, first + 6)]
                self.assertEqual(actual, expected)
        resumed = tapes["resume-left-3600"]
        self.assertEqual(resumed[2 * 2460:2 * 2605], bytes((replays.LEFT | replays.BUTTON_B, 0)) * 145)

    def test_adventure_commands(self):
        tapes = dict(replays.adventures())
        north = tapes["adventure-north-4500"]
        self.assertEqual(len(north), 9000)
        self.assertFalse(any(north[1::2]))
        for field, button in ((1370, replays.BUTTON_C), (3350, replays.UP),
                              (3850, replays.BUTTON_B), (3950, replays.DOWN)):
            self.assertEqual(north[2 * (field - 1):2 * (field + 5)], bytes((button, 0)) * 6)
        expected = north.copy()
        expected[2 * 3349:2 * 3355] = bytes((replays.RIGHT, 0)) * 6
        self.assertEqual(expected, tapes["adventure-east-4500"])

    def test_continuations(self):
        tapes = dict(replays.gameplay())
        for side in ("left", "right"):
            previous = tapes[f"foreman-williams-{side}-6200"].copy()
            for entry, title in enumerate(("defender-ii", "joust", "robotron", "sinistar")):
                offset = 2 * (2259 + 90 * entry)
                previous[offset:offset + 12] = bytes((replays.DOWN, 0)) * 6
                self.assertEqual(previous, tapes[f"{title}-{side}-6200"])
            self.assertEqual(tapes[f"blockbuster-dredd-{side}-18000"][:12600],
                             tapes["blockbuster-right-6300"])
            self.assertEqual(tapes[f"zany-second-{side}-5700"][:7800],
                             tapes["zany-pull-left-3900"])

    def test_racing(self):
        tapes = dict(replays.racing())
        left = tapes["virtua-left-4500"]
        right = tapes["virtua-right-4500"]
        self.assertEqual(len(left), 9000)
        self.assertEqual(left[:4580], right[:4580])
        for tape, direction in ((left, replays.LEFT), (right, replays.RIGHT)):
            self.assertFalse(any(tape[1::2]))
            self.assertEqual(tape[2398], replays.START)
            for field in range(1700, 4501):
                buttons = replays.BUTTON_B
                if 2291 <= field <= 2376 or 2911 <= field <= 2975 or 3801 <= field <= 3885:
                    buttons |= direction
                if 3500 <= field <= 3505:
                    buttons |= replays.BUTTON_A
                self.assertEqual(tape[2 * (field - 1)], buttons)
        self.assertEqual(tapes["virtua-right-9600"], right + bytes((16, 0)) * 5100)

    def test_recorded_inputs(self):
        # Hashes of the original local comparison and anchor recordings.
        expected = {
            "control-1800": "257018bbc38afb4f2eaa9fa10d5c804b845b05f2a7c8ba804873cc912efbad0e",
            "move-1800": "6c9b7b2ad423d50d47b6ed21b5987a7a54eedd7fbb839b7d6d9b7285998b3716",
            "left-4200": "6b98722a40ac5a9683446857cb2f1f48c30522caa3aed31f3fae094aab83206f",
            "right-4200": "859c6397fffe3ae98d3e2d55a389b0215f6d1ffed0f0fe8d4c43f16e8d4dcac2",
            "left-6060": "6b14025355fb0f39e1ceb81469016896cb6aef4947c40928c37117464b2f50cd",
            "right-6060": "035cb6c114cd291ed2a0b10043f728d8931ba1e0b3a5d33db492dbfa424388fa",
            "sonic-6000": "50bc4058521da429b869f0d850fbcfade1402be046b5882682c8261690c4083b",
            "ristar-6000": "ab781c4975cfb45c80d1d6e6cb3c93d5eea1cfd7cb5cf04730bdc5a084385765",
            "shinobi-iii-6000": "0b56a85a739bc94c0dbd7add2f2d4266bccd62fea12a24b270a45dfb3b8ff6f0",
            "gunstar-heroes-6000": "624397611ca5b4e477490fade67a1bc2fa16aae98613e60304a4fb354e900b37",
        }
        recordings = [*replays.comparisons(), *replays.anchors()]
        self.assertCountEqual([name for name, tape in recordings], expected.keys())
        for name, tape in recordings:
            with self.subTest(name=name):
                self.assertEqual(hashlib.sha256(tape).hexdigest(), expected[name])


if __name__ == "__main__":
    unittest.main()
