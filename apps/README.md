# Nostalgia Applications

Every user-facing executable in `Nostalgia` lives under `apps/`, composing downward onto `consoles/`, `runtime/`, `media/`, and `host/`.

## Primary Unified Applications

| Directory | Purpose |
|---|---|
| [`desktop/`](desktop/README.md) | Unified multi-console desktop emulator (`Gui` + `runtime/sessions`) |
| [`cli/`](cli/README.md) | Unified headless CLI runner, ROM inspector, and `.ntas` replay driver |
| [`bench/`](bench/README.md) | Multi-console single-core, fleet, and Tier 2 benchmark suite |
| [`workbench/`](workbench/README.md) | Interactive 3D Fabrica hardware workbenches (WebGPU/Wasm + Desktop) |

## Specialized & Legacy Console Frontends

| Directory | Purpose |
|---|---|
| [`multigrid/`](multigrid/README.md) | 4x4 native GPU multi-console grid runner (GBA / GBC / N64) |
| `nes/` | Legacy GameCom NES apps (`studio/`, `wall/`, `fleet/`, `headless/`, `boards/`, `host/`, `audit/`) |
| `snes/` | Legacy SuperGameCom SNES apps (`desktop/`, `wall/`, `fleet/`, `headless/`, `boards/`, `host/`, `audit/`) |

## Optical Media & Bring-Up Probes

| Directory | Purpose |
|---|---|
| [`chd_probe/`](chd_probe/README.md) | CHD / GD-ROM / PS2 optical boot-file probe |
| [`ps2_rom_probe/`](ps2_rom_probe/README.md) | PS2 Emotion Engine firmware reset probe |
| [`xbox_probe/`](xbox_probe/README.md) | Original Xbox XBE / XDVDFS guest bring-up probe |
| [`xbox360_probe/`](xbox360_probe/README.md) | Xbox 360 flat PPC64 guest runner and 512 MiB RAM demo |
