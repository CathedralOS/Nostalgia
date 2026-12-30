"""Offline checks for local Dreamcast inventory and probe reports."""

import argparse
import csv
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import sweep


BUDGET = "Dreamcast direct entry. Retired=0x0010 PC=0x1000 budget reached\n"
FAULT = ("Dreamcast direct entry. Retired=0x0009 PC=0x1000 opcode=0x2452 "
         "address=0xA05F8144 bus fault\n")
FIELD = "Dreamcast scanout width=0x0002 height=0x0001\n"


def probe_output(text):
    def emit(command, *, stdout, stderr, timeout):
        stdout.write(text.encode())
        return subprocess.CompletedProcess(command, 0)
    return emit


class SweepTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        self.args = argparse.Namespace(
            library=root, probe=root / "probe", inventory=root / "images.csv",
            out=root / "results", steps=16, timeout=60, jobs=2, match=None, retry=False,
            previous=None, with_zero_sq=False, with_romfont=False)
        self.args.probe.write_bytes(b"probe")
        self.disc = root / "Board, Test (Japan) (Disc 2) (Rev A) (Demo).chd"
        header = bytearray(124)
        header[:8] = b"MComprHD"
        header[11] = 124
        header[15] = 5
        header[84:104] = bytes(range(20))
        self.disc.write_bytes(header)
        (root / "partial.chd.tmp").write_bytes(b"")
        (root / "short.chd").write_bytes(b"MComprHD")
        sweep.inventory(root, self.args.inventory)
        with self.args.inventory.open(newline="", encoding="utf8") as stream:
            self.rows = list(csv.DictReader(stream))

    def test_inventory_preserves_inputs(self):
        first, second = self.rows
        self.assertEqual(first["image"], self.disc.name)
        self.assertEqual(first["chd_sha1"], bytes(range(20)).hex())
        self.assertEqual((first["disc"], first["revision"], first["demo_tag"]), ("2", "A", "1"))
        self.assertEqual(second["header_status"], "invalid header")
        with self.assertRaises(FileExistsError):
            sweep.inventory(self.args.library, self.args.inventory)

    def test_only_composed_fields_are_candidates(self):
        output = self.args.out.with_suffix(".png")
        varied = "ARGB FF000000 FFFFFFFF\n"
        self.assertEqual(sweep.observe(varied + FIELD, output)["field"], "candidate")
        self.assertTrue(output.read_bytes().startswith(b"\x89PNG"))
        self.assertEqual(sweep.observe(FIELD + "ARGB FF000000 FF000000", output)["field"], "uniform")
        self.assertEqual(sweep.observe(FIELD, output)["field"], "incomplete")
        opaque = FIELD.replace("scanout", "opaque replay")
        self.assertEqual(sweep.observe(varied + opaque, output)["field"], "unavailable")

    def test_unhandled_service_distinguishes_commands_from_request_ids(self):
        service = ("Dreamcast GD-ROM services enabled. Calls=0x00000023 unhandled "
                   "R4=0x00000010 R5=0x8C002000 R6=0x00000000 R7=0x00000000 PR=0x8C010004\n")
        entry = ("Dreamcast direct entry. Retired=0x0009 PC=0x8C0010F0 opcode=0x0000 "
                 "address=0x8C0010F0 unsupported instruction\n")
        self.assertEqual(sweep.describe(service + entry)["gd_command"], 16)
        poll = sweep.describe(service.replace("R7=0x00000000", "R7=0x00000001") + entry)
        self.assertEqual(poll["gd_selector"], 1)
        self.assertNotIn("gd_command", poll)
        self.assertNotIn("gd_selector", sweep.describe(entry))

    def test_stops(self):
        self.assertEqual(sweep.describe(BUDGET)["retired"], 16)
        instruction = FAULT.replace("bus fault", "unsupported instruction")
        self.assertEqual(sweep.describe(instruction)["stop"], "unsupported instruction 0x2452")
        sound = FAULT.replace("bus fault", "AICA ARM write fault at PC=0x10")
        self.assertEqual(sweep.describe(sound)["stop"], "AICA ARM write fault")
        message = "Invalid header\nFailed to inspect CHD\n"
        self.assertEqual(sweep.describe(message), {"stop": "rejected", "detail": "Invalid header"})

    @patch("sweep.subprocess.run")
    def test_resume_and_retry(self, launch):
        launch.side_effect = probe_output(FAULT)
        sweep.run(self.args, self.rows)
        sweep.run(self.args, self.rows)
        launch.assert_called_once()
        self.assertEqual(launch.call_args.args[0], [self.args.probe, self.disc, "16", *sweep.PROFILE])
        result = self.args.out / "00000.json"
        self.assertEqual(json.loads(result.read_text())["stop"], "bus fault 0xA05F8144")
        self.args.match = "board"
        self.args.retry = True
        launch.side_effect = subprocess.TimeoutExpired([], 60)
        sweep.run(self.args, self.rows)
        self.assertEqual(json.loads(result.read_text())["stop"], "timeout")
        self.assertEqual(launch.call_count, 2)
        self.disc.write_bytes(self.disc.read_bytes() + b"extra")
        sweep.run(self.args, self.rows)
        self.assertEqual(json.loads(result.read_text())["stop"], "image changed")
        self.assertEqual(launch.call_count, 2)

    @patch("sweep.subprocess.run")
    def test_select_previous_stop(self, launch):
        launch.side_effect = probe_output(FAULT)
        sweep.run(self.args, self.rows)
        self.args.previous = self.args.out
        self.args.out = self.args.library / "new"
        self.args.stop = ["bus fault 0xA05F8144"]
        launch.side_effect = probe_output(BUDGET)
        sweep.run(self.args, self.rows)
        self.assertFalse((self.args.out / "00001.json").exists())
        current = json.loads((self.args.out / "00000.json").read_text())
        self.assertEqual(current["stop"], "budget reached")
        self.assertEqual(launch.call_count, 2)

    @patch("sweep.subprocess.run")
    def test_field_and_timeout_leave_no_raw_report_or_stale_preview(self, launch):
        self.args.match = "board"
        launch.side_effect = probe_output("ARGB FF000000 FFFFFFFF\n" + FIELD + BUDGET)
        sweep.run(self.args, self.rows)
        self.assertTrue((self.args.out / "00000.png").exists())
        self.args.retry = True
        launch.side_effect = subprocess.TimeoutExpired([], 60)
        sweep.run(self.args, self.rows)
        self.assertEqual(sorted(path.name for path in self.args.out.iterdir()),
                         ["00000.json", "run.json"])

    @patch("sweep.subprocess.run")
    def test_zero_queues_are_explicit_and_bound_to_the_run(self, launch):
        launch.side_effect = probe_output(BUDGET)
        self.args.with_zero_sq = True
        sweep.run(self.args, self.rows)
        expected = ["--gdrom-g2apro-zero-pad-extended", "--with-flash", "--with-zero-sq", "--dump-field"]
        self.assertEqual(launch.call_args.args[0], [self.args.probe, self.disc, "16", *expected])
        self.assertEqual(sweep.read_settings(self.args.out, self.args.inventory)["profile"], expected)
        sweep.run(self.args, self.rows)
        self.args.with_zero_sq = False
        self.args.retry = True
        with self.assertRaisesRegex(ValueError, "run settings changed"):
            sweep.run(self.args, self.rows)
        launch.assert_called_once()
        self.args.out = self.args.library / "strict"
        sweep.run(self.args, self.rows)
        self.assertNotIn("--with-zero-sq", launch.call_args.args[0])
        self.assertEqual(sweep.read_settings(self.args.out, self.args.inventory)["profile"], sweep.PROFILE)

    @patch("sweep.subprocess.run")
    def test_romfont_profile_is_independent_and_persistent(self, launch):
        launch.side_effect = probe_output(BUDGET)
        self.args.with_romfont = True
        sweep.run(self.args, self.rows)
        expected = [*sweep.PROFILE[:-1], "--with-romfont", "--dump-field"]
        self.assertEqual(launch.call_args.args[0], [self.args.probe, self.disc, "16", *expected])
        self.assertEqual(sweep.read_settings(self.args.out, self.args.inventory)["profile"], expected)
        self.args.with_romfont = False
        with self.assertRaisesRegex(ValueError, "run settings changed"):
            sweep.run(self.args, self.rows)
        launch.assert_called_once()
        self.args.with_romfont = self.args.with_zero_sq = True
        self.assertEqual(sweep.launch_profile(self.args)[-3:], ["--with-zero-sq", "--with-romfont", "--dump-field"])

    def test_run_cannot_mix_binaries_or_budgets(self):
        sweep.configure(self.args)
        self.args.steps += 1
        with self.assertRaises(ValueError):
            sweep.configure(self.args)
        self.args.steps -= 1
        self.args.probe.write_bytes(b"updated")
        with self.assertRaises(ValueError):
            sweep.configure(self.args)


if __name__ == "__main__":
    unittest.main()
