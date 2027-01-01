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

## Source review

Run the [Omega source review](../source_review/README.md) in both checkouts for directory structure, source size, naming, repeated guards and local Markdown links. Check that literal package imports resolve to files under the corresponding package roots. Build the affected plans to verify local imports and visibility.
