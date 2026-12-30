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

## Following a Wii run

[runner.omg](runner.omg) calls [wii_runner.omg](wii_runner.omg). RVZ and WIA follow the disc path below. Other inputs, including standalone DOL files, currently use the built-in fallback program.

1. [Open the disc](runners/wii/disc/open.omg) and allocate buffers. [Table decoding](runners/wii/disc/tables.omg) leads to [boot](runners/wii/disc/boot.omg), which [selects a data partition](runners/wii/disc/partition.omg) and loads the DOL and filesystem table.
2. [Execution](runners/wii/execution.omg) sets up Broadway and Hollywood. [Frames](runners/wii/frames.omg) service [drive requests](runners/wii/disc/drive.omg) through the same [RVZ stream](runners/wii/disc/stream.omg) as boot.
3. Follow [video](runners/wii/video.omg) for XFB conversion and PPM output or [diagnostics](runners/wii/diagnostics.omg) for the run report. [layout.omg](runners/wii/layout.omg) defines shared budgets and counters.

## Dependency Direction

`apps/cli` composes strictly downward onto `consoles/{nes,snes,gba,gamecube,wii}`, `host/{graphics,library}`, `media/{cartridges,discs}`, `runtime/{machines,execution,timeline,sessions}`, external `../Silicon/{core,ppc,arm}`, and `{system}`.
