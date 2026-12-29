# Game Boy Advance (`consoles/gba/`)

*Historical identity: **Atlantis** (`CathedralOS/Atlantis`, migrated from commit `df9997b`).*

Pure, statically crash-free (`reaches none`, zero `Unsafe`) Game Boy Advance (`CPU AGB` SoC + Game Pak) console room inside `CathedralOS/Nostalgia`, built on [`CathedralOS/Silicon`](../../../Silicon) and integrated with Nostalgia's `runtime/machines` and `media/cartridges` layers.

## Room Layout

| Path | Responsibility |
| --- | --- |
| [`console.omg`](console.omg) | Standard Nostalgia console facade (`GbaConsole<'mem>`, `GbaDeterministicProfile`, `create_console`, `load_rom_cartridge`, `step_cycles`, `step_frame`, `pixel_buffer_rgb555`, `audio_samples`, JOYBUS/SIO link helpers, `encode_state`, `decode_state`, `state_hash`, `reset_console`, `power_cycle`). |
| [`core/`](core/README.md) | `nostalgia_gba_core` — GBA motherboard silicon (`memory_map` waitstates/prefetch/open-bus/BIOS latch, modular `ppu` scanline compositor with Modes 0–5/windowing/color SFX/128 OAM sprites, `apu` 32,768 Hz stereo PCM, `dma`, `timers`, `interrupts`, `sio` Normal/Multi/UART/JOYBUS pins, detachable `cartridge` with SRAM/Flash/EEPROM/GPIO sensors, `savestate` `ATLSST01`, `input_tape` `ATLTAS01`, and `console` wiring `silicon_arm::Arm7Tdmi` + Tier 1 SMC-guarded superblocks). |
| [`state/savestate.omg`](state/savestate.omg) | `NGBAST01` savestate codec (with legacy `ATLSST01` decode compatibility), FNV-1a 64-bit checksum verification, read-only pre-mutation structural + memory-size integrity verification, and zero-allocation `compute_gba_state_hash`. |
| [`tests.omg`](tests.omg) | Facade, `NGBAST01`/`ATLSST01` savestate, pre-mutation integrity, JOYBUS/SIO coupled-island link, and Tier 1 cache tests (`GbaConsoleTests::run`). |
| [`build.omg`](build.omg) | Package manifest (`nostalgia_console_gba`) depending only downward on `core/`, `runtime/machines`, `media/cartridges`, and `Silicon`. |
| [`PROVENANCE.md`](PROVENANCE.md) | Exact upstream commit (`CathedralOS/Atlantis@df9997b`), migrated file inventory, and Nostalgia adaptations. |

## Hardware Specifications & Verified Accuracy (Atlantis Heritage)

- **CPU**: ARM7TDMI (`CPU AGB`) @ exact rational master clock `16,777,216 / 1 Hz` (`280,896` cycles/frame, ~59.7275 Hz, VBlank-aligned `VCOUNT = 0` frame boundaries).
- **Video**: `240 × 160` RGB555 (`76,800` bytes/frame, `3:2` aspect ratio), Modes 0–5, 28-bit affine backgrounds, 128 OAM sprites, `WIN0`/`WIN1`/`WINOUT`/`OBJWIN`, and 5-bit `BLDCNT`/`BLDALPHA`/`BLDY` color special effects.
- **Audio**: `32,768 Hz` stereo signed 16-bit PCM (`16,777,216 / 512` cycles/sample), Direct Sound FIFOs A & B + 4 DMG PSG channels.
- **Link & Coupled Islands**: `JOYBUS` (`0x00`/`0xFF`/`0x14`/`0x15`, device ID `0x0004`) wired to `silicon_interconnects::joybus_wire` for GameCube SI ↔ GBA coupled `ClockIsland` sessions, plus 4-GBA Multi-Player 16-bit and Normal 8/32-bit link cables via `silicon_interconnects::serial_link`.
- **Save Media**: SRAM, NOR Flash 64 KB / 128 KB, Serial EEPROM 512 B / 8 KB (auto-detect), GPIO (RTC / Solar / Tilt / Gyro / Rumble), and mid-run cartridge hot-unplug open-bus + `IRQ_GAMEPAK`.
- **Atlantis Baseline Accuracy**: 45/45 retail GBA ROM clean-boot sweep; differential pixel verification vs `libmgba` (100.00% exact on *Metroid Fusion*, 100.00% within 1 RGB555 step on *The Minish Cap* and *Advance Wars*, 99.43% exact on *Pokemon Emerald*).

## Verification Commands

```powershell
# Dependency DAG & zero-Unsafe boundary check
omega run tools/boundary_check/build.omg

# Psi + Native differential tests (20 core tests + 5 facade/state/link tests)
omega build --compare-tests consoles/gba/core/build.omg
omega build --compare-tests consoles/gba/build.omg
```
