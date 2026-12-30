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

## Tape replay

The [TAS benchmark](../../apps/snes/search/README.md) forks headless trials at a field boundary. [Rollback](lab/rollback.omg) copies the active hardware on a fixed cartridge and falls back to the complete lab checkpoint on enhancement boards.

[Replay](lab/replay.omg) consumes one field at a time through [tape.next](lab/tape.omg). The cursor tracks the current run, power marker and sample rate. Follow [tape_format.omg](lab/tape_format.omg) for SGC1 pad masks and field widths, [record.omg](lab/record.omg) to write a tape, and [checkpoint.omg](lab/checkpoint.omg) to resume playback.

## Mid-frame checkpoints

The binary codec writes version 3 with the same `NSNSST01` magic. It keeps the fetched OBJ line from version 2 and adds 16 bytes for the mounted image length and FNV-1a fingerprint. The console computes these once per successful mount over the entire borrowed slice, including any copier prefix. A different image, a changed mount status or a direct decoder incompatible with the board fails before CPU or RAM changes. The image identity participates in the live state hash. The existing buffer bounds still apply.

Versions 1 and 2 remain readable with the same mount status. They have no image identity, so callers must supply the original cartridge. Version 1 also lacks the fetched OBJ line. It clears on load and may leave one line of sprites missing mid-frame. Previous framebuffer contents and already emitted PCM are outside this checkpoint. Cartridge coprocessor state remains incomplete. See [the restore tests](tests/tests.omg) for layout, wrong-cartridge and replay checks.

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
