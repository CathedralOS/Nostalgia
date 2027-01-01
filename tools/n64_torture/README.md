# N64 hardware diagnostics

Start at [torture.omg](torture.omg) for boot, mode selection and the lifetime
of the ROM, console memory and frame buffers. The [argument parser](diagnostics/options.omg)
accepts one ROM path after the mode. Build from the repository root.

```sh
omega build --offline --compare-tests --build-dir build/n64-torture tools/n64_torture/build.omg
build/n64-torture/nostalgia_n64_torture --isviewer test.z64 --frames 240
build/n64-torture/nostalgia_n64_torture --peterlemon test.N64 --frames 24 --ppm frame.ppm
build/n64-torture/nostalgia_n64_torture --profile game.z64 --frames 520
```

| Mode | Where to look |
| --- | --- |
| `--isviewer` | [The frame loop](diagnostics/standard.omg) drains [IS-Viewer](diagnostics/viewer.omg) after each frame. Check the log, `done` and `fault` even on exit 0. Missing completion triggers a register dump. |
| `--peterlemon` | [Pixel analysis](diagnostics/pixels.omg) counts red and green result badges and filters wide red headings. The frame loop reports PASS for at least 16 green and fewer than 16 red pixels. This heuristic assumes the test ROM's layout. Verify uncertain results in the [PPM capture](diagnostics/files.omg). |
| `--profile` | [Profiling](diagnostics/profile.omg) reports execution counters, timings and a sampled state hash. Hold the ROM, frame budget and execution tier fixed. Compare counters and hash separately from wall time. |

For `--tier2`, [pack preparation](diagnostics/tier2.omg) samples hot PCs and
reboots before the selected mode runs. Check the compiler and temporary paths
there before using live compilation. See [tests](tests.omg) for synthetic
badge and banner images. For retail game checks, use the
[ROM sweep](../rom_sweep/n64/README.md) or [soak runner](../n64_soak/README.md).
