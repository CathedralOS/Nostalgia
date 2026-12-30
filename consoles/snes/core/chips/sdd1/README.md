# S-DD1 cartridge

Start in [driver.omg](driver.omg). Mode $32 with type $43 or $45 selects this board. The [console](../../console.omg) powers it before the reset vector fetch. No ROM patches, decoded graphics packs or filename checks are involved.

## CPU and cartridge

[map.omg](map.omg) decodes four 1 MiB windows at $C0–FF. Registers $4804–07 select pages 0, 1, 2 and 3 at reset. Their low nibbles select ROM address lines A20–23. In the upper halves of banks $00–3F and $80–BF the CPU sees 32 KiB banks. Bit 7 of $4805 and $4807 independently folds the second MiB over the first in these two regions. The 8 KiB save memory, when populated, appears at $6000–7FFF in the low banks and throughout banks $70–73. Console WRAM takes precedence.

The [ROM reader](../../cartridge/cartridge.omg) applies physical chip mirroring and skips the optional copier prefix after the translation. Its fold starts at A23 because the page register can produce addresses up to $FFFFFF, even on a 6 MiB board.

## One DMA byte

1. [General DMA](../../bus/dma/driver.omg) chooses a channel and performs the bus timing. For a fixed A-to-B transfer from $C0–FF, the driver supplies bytes when that channel is set in both $4800 and $4801.
2. [stream.omg](stream.omg) starts a new stream from the current ROM map on the first byte. The top four header bits select the plane order and context model. The remaining nibble already contains compressed input.
3. [codes.omg](codes.omg) selects a context from plane parity and previous bits. The 32 contexts have individual probability states and predictions. Contexts of the same Golomb order share one of eight run counters. Only the last symbol of a run updates the context.
4. Packed output consumes one bit on each of eight planes. Planar output decodes two bytes together. The next read takes the second byte from history without fetching more input. On the last output byte the driver clears just this channel in $4801.

[Board state](state.omg) includes the bit reservoir, internal address, run counters, predictions, histories and output position. [Checkpoint tests](../../../lab/tests.omg) resume a transfer between the two bytes. [Board tests](tests.omg) cover page switching, SRAM, simultaneous requests, fixed versus incrementing sources and the zero-count wrap.

## Evidence and open questions

The stream follows [Andreas Naive's description](https://wiki.superfamicom.org/s-dd1). The register and memory maps draw on [Fullsnes](https://patrickjohnston.org/ASM/ROM%20data/snestek.htm), [ares](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/sdd1/sdd1.cpp) and [Mesen](https://github.com/SourMesen/Mesen2/blob/master/Core/SNES/Coprocessors/SDD1/Sdd1.cpp). See the [stream comparison and input tapes](../../../../../docs/snes/VERIFICATION.md#s-dd1).

The chip gets the active channel and count from the console DMA engine. A physical cartridge observes bus signals. A CPU read at an armed source, a transfer interrupted by HDMA on the same channel, reads of unused registers and compressed input crossing a page boundary need cartridge measurements. The current model charges the regular DMA clocks and has no independent internal pipeline timing. The byte comparison does not exercise any of these bus assumptions.
