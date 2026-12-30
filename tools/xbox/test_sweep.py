import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import py7zr

from firmware import Boot, attempt, observe

from sweep import check, group_images, inventory, preload, restore


class PreloadTests(unittest.TestCase):
    def test_distinct_discs_and_split_order(self):
        self.assertEqual(group_images(["Title (Disc 1).2.iso", "Title (Disc 2).iso",
                                       "Title (Disc 1).1.iso"]),
                         [["Title (Disc 1).1.iso", "Title (Disc 1).2.iso"],
                          ["Title (Disc 2).iso"]])

    def test_reject_ambiguous_and_unsafe_inputs(self):
        for names in [["Title.1.iso"], ["Title.2.iso", "Title.3.iso"],
                      ["Title.iso", "TITLE.ISO"], ["../Title.iso"], ["K:\\Title.iso"],
                      ["Title.iso:Title.iso"], ["NUL.iso"], ["Title.xbe"], []]:
            with self.subTest(names=names), self.assertRaises(ValueError):
                group_images(names)

    def test_resume_checks_inputs(self):
        row = dict(archive="disc.7z", bytes=100, status="listed", members={"title.iso": {"crc32": 23}})
        saved = dict(row, status="checked")
        current = dict(library="library", probe_sha256="current", archives=[row])
        previous = dict(current, archives=[saved], probe_sha256="old")
        restore(current, previous)
        self.assertEqual(row["status"], "listed")
        previous["probe_sha256"] = "current"
        saved["members"] = {"title.iso": {"crc32": 24}}
        restore(current, previous)
        self.assertEqual(row["status"], "listed")
        saved["members"] = row["members"]
        restore(current, previous)
        self.assertEqual(row["status"], "checked")

    def test_partial_and_damaged_inputs(self):
        with tempfile.TemporaryDirectory() as directory:
            partial = Path(directory) / "title.7z.part"
            partial.touch()
            self.assertEqual(inventory(partial)["status"], "incomplete")
            invalid = Path(directory) / "title.7z"
            invalid.write_bytes(b"broken archive")
            self.assertEqual(inventory(invalid)["status"], "unavailable")

    @patch("sweep.subprocess.run")
    def test_probe_failures(self, run):
        for code, message in [(5, "no default.xbe"), (0, "unexpected probe result")]:
            run.return_value = subprocess.CompletedProcess([], code, "", "")
            disc = {"milestone": "listed"}
            preload("probe", ["test.iso"], disc)
            self.assertEqual(disc["milestone"], "listed")
            self.assertEqual(disc["blocker"], message)
        run.side_effect = subprocess.TimeoutExpired([], 90)
        preload("probe", ["test.iso"], disc)
        self.assertEqual(disc["blocker"], "preload timeout")

    @patch("sweep.subprocess.run")
    def test_extract_order_cleanup_and_milestone(self, run):
        def probe(command, **options):
            self.assertEqual(command[:2], ["probe", "--split"])
            self.assertEqual([image.read_bytes() for image in command[2:]], [b"first", b"second"])
            return subprocess.CompletedProcess(
                command, 0, "default.xbe offset=42 size=500\n"
                "preload loaded=2 deferred=1 copied_bytes=100 zeroed_bytes=12\n", "")

        run.side_effect = probe
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "title.7z"
            with py7zr.SevenZipFile(path, "w") as archive:
                archive.writestr(b"second", "Title.2.iso")
                archive.writestr(b"first", "Title.1.iso")
            before = path.read_bytes()
            row = inventory(path)
            check(path, row, "probe", directory)
            self.assertEqual(list(path.parent.iterdir()), [path])
            self.assertEqual(before, path.read_bytes())
            disc, = row["discs"]
            self.assertEqual(disc["preload"]["deferred"], 1)
            self.assertEqual(disc["milestone"], "XBE preloaded")
            self.assertEqual(disc["boot"], "untested")
            self.assertEqual(disc["gameplay"], "untested")
            self.assertIsNone(disc["framebuffer"])


class FirmwareTests(unittest.TestCase):
    profile = Boot(Path("flash"), Path("mcpx"), Path("serial"), Path("disk"))
    trace = ("Xbox reset retired=25330445 bus fault address=4269805824 dvd_packets=1 "
             "dvd_opcode=0 dvd_sectors=0 linear_pc=2147808984 limit=40000000 "
             "pic_boot=verified ram_bytes=67108864 address=32")

    def test_packet_does_not_mean_game_boot(self):
        disc = dict(milestone="XBE preloaded", gameplay="untested", framebuffer=None)
        observe(disc, self.trace, self.profile)
        self.assertEqual(disc["milestone"], "XBE preloaded")
        self.assertEqual(disc["firmware"]["milestone"], "DVD packet issued")
        self.assertIn("0xFE801100", disc["blocker"])
        self.assertIn("0x8004F6D8", disc["blocker"])
        self.assertEqual(disc["gameplay"], "untested")
        self.assertIsNone(disc["framebuffer"])

    def test_sector_and_summary_validation(self):
        disc = {}
        observe(disc, self.trace.replace("dvd_sectors=0", "dvd_sectors=2"), self.profile)
        self.assertEqual(disc["firmware"]["milestone"], "DVD sector read")
        for trace in ("", self.trace.replace("40000000", "1"),
                      self.trace.replace("67108864", "134217728")):
            with self.assertRaises(ValueError):
                observe({}, trace, self.profile)

    @patch("firmware.subprocess.run")
    def test_argument_order_and_failed_probes(self, run):
        disc = {}
        images = ["title.1.iso", "title.2.iso"]
        run.return_value = subprocess.CompletedProcess([], 0, self.trace, "")
        attempt("probe", images, disc, self.profile)
        self.assertEqual(run.call_args.args[0], ["probe", "--reset-nv2a", Path("flash"),
                         Path("mcpx"), "40000000", Path("serial"), Path("disk"), *images])
        self.assertEqual(disc["firmware_exit"], 0)
        self.assertNotIn("serial", str(disc))
        for code in (0, 21):
            failed = {}
            run.return_value = subprocess.CompletedProcess([], code, "private", "private")
            attempt("probe", images, failed, self.profile)
            self.assertEqual(failed["boot"], "probe failed")
            self.assertNotIn("private", str(failed))
        run.side_effect = subprocess.TimeoutExpired([], 900)
        timed_out = {}
        attempt("probe", images, timed_out, self.profile)
        self.assertEqual(timed_out["boot"], "timeout")

    @patch("sweep.subprocess.run")
    def test_loose_crc_and_fallback(self, run):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "title.7z"
            with py7zr.SevenZipFile(path, "w") as archive:
                archive.writestr(b"disc", "title.iso")
            loose = path.parent / "title.iso"
            for data in (b"disc", b"fake"):
                loose.write_bytes(data)
                row = inventory(path)
                run.return_value = subprocess.CompletedProcess([], 3, "", "")
                check(path, row, "probe", directory, self.profile, True)
                self.assertEqual(run.call_args.args[0][-1] == loose, data == b"disc")
                self.assertEqual(loose.read_bytes(), data)
                self.assertEqual(row["discs"][0]["boot"], "untested")

    def test_firmware_reports_do_not_supply_cached_preloads(self):
        row = dict(archive="title.7z", bytes=100, members={"title.iso": {"crc32": 8}}, status="listed")
        current = dict(archives=[row], library="same", probe_sha256="same")
        previous = dict(current, archives=[dict(row, status="checked")], firmware_run={"steps": 1})
        restore(current, previous)
        self.assertEqual(row["status"], "listed")


if __name__ == "__main__":
    unittest.main()
