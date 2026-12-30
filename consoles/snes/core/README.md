# SNES core

[The console driver](console.omg) joins the W65C816 bus to [board state](board.omg). For a guest operation, choose the first matching path.

- **Memory access** starts in [memory.omg](memory.omg) and [cartridge.omg](cartridge.omg). Each [enhancement chip](chips/) has a driver for its own register and transfer rules. Special media such as [BS-X](bsx/driver.omg) and [Sufami](sufami/) stay separate.
- **Timing and transfers** start at [timing.omg](timing.omg) and [DMA](dma/). Check [crystal timing](crystal.omg) for regional clock differences.
- **Input and output** start at [I/O](io.omg), [controllers](controllers/) and [video](video.omg). Sound starts at [the SMP driver](smp/driver.omg) and feeds [the DSP](dsp/).

Return to the [SNES guide](../../../docs/snes/README.md) for players, replay and hardware tests.
