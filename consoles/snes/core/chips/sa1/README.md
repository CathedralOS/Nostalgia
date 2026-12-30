# SA-1

Start in [driver.omg](driver.omg). The cartridge CPU runs the same Silicon W65C816 implementation as the console, with a separate bus and clock. Header mode `23` and type `32`, `34` or `35` in hex enable it. The console enters through [host.omg](host.omg) on shared accesses and synchronizes again at each console step. [state.omg](state.omg) holds the mutable chip state. The board owns ROM and BW-RAM.

| Path | Responsibility |
| --- | --- |
| [map.omg](map.omg) | Super MMC, protected I-RAM, BW-RAM and packed pixel addressing |
| [registers.omg](registers.omg) | Access rights, reset vectors, messages and interrupt flags |
| [arbitration.omg](arbitration.omg) | Shared device selection, I-RAM waits, ROM word fetch and branch timing |
| [dma.omg](dma.omg) | Transfer triggers, byte progression, overlap and completion |
| [conversion.omg](conversion.omg) | Packed or register-fed pixels to planar tiles |
| [arithmetic.omg](arithmetic.omg), [stream.omg](stream.omg), [timer.omg](timer.omg) | Math result latency, variable-width ROM reads and beam comparisons |
| [tests.omg](tests.omg) | Small synthetic programs and register-level checks |

The console writes SWEN ($2226) and the cartridge CPU writes CWEN ($2227). Either enable permits writes from both processors to the protected BW-RAM range. With both clear, the low address range selected by BWPA ($2228) remains protected. I-RAM keeps separate page permissions. See [the two-CPU example](../../../../../docs/snes/VERIFICATION.md#sa-1-shared-ram) and [ares' BW-RAM observations](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/sa1/bwram.cpp). Hardware checks of mirror addresses and bitmap writes are still needed.

[Console timing](../../clock/timing.omg) records the end of the 40-clock refresh window in cartridge state. [I-RAM arbitration](arbitration.omg) samples the line on the cartridge clock, including when the cartridge CPU catches up after the console has finished refresh. The five pulses each use five clocks high and three low per the [logic analyzer notes in ares](https://github.com/ares-emulator/ares/blob/master/ares/sfc/cpu/timing.cpp). Releasing I-RAM on high and sampling again after a wait are based on the [conflict check](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/sa1/iram.cpp) and [memory accesses](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/sa1/memory.cpp) there. The exact phase relative to console accesses still needs a board trace.

When the console CPU changes devices, [host.omg](host.omg) advances the cartridge CPU to the boundary with the old selection still active. Otherwise a single I-RAM read could charge contention for the preceding opcode and operands in console WRAM.

For shared ROM, the model grants one aligned word per eight master clocks. The high byte remains available while the cartridge CPU uses the stack. The next sequential word can use a grant that has already started. Redirecting the fetch discards that opportunity. This is an inference from the [speed test's bus model](https://github.com/VitorVilela7/SnesSpeedTest/tree/747003bbdc24b2bb90b02d983825db0706b096de#sa-1-speed-test) and return loops. The phase relative to power-on, mixed accesses and DMA transitions still needs independent measurement.

See the [Nintendo development manual, Book II](https://www.backoldgaming.com/data/medias/files/documents/book2.pdf) and [hardware observations](https://sneslab.net/wiki/SA-1_Hardware_Behavior). The [timing comparison](../../../../../docs/snes/VERIFICATION.md#sa-1-hardware-comparison) exercises real code on both buses. Shared access timing remains approximate. The cartridge CPU can finish an instruction past a host event. The scheduler carries that overshoot into the next event. It cannot roll back a bus side effect within the instruction.
