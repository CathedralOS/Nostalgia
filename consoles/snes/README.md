# Super Nintendo Entertainment System (`consoles/snes/`)

Hardware-faithful, statically crash-free (`reaches none`) SNES / Super Famicom console room for **Nostalgia**, migrated from `CathedralOS/SuperGameCom` (see [PROVENANCE.md](PROVENANCE.md)).

## Room Map

| Path | Responsibility |
|---|---|
| [console.omg](console.omg) | Clean room facade (`SnesConsole`, `SnesRegion`, `SnesDeterministicProfile`, `create_console`, `load_cartridge_shared`, `step_cycles`, `step_field`, `encode_state`, `decode_state`, `reset_console`, `power_cycle`) |
| [build.omg](build.omg) | Room package build plan (`nostalgia_snes`) wiring `core/`, `hardware/`, `state/`, and room-level `--compare-tests` |
| [core/](core/) | Full S-CPU bus, master-clock timing, S-PPU scanline rasterizer, S-SMP/S-DSP audio, DMA/HDMA, controllers, and cartridge/coprocessor implementations (`nostalgia_snes_core`) |
| [state/savestate.omg](state/savestate.omg) | Crash-free `NSNSST01` binary savestate codec with pre-mutation FNV-1a 64-bit integrity verification and deterministic state hashing |
| [hardware/](hardware/) | Cartridge edge/slot pin model, external RGB monitor receiver, Fabrica `.fab` circuits, and SHVC-CPU-01 / SNS-001 EDA models (`nostalgia_snes_hardware`) |
| [tests/tests.omg](tests/tests.omg) | Room-level Psi + native `--compare-tests` covering profile hashing, cartridge loading, cycle/field stepping, warm reset vs. cold power cycle, savestate round-trips, and corruption rejection |

## Mid-frame checkpoints

The binary codec writes version 2 with the same `NSNSST01` magic. It appends the 256 OBJ pixels already fetched for the next scanline after the variable SRAM prefix. That line is part of the live state hash. Altering OAM or VRAM after fetch must not change what the next line displays. Each save grows by 2,048 bytes and still fits the published buffer bounds.

Version 1 remains readable. Its missing OBJ line is cleared on load, so one line of sprites may be absent when resuming mid-frame. Previous framebuffer contents and already emitted PCM are outside this checkpoint. Cartridge coprocessor state is still incomplete. See [the restore test](tests/tests.omg) for the two supported layouts and rejection of mismatched lengths before any live state changes.

## Hardware Clocks & Regions

| Region | Master Clock (`rate_num / rate_den` Hz) | Video Standard |
|---|---|---|
| `SnesRegion::NtscU` / `SnesRegion::NtscJ` | `236_250_000 / 11` (`21.477272... MHz`) | 262 scanlines/field (alternate short line 240) |
| `SnesRegion::Pal` | `21_281_370 / 1` (`21.281370 MHz`) | 312 scanlines/field |

## Verification

```powershell
omega build --compare-tests consoles/snes/hardware/build.omg
omega build --compare-tests consoles/snes/core/build.omg
omega build --compare-tests consoles/snes/build.omg
```
