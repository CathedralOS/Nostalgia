# Disconnected serial ports

Each connector has separate transmit, receive and control registers in [ports.omg](ports.omg). [Sega’s Technical Overview, pages 72–75](https://www.backoldgaming.com/data/medias/files/documents/Genesis_Technical_Overview.pdf#page=72) defines the register locations, access modes, direction overrides and status bits.

| Connector | TxDATA | RxDATA | S-CTRL | TxDATA at power |
| --- | --- | --- | --- | --- |
| Player 1 | `$A1000F` | `$A10011` | `$A10013` | `$FF` |
| Player 2 | `$A10015` | `$A10017` | `$A10019` | `$FF` |
| Expansion | `$A1001B` | `$A1001D` | `$A1001F` | `$FB` |

The [MC68000 mapping](memory.omg) accepts odd byte writes and aligned word writes using the low byte. Either byte lane reads the register. Word reads duplicate that byte, though only the low byte is specified by Sega. The duplicate lane and the initial register values follow [Genesis Plus GX bus reads](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L487-L494) and [I/O initialization](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/io_ctrl.c#L294-L309). These are emulator assumptions without hardware captures. RxDATA and S-CTRL start at zero. A CPU-only reset preserves the registers. Power restores their defaults.

Only the first 32 bytes of the I/O page select registers. For data reads
from `$A10020–$A100FF`, the board approximates floating pins with the
next instruction word. Writes there and even-byte writes throughout the
page have no effect. Fetches remain invalid. See the Genesis Plus GX
[byte read](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L321-L332),
[word read](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L488-L496)
and [write decoder](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L624-L658).

## Serial timing

S-CTRL bits 7–6 select nominal rates of 4800, 2400, 1200 or 300 bps.
Each port taps a shared free-running divider. The shortest bit spans
11,200 master ticks on NTSC or 11,088 on PAL. The other selections
multiply it by 2, 4 or 16. These periods follow the [FC1004 divider
model](https://github.com/nukeykt/Nuked-MD/blob/master/iochip.c#L187-L203)
and [rate selection](https://github.com/nukeykt/Nuked-MD/blob/master/iochip.c#L53-L71).
Phase starts at zero on power. Board time advances it during instruction
execution, interrupts, CPU reset, STOP waits and DMA stalls.

* Bit 4 selects TL for [serial output](https://github.com/nukeykt/Nuked-MD/blob/master/iochip.c#L34-L105).
  While selected, a TxDATA write fills the holding register and sets
  read-only TFUL (bit 0). At the next available bit edge the shifter
  takes that byte and clears TFUL. TL sends a low start bit, eight data
  bits least significant first and a high stop bit. It idles high.
* Bit 5 selects TR for serial input. With no peer, the line stays high,
  RxDATA remains empty, receive error and ready (bits 2 and 1) remain
  clear and bit 3 cannot trigger a receive interrupt. RxDATA and the
  version register ignore writes.
* Clearing either select restores the saved parallel direction and latch.
  The model cancels pending and active output on deselection. Writes
  while disabled only update TxDATA. A write while full replaces the
  waiting byte and leaves the active frame alone. These edge cases,
  exact TFUL transitions and initial phase need hardware measurements.
  There is no loopback, link cable or attached serial device.

[Serial tests](../tests/serial.omg) cover the page boundaries, byte lanes,
all four rates, pin overrides, queued output, CPU reset, power and
checkpoint replay.
