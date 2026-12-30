# Game Boy / Game Boy Color (`consoles/gbc/`)

*Hardware target: **CGB-001** (Game Boy Color, with full DMG backward compatibility).*

Pure, statically crash-free (`reaches none`, zero `Unsafe`) Game Boy / Game Boy Color console room inside `CathedralOS/Nostalgia`, built on [`CathedralOS/Silicon/processors/sm83`](../../../Silicon/processors/sm83) and integrated with Nostalgia's `runtime/machines` and `media/cartridges` layers.

## Room Layout

| Path | Responsibility |
| --- | --- |
| [`console.omg`](console.omg) | Standard Nostalgia console facade (`GbcConsole<'mem>`, `GbcDeterministicProfile`, `create_console`, `load_rom_cartridge`, `step_cycles`, `step_frame`, `pixel_buffer_rgb555`, `audio_samples`, `set_joypad_mask`, `set_hardware_volume`, `unplug_cartridge`, `reset_console`, `power_cycle`, `encode_state`, `verify_state_integrity`, `decode_state`, `state_hash`). |
| [`core/`](core/README.md) | `nostalgia_gbc_core` — Sharp SM83 CPU + direct-mapped decoded block/superblock cache (`sm83_block_cache.omg`) with SMC invalidation & horizon-bounded batch-sync, fast tile-span CGB/DMG PPU (`ppu.omg`), 4-channel 44.1 kHz stereo APU (`apu.omg`) with `hardware_volume` & `drain_audio_pcm`, MBC1/2/3+RTC/5 cartridge banking (`memory.omg`), Timers/Joypad/Serial/IR/Double-Speed/HDMA (`timers_io.omg`), clean-room post-boot initializer (`boot_rom.omg`), and built-in 32 KiB interactive CGB demo ROM (`demo_rom.omg`). |
| [`state/savestate.omg`](state/savestate.omg) | Canonical `NGBCST01` binary savestate codec, FNV-1a 64-bit payload checksum verification, read-only pre-mutation structural + memory-bank integrity verifier (`verify_gbc_state_integrity`), and zero-allocation deterministic `compute_gbc_state_hash`. |
| [`hardware/`](hardware/) | Physical CGB-001 `.fab` schematic/PCB netlist and sculpted 3D enclosure mesh. |
| [`tests.omg`](tests.omg) | Facade lifecycle, `NGBCST01` savestate round-trip, pre-mutation tamper rejection, rewind/checkpoint determinism + `.ntas`-style input replay, and block-cache differential equivalence suite (`GbcConsoleTests::run`). |
| [`build.omg`](build.omg) | Package manifest (`nostalgia_console_gbc`) depending only downward on `core/`, `runtime/machines`, `media/cartridges`, and `Silicon`. |
| [`PROVENANCE.md`](PROVENANCE.md) | Upstream provenance and Nostalgia integration notes. |

## Savestate layout

Start at [savestate.omg](state/savestate.omg) for the NGBCST01 header, checksum, wire order and restore gate. Keep each device writer next to its reader in [fields.omg](state/fields.omg). [Banks](state/banks.omg) checks all nine length prefixes before restore can change the board. [Fingerprint](state/fingerprint.omg) hashes the fields used by replay and rewind independently of the payload checksum.

## Hardware Specifications

- **CPU**: Sharp SM83 @ exact rational master clock `4,194,304 / 1 Hz` (`1.048576 MHz` M-cycles normal, `2.097152 MHz` in CGB `KEY1` double-speed; `70,224` dots/frame, ~59.7275 Hz).
- **Video**: `160 × 144` RGB555 (`46,080` bytes/frame, `10:9` aspect ratio), 8×4 CGB BG & OBJ palettes (`BCPS`/`BCPD`, `OCPS`/`OCPD`), 2 VRAM banks (`VBK`), 40 OAM sprites (10/scanline, 8×8 & 8×16), GDMA & HBlank HDMA, and DMG compatibility.
- **Audio**: `44,100 Hz` stereo signed 16-bit PCM (`hardware_volume` 0..255 + `drain_audio_pcm`), 4 hardware channels (Pulse 1 w/ sweep, Pulse 2, 32×4-bit Wave RAM, LFSR Noise), 512 Hz frame sequencer.
- **Cartridges**: `ROM-ONLY`, `MBC1`, `MBC2`, `MBC3 (+ RTC latch)`, `MBC5`, battery-backed 32 KiB SRAM, and hot-unplug open-bus (`0xFF`).

## Verification Commands

```sh
# Dependency DAG & zero-Unsafe boundary check
/tmp/nostalgia_boundary_check

# Psi + Native differential tests (7 core tests + 5 facade/state/replay tests)
$OMEGA build --compare-tests --target macos_x86_64 --build-dir /tmp/gbc_core_check consoles/gbc/core/build.omg
$OMEGA build --compare-tests --target macos_x86_64 --build-dir /tmp/gbc_facade_check consoles/gbc/build.omg
```
