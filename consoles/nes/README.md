# NES Console (`consoles/nes/`)

Hardware-faithful, proof-checked Nintendo Entertainment System (RP2A03/RP2A07 + RP2C02/RP2C07 + RGB Vs./PlayChoice) console room inside `CathedralOS/Nostalgia`, migrated from **`CathedralOS/GameCom`** (commit `5ee1c18`).

## Historical Identity (`GameCom`)

GameCom was built as a native Omega NES emulator, hardware verification harness, and TAS engine sharing one deterministic CPU/PPU/APU/mapper/controller core across desktop, CLI, multi-console fleet, and pin-level physical models. Its core architecture — strict separation between mutable hardware state (`State` + `PatternRam`) and immutable ROM/presentation buffers, zero `crashes?` / zero `Unsafe` emulation, and bit-exact cycle/dot timing — maps directly onto Nostalgia's `Session` + `ClockIsland` + checkpoint timeline architecture.

## Directory Map

| Path | Responsibility |
| --- | --- |
| [console.omg](console.omg) | Diablo-room facade: `NesConsole`, `NesRegion`, `NesDeterministicProfile`, `create_console`, `load_ines_cartridge`, `step_cycles`, `step_frame`, `pixel_buffer_indexed8`, `audio_samples`, `encode_state`, `decode_state`, `state_hash`, `reset_console`, `power_cycle` |
| [build.omg](build.omg) | `nostalgia_console_nes` package manifest & facade/state/hardware tests |
| [core/](core/README.md) | `nostalgia_nes_core` — CPU bus, clocking, controllers, DMA, PPU (`video/`), APU + expansion audio (`audio/`), iNES/NES 2.0 + 30+ mappers (`cartridge/`), Vs. UniSystem (`vs.omg`), and all 16 core hardware test suites (102 tests) |
| [state/](state/state.omg) | Crash-free `NNESST01` flat binary savestate codec and deterministic FNV-1a 64-bit state hash |
| [hardware/](hardware/README.md) | Self-contained NES-001 72-pin edge connector, DIP-28 mask ROM pinout, NES-CPU-07 motherboard footprints, pin-level NROM wiring verification, and NTSC composite encoder/receiver |
| [tests/](tests/console_tests.omg) | Facade, savestate roundtrip/determinism, reset/power-cycle, and hardware tests |
| [PROVENANCE.md](PROVENANCE.md) | Exact `CathedralOS/GameCom` source commit, migrated file inventory, and adaptations |

## Hardware Capabilities

- **CPU (`{silicon_mos}`)**: Cycle-accurate NMOS 6502 (Ricoh 2A03/2A07) with official + unofficial opcodes, KIL jam semantics, OAM/DMC DMA bus arbitration, and exact NMI/IRQ edge polling.
- **Video (`core/video/`)**: Dot-accurate NTSC 2C02 and PAL 2C07 PPU, sprite evaluation/overflow/zero-hit, delayed `$2001`/`$2004`/`$2006`/`$2007` pipelines, open-bus decay, RGB PPU (RP2C03/RP2C04/RC2C05) palettes, and optional NTSC composite millivolt encoder/receiver (`hardware/`).
- **Audio (`core/audio/`)**: Band-limited 48 kHz signed 16-bit mono PCM mixer covering 2A03 pulse/triangle/noise/DMC plus expansion audio for MMC5, Namco 163, VRC6, and Sunsoft 5B.
- **Cartridges (`core/cartridge/`)**: iNES & NES 2.0 decoding up to 2 MiB PRG+CHR, NROM, MMC1/SxROM/NES-EVENT, UxROM, CNROM, MMC3/MMC6/TxROM/TQROM, MMC5, AxROM, MMC2/MMC4, Bandai FCG (X24C01/24C02 serial EEPROM), Front Fareast Magic Card, Namco 129/163/175/340, Konami VRC1/VRC2/VRC4/VRC6, Sunsoft-3/4/FME-7, RAMBO-1, G101, multicarts, and Vs. UniSystem / PlayChoice-10 boards.
- **Savestates (`state/`)**: Atomic, crash-free (`reaches none`) flat binary `NNESST01` snapshots (32-byte header with FNV-1a payload integrity digest + CPU + board state + populated CHR-RAM slice) built for flat byte-copy checkpoint rings.

## Restoring a checkpoint

Mount the cartridge before calling `decode_state`. The save carries mutable hardware state and CHR RAM. The console supplies the immutable image, iNES header and trainer. The facade checks the loaded flag, PRG and CHR payload hash, payload length, mapper, variant, memory masks and selected fixed decoder properties before committing state. This catches different boards with identical PRG and CHR bytes. Version 2 adds a 20-byte trailer containing FNV-1a fingerprints of the 16-byte header and optional 512-byte trainer plus a copy of the profile flags. All three fields participate in the payload checksum and state hash. The trainer fingerprint covers the original cartridge bytes even after a game overwrites trainer RAM. Version 1 remains readable with its original payload and board checks. Keep the exact same cartridge file with each recording because older saves lack the two fingerprints.

## Validation

```powershell
omega build --compare-tests consoles/nes/core/build.omg
omega build --compare-tests consoles/nes/build.omg
```
