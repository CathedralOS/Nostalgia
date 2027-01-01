# N64 soak diagnostics

Start at [soak.omg](soak.omg) for mode selection and ownership of the
emulation buffers. [Options](diagnostics/options.omg) parses the arguments.
Build from the repository root with an offline SDK.

```sh
omega build --offline --compare-tests --build-dir build/n64-soak tools/n64_soak/build.omg
build/n64-soak/nostalgia_n64_soak game.z64 strip.ppm --frames 1800 --profile 1
```

Use the executable path printed by the compiler. Keep the image, input
profile and frame count fixed when comparing runs. Host fps can vary.

| Question | Follow |
| --- | --- |
| Why did this title get its verdict? | [Single game](diagnostics/single.omg) chooses checkpoints and reports video and optional audio observations. [Panels](diagnostics/panels.omg) packs the four images and compares adjacent panels. |
| Which inputs were delivered? | [Frames](diagnostics/frames.omg) chooses controller buttons and stick positions by profile and frame, then advances the [board](../../consoles/n64/README.md). |
| Which games ran? | [Sweep](diagnostics/sweep.omg) handles `--sweep <list> <out_dir>`, sharding and output names. |
| Which frame was captured? | [Oracle](diagnostics/oracle.omg) handles `--oracle-capture <rom> <frame> <prefix>` and `--oracle-compare <prefix> <output.ppm>`. See [oracle comparisons](oracle_diff.omg) for the reference data. |

A short run clamps the earlier checkpoints to the frame budget.
The printed labels stay fixed. Repeated panels alone cannot establish
that a game stopped progressing. Compare runs long enough to reach
distinct checkpoints before investigating a stall.

For file transfer limits and page release, see [buffers](diagnostics/buffers.omg).
[Number formatting](diagnostics/numbers.omg) keeps counters and hashes
consistent across modes. The [tests](tests.omg) check profile transitions
and the four panel slots.
