# GBA Hardware Core (`consoles/gba/core/`)

Pure, statically crash-free (`reaches none`, zero `Unsafe`) Game Boy Advance (`CPU AGB` SoC + Game Pak) hardware core in `CathedralOS/Nostalgia`, migrated from [`CathedralOS/Atlantis`](../PROVENANCE.md) (`df9997b`) on top of [`CathedralOS/Silicon`](../../../../Silicon). Zero OS, host, windowing, audio-driver, or GameCube/Wii dependencies.

## Entry Point

- **[`console.omg`](console.omg)** — Top-level `GbaConsole<'mem>` and lifetime-free `GbaConsoleState` driver wiring `silicon_arm::Arm7Tdmi`, `GbaBoard`, `EventWheel`, boot/reset, keypad input, JOYBUS/SIO transactions, cartridge hot-unplug, audio drain, framebuffer hashing, and VBlank-aligned frame execution (`run_gba_frame` / `run_gba_frame_with_cache`).

Follow **`execution/`** for the cycle-stepping and JIT-tier execution pipeline:

- [`execution/peripherals.omg`](execution/peripherals.omg) — Shared zero-copy `GbaRunView<'mem>`, peripheral catch-up (`sync_peripherals`), and event-horizon calculators (`next_hardware_horizon`, `has_per_scanline_dma`, `next_halted_horizon`).
- [`execution/tier1_chain.omg`](execution/tier1_chain.omg) — Direct ARM32/Thumb16 superblock chaining loop (`run_view_cycles_with_cache`), Tier 0 batched runner (`run_view_cycles`), single-step view runner (`step_view_instruction`), and instruction word/halfword lifters.
- [`execution/tier2_dispatch.omg`](execution/tier2_dispatch.omg) — Tier 2 native block provider dispatch (`try_tier2_provider_step`) and EWRAM/IWRAM SMC code-page dirty propagation.

Follow [the fast data bus](bus/fast_data.omg) for cached ARM and Thumb transfers. Its fallback goes through [the ordinary memory map](bus/memory_map.omg).

- [Reads](bus/memory/reads.omg) and [writes](bus/memory/writes.omg) dispatch by address. Both use [slice and lane access](bus/memory/access.omg) and [cartridge timing](bus/memory/timing.omg).
- [DMA transfers](bus/memory/transfers.omg) use those handlers for individual words. The [controller](bus/dma.omg) owns channel state and priority.
- [Storage](bus/memory/storage.omg) defines the board and borrowed memory. The memory map owns initialization, cache invalidation and CPU bus bindings.

For owned RAM buffers, the [AGB-001 and AGS-101 bridge](../../../apps/workbench/common/gba/gba_core.omg) uses [one NGBAST01 codec](savestate/buffers.omg). For a slice-backed console use [savestate.omg](savestate.omg). Both formats encode registers and events in [payload.omg](savestate/payload.omg). The bridge also owns [delta rewind](../../../apps/workbench/common/gba/rewind_delta.omg).

## Module Catalog

| Module | Responsibility |
| --- | --- |
| [`build.omg`](build.omg) | Package manifest (`nostalgia_gba_core`) and `AtlantisCoreTests::run` test group registration. |
| [`console.omg`](console.omg) | Thin `GbaConsole<'mem>` / `GbaConsoleState` driver: boot/reset, cache invalidation, keypad/SIO/cartridge controls, frame-boundary VCOUNT alignment (`cycles_to_next_frame_boundary`), audio drain, and framebuffer hashing. |
| [`execution/peripherals.omg`](execution/peripherals.omg) | Shared `GbaRunView<'mem>`, peripheral synchronization (`sync_peripherals`), and active/halted hardware event horizons. |
| [`execution/tier1_chain.omg`](execution/tier1_chain.omg) | Direct ARM32/Thumb16 Tier 1 superblock chaining engine, direct-fetch Tier 0 fallback, and batched cycle execution (`step_view_instruction`, `run_view_cycles`, `run_view_cycles_with_cache`). |
| [`execution/tier2_dispatch.omg`](execution/tier2_dispatch.omg) | Tier 2 native block provider dispatch (`try_tier2_provider_step`) and EWRAM/IWRAM dirty code-page SMC invalidation. |
| [`domains.omg`](domains.omg) | Named Omega domains for LCD coordinates, DMA/timer/BG indices, OAM/palette indices, EWRAM/IWRAM/VRAM offsets, and 4 KB delta-checkpoint page indices. |
| [`delta_checkpoint.omg`](delta_checkpoint.omg) | 4 KB dirty-page delta checkpoint engine (`GbaDeltaBase`, `GbaDeltaSnapshot`, sparse capture & restore). |
| [`memory_map.omg`](bus/memory_map.omg) | Physical GBA address map (`BIOS`, `EWRAM`, `IWRAM`, `MMIO`, `PRAM`, `VRAM`, `OAM`, `Game Pak ROM/SRAM/Flash/EEPROM`), waitstate/prefetch timing, open-bus & BIOS read latch, and `GbaRamBuffers`. |
| [`mmio_dispatch.omg`](bus/mmio_dispatch.omg) | 8/16/32-bit hardware MMIO register read/write decoder (`0x0400_0000..0x0400_03FF`). |
| [`ppu.omg`](ppu/ppu.omg) | PPU public facade, priority-ordered scanline compositor, windowing (`WIN0/WIN1/WINOUT/OBJWIN`), color special effects (`BLDCNT`/`BLDALPHA`/`BLDY`), `sync_ppu` scanline timing, and FNV-1a framebuffer hash. |
| [`ppu_registers.omg`](ppu/ppu_registers.omg) | PPU state struct (`GbaPpu`), 28-bit signed affine reference latches, `DISPSTAT`/`VCOUNT` IRQ triggers, and `ScanlineBuffer`. |
| [`ppu_tiled.omg`](ppu/ppu_tiled.omg) | Regular 4bpp/8bpp tiled backgrounds (Modes 0/1) and bitmap Modes 3/4/5 (including direct Mode 4 fast path). |
| [`ppu_affine.omg`](ppu/ppu_affine.omg) | Affine rotation/scaling 8bpp backgrounds (`BG2`/`BG3` in Modes 1 & 2) with 20.8 fixed-point matrices and wraparound. |
| [`ppu_sprites.omg`](ppu/ppu_sprites.omg) | 128-entry OAM rasterizer (4bpp/8bpp, 8×8..64×64, 1D/2D mapping, regular & affine double-size sprites, OBJ window, semi-transparent OBJs). |
| [`apu.omg`](io/apu.omg) | APU public facade (`GbaApu`), MMIO write dispatch (`0x060..0x0A7`), stereo PSG + Direct Sound mixer, and 32,768 Hz 16-bit PCM ring buffer (`sync_apu`, `drain_audio_samples`). |
| [`apu_psg.omg`](io/apu_psg.omg) | 4 legacy Game Boy PSG channels (`Pulse 1 + Sweep`, `Pulse 2`, `Dual-Bank Wave RAM`, `LFSR Noise`), 512 Hz frame sequencer, and PSG stereo evaluation. |
| [`apu_dma.omg`](io/apu_dma.omg) | Direct Sound FIFO A/B 32-byte ring queues, timer-driven FIFO popping & DMA refill triggers, and Direct Sound stereo mixing. |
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
