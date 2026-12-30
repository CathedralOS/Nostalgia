# Checking package boundaries

Run from the Nostalgia root with a current development build of Omega.

```sh
omega build --offline --build-dir build/boundary tools/boundary_check/build.omg
build/boundary/nostalgia_boundary_check
git ls-files 'build.omg' '*/build.omg' '*_build.omg' | wc -l
```

Windows adds `.exe`. In a clean checkout the manifest totals should match. The tool walks the working tree, including untracked manifests outside skipped build and dependency directories.

[check.omg](check.omg) scans literal path dependencies and service declarations in manifests against the [dependency rules](../../docs/dependency-rules.md). A zero result covers those checks only. Review source imports, domain use and navigation separately.

Directory slots are reused as traversal proceeds. A scan fails on more than 512 pending directories, paths exceeding the 256-byte buffer, manifests over 128 KiB or unreadable inputs. The parser is a literal text scanner, so review computed dependencies manually.

Run `python tools/boundary_check/test_scan.py build/boundary/nostalgia_boundary_check.exe` to exercise coverage and error reporting with temporary manifests. Omit the suffix on Unix.

## Source review

From the root run `python tools/boundary_check/review.py . ../Silicon` with Python 3.10 or newer. Omit the second path if only Nostalgia is checked out. This reads tracked and non-ignored untracked files from each Git root.

The check fails on single-letter imports in console, runtime and processor source and on broken inline links to local Markdown or Omega files. Links outside a checkout are skipped. It also reports the five files with the most single-letter locals and folders with more than eight source entries. Review those results in context. Instruction and device catalogs can be flat. Tests, fixtures and physical board models are excluded from the naming and folder counts.

Pass both checkouts when moving modules. The review resolves literal `use {package}/file.omg` imports against unambiguous `BuildProduct::Package` declarations in local `build.omg` files. It skips external packages and duplicate package names. The compiler still checks local imports, generated paths and package visibility. Run `python tools/boundary_check/test_review.py` for the cross-package regression test.
