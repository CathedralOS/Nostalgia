# Game Boy and Game Boy Color core

Start in [console.omg](console.omg) for boot, frame stepping and the SM83 bus implementation. The [board facade](../console.omg) uses this API. [board.omg](board.omg) holds shared state and owns code invalidation.

- For timed accesses, follow [reads](bus/reads.omg) or [writes](bus/writes.omg). The [scheduler](bus/scheduler.omg) advances devices and [DMA](bus/dma.omg).
- For a cached step, [execution](blocks/execution.omg) sets the time budget and handles [decode](blocks/decode.omg) on a miss. [Instructions](blocks/instructions.omg) use [register operands](blocks/operands.omg) and [direct memory](blocks/inline_memory.omg). Keep accesses with side effects on the synchronized bus path.
- [sm83_block_cache.omg](sm83_block_cache.omg) defines the cache layout, operation packing and valid block slots. Keep the cache-on and cache-off runs equivalent when changing any path.

## Following a scanline

Start at [ppu.omg](ppu.omg) for LCD register writes, mid-line flushes and stepping. [Timing](ppu/timing.omg) computes Mode 3 penalties. [Scanline](ppu/scanline.omg) selects sprites and sends each visible range to the [background](ppu/background.omg) and [sprite](ppu/sprites.omg) renderers. Both use [palette and tile helpers](ppu/palette.omg). DMG [OAM corruption](ppu/oam.omg) runs only after the driver checks the access window.

## Following a sound register

Start at [apu.omg](apu.omg) for bus access, power gating and sample output. [Register writes](apu/writes.omg) and [channel clocks](apu/clocks.omg) share the [channel calculations](apu/channels.omg). The [mixer](apu/mixer.omg) samples the resulting [APU state](apu/state.omg) and routes the four channels to stereo PCM.

## Module Catalog

| Module | Responsibility |
| --- | --- |
| [`build.omg`](build.omg) | Package manifest (`nostalgia_gbc_core`), `silicon_sm83` dependency, and `CoreGbcTests::run` test registration. |
| [`memory.omg`](memory.omg) | Zero-valid `GbcMemory` storage (`VRAM`, `WRAM`, `OAM`, `HRAM`, `SRAM`, `BG/OBJ CRAM`, `160×144 RGB555 framebuffer`, `audio_pcm`), Wasm-safe slice helpers, and `CartridgeState` supporting `ROM-ONLY`, `MBC1`, `MBC2`, `MBC3 (+ RTC latch)`, `MBC5`, and hot-unplug open-bus (`0xFF`). |
| [`ppu.omg`](ppu.omg) | 160×144 CGB + DMG PPU with variable Mode 3 timing and 70,224 dots per frame, STAT IRQ rising-edge blocking, CGB `VBK`/`BCPS`/`BCPD`/`OCPS`/`OCPD`, BG attributes, Window internal line counter, and 40 OAM sprites (10/scanline, 8×8 & 8×16, CGB vs DMG priority). |
| [`apu.omg`](apu.omg) | Full 4-channel DMG/CGB APU (`Pulse 1` w/ sweep, `Pulse 2`, 32×4-bit `Wave`, LFSR `Noise`), `NR50`/`NR51`/`NR52`, 512 Hz frame sequencer, 44.1 kHz stereo PCM mixer, volume scale/mute perturbation, and FNV-1a audio hash. |
| [`timers_io.omg`](timers_io.omg) | 16-bit internal `DIV` counter + `TIMA`/`TMA`/`TAC` falling-edge timer & IRQ, active-low `P1`/`JOYP` matrix & IRQ, `SB`/`SC` Serial transfer & IRQ, CGB `RP` Infrared (`0xFF56`), `KEY1` double-speed (`0xFF4D`), `SVBK` WRAM banking (`0xFF70`), and `HDMA1..HDMA5` state. |
| [`boot_rom.omg`](boot_rom.omg) | Clean-room pure-Omega CGB/DMG post-boot CPU, I/O, and default RGB555 CRAM palette initializer (zero proprietary code or data). |
| [`demo_rom.omg`](demo_rom.omg) | Clean-room 32 KiB SM83 interactive CGB demo ROM (`build_demo_rom`) featuring 8 vivid CGB palettes, animated multi-palette checkerboard, controllable hero sprite (D-pad/A/B/Start/Select), and Pulse Ch1 chimes. |
| [`tests.omg`](tests.omg) | `Psi == Native` regression tests (`CoreGbcTests::run`) covering demo ROM CGB color rendering & input, double-speed & VRAM/WRAM banking, GDMA/HDMA, MBC1/MBC3+RTC/MBC5, timers/joypad/serial/IR/APU, perturbations, and determinism. |

## Verification

Run both plans from the repository root with a sibling Silicon checkout.

```sh
omega build --offline --compare-tests consoles/gbc/core/build.omg
omega build --offline --compare-tests consoles/gbc/build.omg
```
