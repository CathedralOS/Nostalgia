# `consoles/n64` — Nintendo 64 (`NUS-001` / `NUS-CPU-04`)

Pure-Omega, hardware-faithful, statically crash-free (`reaches none`, zero `Unsafe`) Nintendo 64 emulation core, deterministic savestate & physical device-event TAS layer, and Fabrica physical hardware model (`NUS-CPU-04` 4-layer mainboard + `NUS-01A-01` cartridge PCB + `.fab` circuits + `NUS-001` shell).

## Signal and display processors (`Silicon`)

The discrete N64 RCP silicon blocks live in `CathedralOS/Silicon/` and are wired onto the `NUS-CPU-04` motherboard in `core/`:

- **CPU (`Silicon/processors/mips/`)**: NEC VR4300 MIPS III core, L1 I/D-cache, 32-entry TLB, COP1 FPU, and Tier 1/2 execution.
- **RSP (`Silicon/processors/rsp/`)**: Reality Signal Processor (`rsp.omg`, scalar decoder `scalar.omg`, 128-bit Vector Unit `vu.omg`, vector memory `vmem.omg`, and 2D SP DMA `dma.omg`), linked to the board via `RspBusInterface`.
- **RDP (`Silicon/video/rdp/`)**: Reality Display Processor (`rdp.omg`, 4 KiB TMEM `tmem.omg` & `tmem/`, 2-cycle combiner `combiner.omg`, blender `blender.omg`, rectangles `rects.omg`, subpixel triangle walker `triangle.omg`, and `commands/`), linked to the board via `RdpBusInterface`.
- **VI (`Silicon/video/vi/`)**: Reality Video Interface scanout & DAC filter pipeline (`vi_scanout.omg`: blanking, 16/32 bpp decode, 5×3 silhouette AA, 3-px divot, gamma/dither, resampler), fed via `ViScanoutRegisters`.
- **Memory & Joybus (`Silicon/memory/`, `Silicon/interconnects/`)**: Macronix `MX29L1100` FlashRAM (`mx29l1100.omg`), 4K/16K 8-byte Block EEPROM (`block_eeprom.omg`), 9-bit RDRAM hidden-bit plane (`rdram9.omg`), and Joybus 1-wire CRC-8/CRC-5 protocol (`n64_joybus.omg`).

## Portable savestates

Start at [savestate_codec.omg](state/savestate_codec.omg) for I64S v2 offsets, section order, validation and cache invalidation. [wire.omg](state/codec/wire.omg) handles little-endian fields and block copies. Keep each new field in the same position in both directions in its device file.

Follow the register cursor through [VR4300](state/codec/cpu.omg), [RSP](state/codec/rsp.omg), [RDP](state/codec/rdp.omg), [RCP interfaces](state/codec/io.omg) and [PIF and clocks](state/codec/devices.omg). The [board tests](tests.omg) pin file offsets independently of round-trip and replay checks.

## Room Structure

- `console.omg` — Uniform Nostalgia console facade (`nostalgia_console_n64`) bridging onto `runtime/machines` (`93_750_000 / 1 Hz` `RationalClock`, `DeterministicHardwareProfile`, `FrameDescriptor`, `AudioFormat`) and `media/cartridges` (`N64HeaderInfo`).
- `core/` — Pure-LLE `nostalgia_n64_core` (`NEC VR4300` MIPS III via `Silicon/processors/mips`, exact 2:3 `RCP` clock, `RSP` VU/SU + DMA, pixel-exact `RDP` rasterizer/combiner/blender + 9-bit RDRAM coverage, `VI` 5×3 silhouette AA scanout, `AI`/`PI`/`SI`/`RI`, `PIF`/`CIC`/Joybus/`NUS-020` VRU mic).
- `state/` — Portable `"I64S"` binary savestate codec, instant savestate slots, subframe-exact physical device-event `"I64M"` TAS engine, and deterministic state/frame hashing.
- `hardware/` — Physical `NUS-001` / `NUS-CPU-04` / `NUS-01A-01` Fabrica hardware engineering package (`nostalgia_console_n64_hardware`), `.fab` circuits, power tree, and physical cable rig.

Use the [headless replay tool](../../tools/n64_replay/README.md) for
fixed-budget CPU timings and bytewise state comparisons on the
N64NICCC, Cube and LZ77 demos.
