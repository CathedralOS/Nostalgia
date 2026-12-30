"""Regression tests for moves across local Omega package boundaries."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from review import check, package_roots


class PackageTests(unittest.TestCase):
    def test_moved_processor_import(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            processor = root / "processor"
            processor.mkdir()
            plan = processor / "build.omg"
            plan.write_text('builder.product = BuildProduct::Package { name: "cpu" };')
            packages = package_roots({processor: [Path("build.omg")]})
            consumer = root / "console.omg"
            consumer.write_text("use {cpu}/cop0.omg;\nuse {external}/clock.omg;\n")
            paths = [Path("console.omg")]
            self.assertEqual(check(root, paths, packages), 1)
            (processor / "cop0.omg").touch()
            self.assertEqual(check(root, paths, packages), 0)

            # Two local versions cannot be resolved by package name alone.
            (root / "build.omg").write_bytes(plan.read_bytes())
            self.assertEqual(package_roots({root: [Path("build.omg"), Path("processor/build.omg")]}), {})


if __name__ == "__main__":
    unittest.main()
