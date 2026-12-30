# `apps/cli` (`nostalgia_cli`)

Unified headless multi-console CLI for **Nostalgia**, supporting all five Gen III–VII consoles (**NES**, **SNES**, **GBA**, **GameCube**, **Wii**) over shared `runtime/sessions`, `media/{cartridges,discs}`, and `host/{library,graphics}` pillars.

## Commands

```text
nostalgia inspect <path>
nostalgia run <path> [--console auto|nes|snes|gba|gc|wii] [--frames N] [--capture out.ppm]
nostalgia capture <path> --frames N --out <file.ppm>
nostalgia tas <movie.ntas> [--rom <path>] [--verify]
nostalgia help
```

## Room Layout

- `build.omg` — Application manifest producing `nostalgia_cli`.
- `main.omg` — Entry point (`main`) dispatching CLI commands.
- `cli.omg` — Argument parsing, `CliConfig`, decimal/hex formatting, and bounded file I/O helpers.
- `inspect.omg` — Multi-console ROM & optical disc header inspector (iNES/NES 2.0, SNES LoROM/HiROM/ExHiROM/SMC/ZIP, GBA, GameCube/Wii ISO/GCM/RVZ/WIA/WBFS/NKit, standalone `.dol`).
- `runner.omg` — Unified 5-console headless boot & frame execution over `runtime/sessions::Session` + `UniverseTime`, raw/RVZ optical disc streaming, RGBA8 conversion (`host/graphics`), and binary PPM P6 capture (`host/graphics/ppm.omg`).
- `tas_runner.omg` — Deterministic `NTAS0002` (`.ntas` v2) movie parser, validator, and `UniverseTime` replayer.

## Checking GameCube retail input

The [GameCube runner](runners/gamecube/execution.omg) connects a neutral standard controller to port 1 at boot. Compare two runs of the same local disc with the same cycle budget.

```text
nostalgia_cli run "melee-usa-1.02.iso" --console gc --frames 1 --cycles 90000000 --diag --capture neutral.ppm
nostalgia_cli run "melee-usa-1.02.iso" --console gc --frames 1 --cycles 90000000 --mash 50 --diag --capture menu.ppm
```

`--cycles` sets the CPU budget per requested frame. A positive `--mash N` starts at VI rollover N and repeats Start, release, A, release for 12 rollovers each. Omitting the option or passing zero leaves the pad neutral.

Compare the captured images and frame hashes. Check `VI_Frames`, `GX_XFB`, `GX_Dropped` and the guest stack if the picture stops changing. A halt or incomplete budget returns a nonzero exit code and still allows a diagnostic capture. A guest spinning in its own error handler can consume the entire budget successfully.

For Melee (GALE01, revision 2), the neutral run stays at the missing memory card prompt. The second run should reach the menu. Increase the second budget to 156000000 to check Classic character selection. Selecting a fighter requires analog stick input in the [GameCube workbench](../workbench/dol001/gc_emu.omg).

## Checking GameCube startup

To catch a logo that disappears before the end of a long run, use a cycle limit and request an early capture.

```text
nostalgia_cli run "disc.iso" --console gc --frames 1 --cycles 180000000 --first-picture --diag --capture startup.ppm
```

At each VI rollover the [picture sampler](runners/gamecube/picture.omg) checks the displayed YUYV buffer for horizontal luma contrast on at least three sampled lines. It skips narrow top and bottom margins to reduce false matches from uninitialized borders. A match ends the run early. The report counts only complete budget frames, so `Frames` may be zero. Use `Core Cycles` and `VI_Frames` to locate the capture.

If the budget expires without a match, the CLI returns a nonzero status and still writes the final image when requested. Dim logos may be missed and corrupted buffers can trigger the sampler. Review the image for identifiable game output and repeat the run to check the frame hash. Use a separate fixed-budget run to assess input or gameplay.

## Following a Wii run

[runner.omg](runner.omg) calls [wii_runner.omg](wii_runner.omg). RVZ and WIA follow the disc path below. Other inputs, including standalone DOL files, currently use the built-in fallback program.

1. [Open the disc](runners/wii/disc/open.omg) and allocate buffers. [Table decoding](runners/wii/disc/tables.omg) leads to [boot](runners/wii/disc/boot.omg), which [selects a data partition](runners/wii/disc/partition.omg) and loads the DOL and filesystem table.
2. [Execution](runners/wii/execution.omg) sets up Broadway and Hollywood. [Frames](runners/wii/frames.omg) service [drive requests](runners/wii/disc/drive.omg) through the same [RVZ stream](runners/wii/disc/stream.omg) as boot.
3. Follow [video](runners/wii/video.omg) for XFB conversion and PPM output or [diagnostics](runners/wii/diagnostics.omg) for the run report. [layout.omg](runners/wii/layout.omg) defines shared budgets and counters.

## Dependency Direction

`apps/cli` composes strictly downward onto `consoles/{nes,snes,gba,gamecube,wii}`, `host/{graphics,library}`, `media/{cartridges,discs}`, `runtime/{machines,execution,timeline,sessions}`, external `../Silicon/{core,ppc,arm}`, and `{system}`.
