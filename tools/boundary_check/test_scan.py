"""Black-box checks for the compiled boundary scanner."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def check(root, exit_code, expected):
    result = subprocess.run([scanner], cwd=root, capture_output=True, text=True, timeout=30)
    output = result.stdout + result.stderr
    if result.returncode != exit_code or expected not in output:
        raise AssertionError(f"Expected exit {exit_code} and {expected!r}, got {result.returncode}: {output}")


scanner = Path(sys.argv[1]).resolve(strict=True)
with TemporaryDirectory() as directory:
    root = Path(directory)
    check(root, 1, "No build manifests")
    for index in range(300):
        package = root / "runtime" / str(index) / "nested"
        package.mkdir(parents=True)
        (package / "build.omg").write_text("// package")
    check(root, 0, "scanned 300 build manifests")
    media = root / "media"
    media.mkdir()
    manifest = media / "build.omg"
    manifest.write_text("Build::service::<|fs|::FilesystemContentRead>(builder)")
    check(root, 1, "Rule 2")
    manifest.write_text("Build::enable_unsafe::<|unsafe|::RawMemoryRead>(builder)")
    check(root, 1, "Rule 2")
    manifest.unlink()
    media.rmdir()
    probe = root / "runtime" / "probe_build.omg"
    probe.write_text(" " * 54000 + 'Source::Path { location: "../apps" }')
    check(root, 1, "Rule 1")
    probe.write_text(" " * 131073)
    check(root, 1, "Manifest exceeds scan capacity")
    for index in range(300, 513):
        (root / "runtime" / str(index)).mkdir()
    check(root, 1, "Too many pending directories")
print("Boundary scan regression checks passed")
