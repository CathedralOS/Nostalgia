# Provenance: `consoles/gba`

- **Source Repository**: `CathedralOS/Atlantis`
- **Source Commit**: `435ac38` (synced upstream from initial `df9997b` migration; includes clean-room GBA BIOS, Seiko S-3511A RTC / Solar / Gyro GPIO, dual-bank Wave RAM, packed-u64 Thumb16 superblock cache, `AGB-CPU-01` 4-layer PCB, and OEM `AGB-001` CAD + Pixel Painter workbench)
- **Migration Target**: `CathedralOS/Nostalgia` — `consoles/gba/` (`nostalgia_console_gba`, `nostalgia_gba_core`, `nostalgia_console_gba_hardware`) & `apps/workbench/agb001/`
- **Silicon / Fabrica Foundations**: Sibling `CathedralOS/Silicon` (`core`, `memory`, `execution`, `interconnects`, `processors/arm`) and `CathedralOS/Fabrica@8148d50`

## Migrated Files (`consoles/gba/core/`)

All 17 hardware core modules from `CathedralOS/Atlantis/core/` were migrated directly into `consoles/gba/core/` with zero `crashes?` and zero `Unsafe` in runtime code (`reaches none`):

- `apu.omg`
- `build.omg` (re-targeted to package `nostalgia_gba_core` and `../../../../Silicon/...`)
- `cartridge.omg`
- `console.omg`
- `dma.omg`
- `input_tape.omg`
- `interrupts.omg`
- `memory_map.omg`
- `mmio_dispatch.omg`
- `ppu.omg`, `ppu_affine.omg`, `ppu_registers.omg`, `ppu_sprites.omg`, `ppu_tiled.omg`
- `savestate.omg` (preserved `ATLSST01` codec verbatim; lifted `apply_verified_gba_savestate_payload` as a public entry point so `consoles/gba/state/savestate.omg` shares the single payload reader with zero buffer copy)
- `sio.omg`
- `timers.omg`
- `tests.omg` (all 20 `AtlantisCoreTests::run` Psi + native differential tests preserved)

## Nostalgia Adaptations

1. **Standard Console Exterior (`consoles/gba/console.omg`, `build.omg`, `tests.omg`)**:
   - Added Diablo-room facade package `nostalgia_console_gba` exposing `GbaConsole`, `GbaDeterministicProfile`, `create_console`, `load_rom_cartridge`, `step_cycles`, `step_frame`, `pixel_buffer_rgb555`, `audio_samples`, JOYBUS/SIO coupled-island helpers (`joybus_set_contact`, `joybus_exchange`, `sio_exchange_multiplayer`, `sio_exchange_normal_32`), `encode_state`, `decode_state`, `state_hash`, `reset_console`, and `power_cycle`.
   - Bridged `GbaDeterministicProfile` onto `runtime/machines` (`DeterministicHardwareProfile`, exact rational `16_777_216 / 1 Hz` `RationalClock`, `FrameDescriptor`, `AudioFormat`, and structured `FaultVerdict`) and `media/cartridges` (`GbaHeaderInfo`).
2. **Pre-Mutation Verified Savestate Layer (`consoles/gba/state/savestate.omg`)**:
   - Added canonical `NGBAST01` header encoding while preserving seamless `ATLSST01` legacy decode compatibility.
   - Added read-only `verify_gba_state_integrity` pre-mutation pass verifying magic, version, buffer bounds, FNV-1a 64-bit checksum, `EventWheel` count, all 7 memory-bank length prefixes against target backing slices, and exact payload consumption (rejecting trailing bytes) before mutating any live `GbaConsole` state.
   - Added zero-allocation `compute_gba_state_hash` for `runtime/timeline` checkpoint hashing and cross-run determinism checks.
3. **Standalone Apps Not Migrated**:
   - `Atlantis/apps/desktop/` and `Atlantis/apps/headless/` remain in `CathedralOS/Atlantis`; Nostalgia composes unified host frontends under `apps/{desktop,cli,bench,workbench}/`.
