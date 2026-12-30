# DSP-2

Start with [driver.omg](driver.omg). The [console](../../console.omg) powers the chip for LoROM mode $20, type $05. [Memory](../../bus/memory.omg) routes byte transactions to the chip ahead of ROM. On SHVC-1B5B, banks $20–3F and $A0–BF select data at $8000–BFFF and status at $C000–FFFF. The 32 KiB save chip repeats in both halves of $70–7D and $F0–FF. See the [board scans](https://snescentral.com/article.php?id=0322) and [ares board database](https://github.com/ares-emulator/ares/blob/master/mia/Database/Super%20Famicom%20Boards.bml#L157-L167).

The host sends a command followed by its operands. For variable lengths the driver extends the input count as the header arrives. Once input is complete, reads generate each result from the same buffer. A checkpoint includes the buffer, color key, latch, counters and current byte position.

| Command | Operation |
| --- | --- |
| $01 | Convert 32 packed bytes to one four-plane tile. [Bitmap](bitmap.omg) emits planes 0 and 1 for all rows, followed by 2 and 3. |
| $03, $05 | Set the four-bit transparent color, then merge two equal byte strings a pixel at a time. |
| $06 | Reverse pixel order, including the two pixels inside each byte. |
| $07, $08 | Add or subtract two little-endian 32-bit values. |
| $09 | Multiply two signed 16-bit values with the separate high and low shifts described by Overload. |
| $0D | Resample packed pixels using a 16.16 source position. Lengths are in pixels. |
| $0F | Accept the command processor start byte. |

The command formats and arithmetic follow [Overload and the Snes9x DSP team](https://www.crazysmart.net.au/dsp/dsp2.html). The reduction step follows the [Snes9x fixed-point measurements](https://github.com/snes9xgit/snes9x/blob/master/dsp2.cpp#L140-L180). The [port tests](tests.omg) include an odd-width row and overflow cases. The [pixel checker](../../../../../tests/snes/dsp2/main.omg) exercises all single-bit tile inputs and all two-pixel overlays through the data port.

The model is synchronous. It reports ready in byte mode and accepts commands without a startup delay. A status read leaves the data cursor alone. An empty data read returns the latch. The headless diagnostic counts empty reads, interrupted replies and unknown opcodes in `dsp2_unexpected`. The mask `dsp2_seen` records the low six command bits. This is a check on the transfer sequence. It cannot detect a wrong pixel or a missing busy interval. Timing, startup, odd counts, unused commands and differences between chip revisions still need hardware measurements. See [Dungeon Master verification](../../../../../docs/snes/VERIFICATION.md#dungeon-master).
