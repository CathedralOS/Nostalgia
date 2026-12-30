# SPC7110

| Module | Role |
| --- | --- |
| [driver.omg](driver.omg) | Select the board, map CPU windows and route register and DMA accesses |
| [state.omg](state.omg) | Group cartridge state for checkpointing |
| [rom.omg](rom.omg) | Separate the data ROM address lines from the program ROM |
| [port.omg](port.omg) | Prefetch bytes and advance the pointer or adjustment with signed or unsigned strides |
| [alu.omg](alu.omg) | Commit a product, quotient or remainder after the modeled processing delay |
| [rtc.omg](rtc.omg) | Advance the Epson calendar and exchange register nibbles over the host interface |
| [stream.omg](stream.omg) | Read a directory entry, seek in rows and present tiles in console byte order |
| [decoder.omg](decoder.omg) | Decode binary symbols and reconstruct pixels from recent colors |
| [tests.omg](tests.omg) | Check plane order, seek, repeated rows, count wrap, DMA, addressing, arithmetic and calendar carry |
| [Comparison tool](../../../../../tests/snes/spc7110/main.omg) | Check published probability measurements and emit three decompressed streams |

The chip can return a byte stream or two-plane and four-plane graphics. In byte mode the prediction includes the output bit two bytes earlier. For graphics, the decoder predicts a color's rank using nearby pixels. Only the first neighbor changes the persistent color order. The final stage spreads each packed rank's decoded color into separate planes, most significant bit first. Four-plane tiles put the second plane pair sixteen bytes after the first.

The bank $50 alias feeds the same stream as $4800. Each read decrements the byte count, including wrap through zero. The table pointer is little-endian but each four-byte directory entry starts with a mode and a big-endian data address. The CPU can read the data ROM independently through three bank windows or the $4810 prefetch latch. Register $4830 bit 7 gates both reads and writes of 8 KiB battery RAM.

The clock starts at midnight on 1 January 2000 and advances with the NTSC console clock. Serial accesses use an 82-master-clock wait. Saving preserves the sixteen register nibbles. Time spent outside the emulator does not advance the calendar. Subsecond phase across cold starts, invalid BCD values, test mode, periodic clock interrupts and overlapping arithmetic operations need further work. The current transfer startup delay is fixed at 20 clocks, including when a seek is requested.

The algorithm, numerical tables and bus behavior follow [neviksti's experiments](https://forums.nesdev.org/viewtopic.php?start=210&t=4106), the [ares SPC7110 implementation](https://github.com/ares-emulator/ares/tree/620acad1fa87ad7e04abc1994621e21932693064/ares/sfc/coprocessor/spc7110) and its [Epson RTC model](https://github.com/ares-emulator/ares/tree/620acad1fa87ad7e04abc1994621e21932693064/ares/sfc/coprocessor/epsonrtc) by Near, neviksti, talarubi and the ares team. See [license](LICENSE) and [reproduction instructions](../../../../../docs/snes/VERIFICATION.md#spc7110).
