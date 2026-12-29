# SNES Console Room Provenance

## Upstream Origin

- **Source repository:** `https://github.com/CathedralOS/SuperGameCom`
- **Import commit:** `cd58b69f1d34af8b9c2490133a86e72509ceba14` (`2026-12-28`, `feat(physical/eda): add standalone Fabrica SHVC-CPU-01 4L PCB, SHVC-1A0N cart, SNS-001 CAD/DFM & 7805 power tree (#1)`)
- **Processor foundation:** `https://github.com/CathedralOS/Silicon` (`processors/wdc65816`, `processors/spc700`, `processors/gsu`, `processors/arm`, `processors/upd96050`, `processors/hg51b`, and `core`)

The [follow-up import](../../docs/nes-snes.md) through `42584b0` adds the players, fleet tools, lab, diagnostics, input fixtures and SNS-001 workbench.

## Imported Scope

| Source path in `SuperGameCom` | Destination in `Nostalgia` | Notes |
|---|---|---|
| `core/` | `consoles/snes/core/` | Full SNES board, timing, PPU rasterizer, S-SMP/S-DSP audio, DMA/HDMA, controllers, cartridge mappers, and enhancement chips (SA-1, Super FX / GSU, S-DD1, SPC7110, DSP-1/2/3/4, Cx4, ST018, ST010/ST011, BS-X, Sufami Turbo, XBAND, multicarts, copiers) |
| `physical/` | `consoles/snes/hardware/` | Cartridge edge/slot decoder, external RGB monitor digitizer, Fabrica `.fab` digital circuit netlists, and standalone Fabrica EDA models (`hardware/eda/`) |

## Adaptations for Nostalgia

1. **Package naming & dependency wiring:** Renamed `supergamecom_physical` to `nostalgia_snes_hardware` and `supergamecom_core` to `nostalgia_snes_core`, wired against sibling `Silicon` packages in compliance with [docs/dependency-rules.md](../../docs/dependency-rules.md).
2. **Omega local-match / terminal-dispatch conformance:** Updated `consoles/snes/core/` (and companion SNES processor packages in `CathedralOS/Silicon`) to satisfy Omega's local-match and terminal-dispatch rules while preserving exact hardware behavior across all Psi and native `--compare-tests`.
3. **Uniform Nostalgia console exterior:** Added [console.omg](console.omg) (`SnesConsole`, `SnesRegion`, `SnesDeterministicProfile`, `create_console`, `load_cartridge_shared`, `step_cycles`, `step_field`, `encode_state`, `decode_state`, `reset_console`, `power_cycle`), crash-free binary savestate codec [state/savestate.omg](state/savestate.omg) (`NSNSST01` + FNV-1a 64-bit integrity checksum), and room-level tests in [tests/tests.omg](tests/tests.omg).
