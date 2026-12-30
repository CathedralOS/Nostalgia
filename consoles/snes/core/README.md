# SNES core

The [SNES facade](../console.omg) calls [console.omg](console.omg) to run the W65C816 against [board state](board.omg). Choose a path by the hardware event.

- **CPU access** starts at [the memory map](bus/memory.omg). Follow [I/O](bus/io.omg) for registers or [the cartridge](cartridge/cartridge.omg) for the loaded medium and its [enhancement chips](chips/).
- **Tier 1** starts at `console.frame_tier1`. The [bus adapter](bus/tier1.omg) grants an exclusive interval up to the next beam, IRQ or joypad event. Fixed-map upper-half ROM instruction fetches, same-bank table reads and contiguous WRAM transfers can run there. The caller supplies a worker-local Silicon cache and flushes it when remounting an image. The [TAS runner](../../../apps/snes/search/README.md) exercises this path against serial replay.
- **Tier 2** uses `console.frame_tier1_with` and the same event limits. The [bus adapter](bus/tier1.omg) describes low WRAM mirrors and the two full WRAM banks to the emitter. Linked blocks share the Tier 1 deadline and polling exits. The [search runner](../../../apps/snes/search/tier2.omg) supplies a profiler or a loaded pack. The board never invokes a compiler or owns native handles.
- **Headless search** can [share work before input](../../../apps/snes/search/prefix.omg). The [field loop](console.omg) exposes its normal step and resumes from a worker-local restore with the same watchdog and polling history.
- **Time and transfers** start at [timing](clock/timing.omg). [General DMA](bus/dma/driver.omg) steps one byte at a time for snapshots. Field runners can group forward storage reads before the next beam event. [HDMA](bus/dma/hdma.omg) shares its eight register banks and takes priority on a shared channel.
- **Video** starts at [PPU ports](video/video.omg) for register changes and [the scanline renderer](video/raster/README.md) for output.
- **Audio** starts at [the sound CPU](audio/smp/README.md). Its memory bus advances [the DSP](audio/dsp/README.md).

Check [core tests](tests/tests.omg), [console tests](../tests/tests.omg) and [tape replay](../lab/tests.omg). The [SNES guide](../../../docs/snes/README.md) covers players and hardware.

## W65C816 storage accesses

Start at the CPU port in [console.omg](console.omg). Only ordinary cartridges in a quiet interval can sample storage without splitting a read around its data latch. [Memory](bus/memory.omg) shares the WRAM offset with DMA and [Tier 1](bus/tier1.omg). A wide lifted access that crosses from a mirror into I/O must return to the interpreter before either byte commits.

Once ROM is selected, [cartridge mapping](cartridge/cartridge.omg) uses the [slot address lines](../hardware/slot.omg) directly. Possible SRAM overlays still go through chip selection. Writes update the data latch even when ROM ignores them. Reference execution keeps the full decoder.

## DMA during a field

Start at `console.field_step` for both the interpreter and lifted runners. A held CPU repeats its PC. Once polling history has settled, [DMA](bus/dma/driver.omg) can consume several steps of the field watchdog at once. It uses the CPU's [storage address check](bus/memory.omg) and the same exclusive [quiet limit](clock/timing.omg) as the lifter. Every destination write still runs through the ordinary memory map at its own eight-clock boundary.

The device stops at a channel end or before a non-storage read. Startup, reverse transfers, enhancement cartridges and bytes that reach an event use the ordinary step. [Tests](bus/dma/tests.omg) cover refresh, HDMA ownership, bank wrap, APU port timestamps and register progress.

This follows the event budget used by the [NES field runner](../../nes/core/tiers.omg). [Snes9x DMA](https://github.com/snes9xgit/snes9x/blob/master/dma.cpp) also keeps byte timing and checks for HDMA conflicts.
