import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import py7zr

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


if __name__ == "__main__":
    unittest.main()
