# GBA Hardware Core (`consoles/gba/core/`)

Pure, statically crash-free (`reaches none`, zero `Unsafe`) Game Boy Advance (`CPU AGB` SoC + Game Pak) hardware core in `CathedralOS/Nostalgia`, migrated from [`CathedralOS/Atlantis`](../PROVENANCE.md) (`df9997b`) on top of [`CathedralOS/Silicon`](../../../../Silicon). Zero OS, host, windowing, audio-driver, or GameCube/Wii dependencies.

## Entry Point

- **[`console.omg`](console.omg)** — Top-level `GbaConsole<'mem>` wiring `silicon_arm::Arm7Tdmi` with the GBA motherboard (`GbaBoard`), event-horizon scanline batching, Tier 1 SMC-guarded micro-op superblock acceleration (`GbaExecutionCache`), VBlank-aligned frame execution (`run_gba_frame` / `run_gba_frame_with_cache`), keypad input, JOYBUS/SIO transactions, and cartridge hot-unplug.

Follow [the fast data bus](bus/fast_data.omg) for cached ARM and Thumb transfers. Its fallback goes through [the ordinary memory map](bus/memory_map.omg).

- [Reads](bus/memory/reads.omg) and [writes](bus/memory/writes.omg) dispatch by address. Both use [slice and lane access](bus/memory/access.omg) and [cartridge timing](bus/memory/timing.omg).
- [DMA transfers](bus/memory/transfers.omg) use those handlers for individual words. The [controller](bus/dma.omg) owns channel state and priority.
- [Storage](bus/memory/storage.omg) defines the board and borrowed memory. The memory map owns initialization, cache invalidation and CPU bus bindings.

For owned RAM buffers, the [AGB-001](../../../apps/workbench/agb001/gba_core.omg) and [AGS-101](../../../apps/workbench/ags101/gba_core.omg) bridges share [one NGBAST01 codec](savestate/buffers.omg). For a slice-backed console use [savestate.omg](savestate.omg).

## Module Catalog

| Module | Responsibility |
| --- | --- |
| [`build.omg`](build.omg) | Package manifest (`nostalgia_gba_core`) and `AtlantisCoreTests::run` test group registration. |
| [`console.omg`](console.omg) | Top-level `GbaConsole`, event-horizon scheduler, Tier 1 superblocks, frame-boundary VCOUNT alignment (`cycles_to_next_frame_boundary`), audio drain, and framebuffer hashing. |
| [`memory_map.omg`](bus/memory_map.omg) | Physical GBA address map (`BIOS`, `EWRAM`, `IWRAM`, `MMIO`, `PRAM`, `VRAM`, `OAM`, `Game Pak ROM/SRAM/Flash/EEPROM`), waitstate/prefetch timing, open-bus & BIOS read latch, and `GbaRamBuffers`. |
| [`mmio_dispatch.omg`](bus/mmio_dispatch.omg) | 8/16/32-bit hardware MMIO register read/write decoder (`0x0400_0000..0x0400_03FF`). |
| [`ppu.omg`](ppu/ppu.omg) | PPU public facade, priority-ordered scanline compositor, windowing (`WIN0/WIN1/WINOUT/OBJWIN`), color special effects (`BLDCNT`/`BLDALPHA`/`BLDY`), `sync_ppu` scanline timing, and FNV-1a framebuffer hash. |
| [`ppu_registers.omg`](ppu/ppu_registers.omg) | PPU state struct (`GbaPpu`), 28-bit signed affine reference latches, `DISPSTAT`/`VCOUNT` IRQ triggers, and `ScanlineBuffer`. |
| [`ppu_tiled.omg`](ppu/ppu_tiled.omg) | Regular 4bpp/8bpp tiled backgrounds (Modes 0/1) and bitmap Modes 3/4/5 (including direct Mode 4 fast path). |
| [`ppu_affine.omg`](ppu/ppu_affine.omg) | Affine rotation/scaling 8bpp backgrounds (`BG2`/`BG3` in Modes 1 & 2) with 20.8 fixed-point matrices and wraparound. |
| [`ppu_sprites.omg`](ppu/ppu_sprites.omg) | 128-entry OAM rasterizer (4bpp/8bpp, 8×8..64×64, 1D/2D mapping, regular & affine double-size sprites, OBJ window, semi-transparent OBJs). |
| [`apu.omg`](io/apu.omg) | Direct Sound FIFO A/B DMA audio + 4 legacy DMG channels (`Pulse 1/2`, `Wave`, `Noise`), 32,768 Hz stereo PCM synthesizer. |
| [`dma.omg`](bus/dma.omg) | 4-channel GBA DMA controller (`DMA0`–`DMA3`) with Immediate, VBlank, HBlank, and Direct Sound FIFO triggers. |
| [`timers.omg`](bus/timers.omg) | 4-channel 16-bit hardware timers (`TM0`–`TM3`) with prescalers, cascade chaining, IRQ, and APU FIFO overflow triggers. |
| [`interrupts.omg`](bus/interrupts.omg) | `IE`/`IF`/`IME` controller, write-1-to-clear acknowledgment, and `HALTCNT` low-power Halt/Stop wake logic. |
| [`cartridge.omg`](io/cartridge.omg) | Detachable Game Pak slot (`SRAM`, `Flash64`/`Flash128` NOR state machine, `EEPROM` 512B/8KB serial bitstream, GPIO RTC/rumble/solar/gyro, hot-unplug open-bus + `IRQ_GAMEPAK`). |
| [`sio.omg`](io/sio.omg) | Serial I/O (`Normal`, `Multi-Player`, `UART`, `JOYBUS` link cable pins). |
| [`savestate.omg`](savestate.omg) | Deterministic `ATLSST01` binary savestate codec with FNV-1a payload checksum verification (wrapped with `NGBAST01` + pre-mutation integrity checks in [`../state/savestate.omg`](../state/savestate.omg)). |
| [`input_tape.omg`](io/input_tape.omg) | Deterministic `ATLTAS01` (`.gtas`) TAS input-tape codec & replay engine (keypad masks, mid-run `UnplugCartridge` events, final RGB555 framebuffer hash verification). |
| [`tests.omg`](tests.omg) | 20 Psi + Native hardware regression tests (`AtlantisCoreTests::run`). |

## Verification Commands

```powershell
# Run all 20 hardware tests on both Psi interpreter and Native target
omega build --compare-tests consoles/gba/core/build.omg
```
