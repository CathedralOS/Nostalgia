# SNES core

The [SNES facade](../console.omg) calls [console.omg](console.omg) to run the W65C816 against [board state](board.omg). Choose a path by the hardware event.

- **CPU access** starts at [the memory map](bus/memory.omg). Follow [I/O](bus/io.omg) for registers or [the cartridge](cartridge/cartridge.omg) for the loaded medium and its [enhancement chips](chips/).
- **Time and transfers** start at [timing](clock/timing.omg). [General DMA](bus/dma/driver.omg) yields between bytes. [HDMA](bus/dma/hdma.omg) shares its eight register banks and takes priority on a shared channel.
- **Video** starts at [PPU ports](video/video.omg) for register changes and [the scanline renderer](video/raster/README.md) for output.
- **Audio** starts at [the sound CPU](audio/smp/README.md). Its memory bus advances [the DSP](audio/dsp/README.md).

Check [core tests](tests/tests.omg), [console tests](../tests/tests.omg) and [tape replay](../lab/tests.omg). The [SNES guide](../../../docs/snes/README.md) covers players and hardware.
