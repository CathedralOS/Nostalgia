# NES Console Provenance

- **Upstream Repository**: `CathedralOS/GameCom`
- **Source Commit**: `5ee1c18`
- **Target Package**: `nostalgia_console_nes` (`consoles/nes/`) and `nostalgia_nes_core` (`consoles/nes/core/`)
- **External Dependencies**: `{omega}`, `{silicon_mos}` (`../Silicon/processors/mos`) — zero imports from `apps/` or `host/`, zero `crashes?` and zero `Unsafe` in runtime code.

## Migrated Files

### 1. Core Hardware (`GameCom/core/` -> `consoles/nes/core/`)
All 59 Omega source files and documentation were migrated intact:
- Top-level board/bus/clocking/controllers/startup/Vs. cabinet: `board.omg`, `bus_trace.omg`, `clocking.omg`, `console.omg`, `controllers.omg`, `cpu_bus.omg`, `startup.omg`, `vs.omg`, `build.omg`, `README.md`.
- Audio (`core/audio/`): `apu.omg`, `channel.omg`, `kernel.omg`, `mixer.omg`, `mmc5_audio.omg`, `namco_audio.omg`, `sunsoft_audio.omg`, `vrc6_audio.omg`.
- Cartridge & Mappers (`core/cartridge/`): `bandai.omg`, `banks.omg`, `cartridge.omg`, `eeprom.omg`, `g101.omg`, `ines.omg`, `magic_boot.omg`, `magic_card.omg`, `mmc1.omg`, `mmc2.omg`, `mmc5.omg`, `multicart.omg`, `namco163.omg`, `namco210.omg`, `nes_event.omg`, `prg_ram.omg`, `rambo.omg`, `rom_bus.omg`, `sunsoft.omg`, `sunsoft3.omg`, `vrc1.omg`, `vrc4.omg`, `vrc6.omg`, `vrc_irq.omg`.
- Video (`core/video/`): `background.omg`, `oam.omg`, `ppu.omg`, `ppu_bus.omg`, `registers.omg`, `rgb_ppu.omg`, `scanout.omg`, `scroll.omg`, `sprite.omg`, `sprite_eval.omg`.
- Core hardware test suites (`core/tests/`): `assertions.omg` plus all 16 test suites (`apu_tests.omg`, `bandai_tests.omg`, `board_tests.omg`, `controller_tests.omg`, `dma_tests.omg`, `magic_tests.omg`, `mmc1_tests.omg`, `mmc5_tests.omg`, `namco_tests.omg`, `nes_event_tests.omg`, `sprite_tests.omg`, `sunsoft_tests.omg`, `video_tests.omg`, `vrc_tests.omg`, `vrc6_tests.omg`, `vs_tests.omg`).

### 2. Physical Hardware Models (`GameCom/physical/` -> `consoles/nes/hardware/`)
The 6 self-contained hardware/signal modules with no external Fabrica pin dependencies were migrated:
- `physical/edge/cartridge.omg` -> `hardware/cartridge.omg`
- `physical/edge/mask_rom.omg` -> `hardware/mask_rom.omg`
- `physical/motherboard.omg` -> `hardware/motherboard.omg`
- `physical/nrom.omg` -> `hardware/nrom.omg`
- `physical/composite.omg` -> `hardware/composite.omg`
- `physical/receiver.omg` -> `hardware/receiver.omg`

Historical Fabrica-pinned modules (`physical/cables.omg`, `physical/eda/`, `physical/layout/`, `physical/capture/`, `physical/monitor/`) and GameCom's SDL/CLI host applications (`apps/`, `lab/`, `tests/oracle/`) were not migrated into `consoles/nes/` to preserve `docs/dependency-rules.md` isolation.

## Adaptations Made

1. **Package & Dependency Rewiring**:
   - Renamed core package from `gamecom_core` to `nostalgia_nes_core`.
   - Pointed `{silicon_mos}` dependency directly at `../../../../Silicon/processors/mos` (`consoles/nes/core/build.omg`) and `../../../Silicon/processors/mos` (`consoles/nes/build.omg`).
   - Updated `hardware/` package imports from `{gamecom_core}` / `{gamecom_edge}` to `{nostalgia_nes_core}` and sibling relative paths.
2. **Omega Language Dispatch Compliance (`[terminal-match]` / `[transition-arm-block]`)**:
   - Updated 41 files in `consoles/nes/core/` and 3 files in `consoles/nes/hardware/` to conform to Omega's local-`match` / terminal-`transition` rules without altering any hardware or test semantics:
     - Converted terminal value-returning `match` expressions to `transition` (or bound local `match` results before returning when arms contain blocks or intermediate calls).
     - Terminated unit-valued trailing `match` statements with `;`.
     - Lifted statement blocks and intermediate calls out of `transition` arms and guards into local `match` statements or helper machines while preserving `terminates by` proofs.
3. **Nostalgia Exterior & Flat Savestate Codec (New)**:
   - Added `consoles/nes/console.omg` exposing `NesConsole`, `NesRegion`, `NesDeterministicProfile`, `create_console`, `load_ines_cartridge`, `step_cycles`, `step_frame`, `pixel_buffer_indexed8`, `audio_samples`, `encode_state`, `decode_state`, `state_hash`, `reset_console`, and `power_cycle`.
   - Added `consoles/nes/state/` (`state.omg`, `wire.omg`, `sections.omg`) implementing the crash-free `NNESST01` flat binary savestate codec with FNV-1a 64-bit integrity/determinism hashing.
   - Added `consoles/nes/build.omg` (`nostalgia_console_nes`) and `consoles/nes/tests/console_tests.omg`.
