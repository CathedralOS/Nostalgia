# Omega source review

Build this tool once from Nostalgia and run it from the root of either checkout.
Write reports outside the source tree. Use a clean checkout for comparisons.
The scan also sees untracked source and Markdown files.

```sh
omega build --offline --compare-tests --build-dir build/review tools/source_review/build.omg
build/review/omega_source_review > ../nostalgia.tsv
cd ../Silicon
../Nostalgia/build/review/omega_source_review > ../silicon.tsv
```

On Windows use the executable with the `.exe` suffix. Older SDKs may name
it `omega-program`. Use the native output path printed by Omega.

## Reading the report

Each row begins with its type. Fields are tab-separated. Sort by path or
metric before comparing runs since directory enumeration order varies.
Only incomplete scans fail the process. Treat findings as review prompts.

| Row | Remaining columns |
| --- | --- |
| `file` | Physical lines, imports, locals, one-letter locals, one-letter parameters, one-letter aliases, repeated guards, path |
| `crowded` | Choices, directory containing a possible entry point |
| `no-guide` | Choices, directory without a recognized entry point |
| `link` | Source line, missing target, Markdown path |
| `total` | Count, metric name |

* Count blank lines and comments. Review at 800 lines and look for mixed
  responsibilities at 1,500. The 1,000-line count preserves an earlier
  comparison point. Catalogs, generated data and carefully ordered codecs
  may be clearer together.
* Exclude `tests/`, `tests.omg`, `*_tests.omg`, `build.omg` and `*_build.omg`
  from file metrics. Check the sum of files, tests and plans against
  `git ls-files '*.omg'` in a clean checkout.
* Flag more than eight direct choices, counting implementation files and
  child directories except tests. Look for a README.md, main.omg,
  console.omg or a file named for the directory. A flat processor catalog
  is a reasonable exception.
* [Source checks](source.omg) recognize trimmed lines starting with
  `let`, `mutable`, `use`, `machine` or `public machine`. Review short names
  in context. A timer register and a generic scratch variable have different
  naming needs. Repeated guards count extra occurrences of identical
  trimmed `requires` lines in a file. Preserve constraints tied to actual
  slices and collections. These heuristics do not parse the full language.
* [Link checks](links.omg) inspect relative inline Markdown destinations
  outside fenced blocks, ignoring fragments. Skip absolute paths, URLs,
  escapes above the checkout, spaces, percent encoding and backslashes.
  Reference links, nested parentheses and inline code are outside the
  supported syntax. The check uses filesystem existence on the current OS.

[review.omg](review.omg) walks the checkout, [text.omg](text.omg) handles
byte ranges and [report.omg](report.omg) emits the rows. See
[tests.omg](tests.omg) for classification examples. The scan skips the
same build and dependency directories as the
[boundary checker](../boundary_check/README.md). Limits are 512 pending
directories, 512 bytes per joined path and 1 MiB per file read. A missed
input due to these bounds, an I/O error or no implementation files yields
a nonzero exit code. Run the separate boundary check for dependency changes.

## Initial baseline

See [the follow-up reviews](progress.md) for measurements on both repositories,
the affected entry files, behavior checks and remaining review targets.

Scanned Nostalgia at `0b4321ef` plus this tool and Silicon at `11852d9`
before the first cleanup. Use the same tool revision for both sides of
a comparison. Record changes to the affected subsystem alongside a PR,
especially when unrelated changes on main move repository totals.

| Metric | Nostalgia | Silicon |
| --- | ---: | ---: |
| Implementation files | 1,508 | 396 |
| Test files | 359 | 82 |
| Plans | 196 | 40 |
| Physical implementation lines | 653,507 | 163,309 |
| Files at least 800 / 1,000 / 1,500 lines | 268 / 172 / 39 | 48 / 36 / 23 |
| One-letter locals | 2,464 | 391 |
| One-letter parameters | 8,740 | 1,455 |
| One-letter import aliases | 15 | 7 |
| Repeated guard lines | 1,967 | 1,027 |
| Crowded directories | 65 | 17 |
| Crowded without a recognized entry | 26 | 4 |
| Missing local Markdown targets | 25 | 0 |

The file categories sum to the tracked Omega inventory in each checkout.
Use the per-file report to select work. Avoid splitting coherent code or
changing a public interface just to lower a count.
