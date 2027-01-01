# Sega Virtua Processor

[Cartridge selection](../linear.omg) recognizes a 2 MiB image with the
eight-byte `53 56 00 00 20 00 04 00` descriptor at byte `$1C8`. The
[board](https://github.com/CathedralOS/Silicon/blob/main/cartridge/svp/svp.omg) drives a [Silicon SSP1601](https://github.com/CathedralOS/Silicon/pull/167)
with a word-addressed program bus. Words below `$400` come from 2 KiB
of instruction RAM. Execution starts at word `$400` in cartridge ROM.
Power clears RAM. Reset restarts the DSP and clears the command
handshake while retaining both RAMs. Reset behavior needs board traces.

## Timing

[Bus advancement](../memory.omg) clocks the DSP three times per 68000
clock, accumulating the remainder relative to the master clock. This is
an estimate based on [SVP timing measurements](https://github.com/jdesiloniz/svpdev/wiki/Timings).
An instruction takes effect when issued. Its remaining clocks carry
across bus, DMA and field boundaries. Synchronize pending CPU time
before accesses to the shared windows. Halting suspends advancement.
An unimplemented instruction stops the DSP at its opcode and sets
`invalid`. The 68000 can continue. Check the [probe](../../../../apps/genesis_probe/README.md)
SVP line in addition to the 68000 result.

## Host bus

| Byte address | Operation |
| --- | --- |
| `$000000–$1FFFFF` | Read cartridge ROM. |
| `$300000–$37FFFF` | Share 128 KiB of DRAM across four mirrors. |
| `$390000–$3AFFFF` | Read two cell arrangements of the low 64 KiB of DRAM. |
| `$A15000, $A15002` | Exchange commands through XST. A host write sets flag 1. A DSP write sets flag 0. |
| `$A15004` | Read flags and acknowledge bit 0. The DSP acknowledges bit 1 through EXT0. |
| `$A15006` | Model a write of ten as halt and zero as resume. |

VDP memory DMA reads the preceding cartridge word through a one-word
latch. Normal CPU reads have no delay. The cell permutations and DMA
delay follow the [ares cartridge model](https://github.com/ares-emulator/ares/blob/master/ares/md/cartridge/board/svp.cpp).
Unselected areas in the third and fourth MiB approximate undriven
values with the prior external word or all ones. Contention, byte
strobes on the control port, unused ports and interrupt lines remain
unverified.

## DSP ports

The [controller](https://github.com/CathedralOS/Silicon/blob/main/cartridge/svp/controller.omg) latches a word address followed by
a mode. A blind transfer to a programmable port installs that pair
for either reads or writes. A normal access uses the corresponding
stream and updates the latch. ROM occupies words `$000000–$0FFFFF`,
DRAM `$180000–$18FFFF` and instruction RAM `$1C8000–$1C83FF`.
Overwrite mode preserves the old pixel for each zero nibble. The
special stride alternates one and 31 words for adjacent pixel pairs.

Credit to Grazvydas Ignotas (notaz) for the
[SVP documentation](https://notaz.gp2x.de/docs/svpdoc.txt) and to Tasco
Deluxe for the original research. Port enables and backward steps
also draw on [external register tests](https://github.com/jdesiloniz/svpdev/wiki/External-registers-behaviour).
See the [board checks](../../tests/svp.omg), [device tests](https://github.com/CathedralOS/Silicon/blob/main/cartridge/tests.omg) and
[local race results](../../../../apps/genesis_probe/compatibility.md#virtua-racing).
