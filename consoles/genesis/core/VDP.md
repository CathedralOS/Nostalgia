# Genesis VDP ports

The MC68000 can transfer aligned words to the data port at `$C00000` or
`$C00002` and the control port at `$C00004` or `$C00006`. A long transfer
performs two word accesses in CPU bus order. The first word of a command
changes the low address and code bits immediately. A status read cancels
the pending second word and keeps those changes. The high address latch
survives a data transfer even when the 16-bit address wraps.

The [bus](memory.omg) performs one port transfer per byte access. Reads
select the high byte at even addresses and the low byte at odd addresses.
For instance, `BTST #3,$C00005` samples the blanking flag and cancels a
partial command. Both lanes of a byte write carry the same byte. VRAM
auto-increment applies once per transfer. The six undriven high bits of
the status word still read as zero. See the Genesis Plus GX references
for [byte reads](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L1339-L1367)
and [byte writes](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L1434-L1447).

Mode 5 uses 64 KiB of VRAM, 64 color words and 40 vertical scroll words per
console. Register 15 sets the byte increment for each accepted data word.
Odd VRAM writes swap bytes. VRAM reads align down. CRAM and VSRAM retain
only their color and scroll bits. The next slot in a four-word history of
raw data writes supplies the remaining readback bits. Copying a console
includes that history, the pending word, the registers and the beam phase.

## Timing and limits

Power starts with zeroed memory and registers, an empty FIFO and display
disabled. At the end of CPU reset, 112 master clocks have elapsed. The first
status read at that point yields `$0208` on NTSC or `$0209` on PAL. Display
disable forces bit 3 high. With display enabled, vertical blank begins at
line 224 (240 in PAL 30-row mode) and ends at the start of the final line.
Each line lasts 3420 master clocks. Bit 2 is high during clocks 280–859
in H32 or 228–871 in H40. Frame lengths are 262 and 313 lines respectively
for NTSC and PAL.

The board samples the beam at instruction start and advances once per
instruction. CPU reset preserves VDP state and advances the beam by the new
reset cycles. Transfers commit immediately, so FIFO empty stays set. This
model omits bus stalls, sprite flags, rendering and open
bus on the upper status bits. Register writes latch settings for later use.

Unsupported accesses surface as bus faults for the caller to diagnose.
Examples include instruction fetches, HV counters, Mode 4
data, register numbers above 10 before Mode 5, register numbers above 23,
128 KiB mode, interlace, memory DMA, VRAM copy, unimplemented transfer codes,
direction mismatches and VSRAM slots above 39. These stops mark emulator
limits. They do not assert that physical hardware raises an exception.

## Interrupts

The [line counter](interrupts.omg) starts at 255. At each line start
through the first blank line it decrements or, if already zero, requests
level 4 and reloads from register 10. Later blank lines reload it.
Level 6 arrives 770 master clocks into the first blank line in H32,
788 in H40. Status bit 7 tracks the pending vertical request across reads
and frame boundaries. Both requests latch even with their enables off.
Register 0 bit 4 gates level 4 and register 1 bit 5 gates level 6.

The board selects the highest enabled request at the next instruction
boundary. It clears only that request on successful autovector entry.
Acknowledgment is modeled at the start of entry. Exact bus phase, changes
of mode during a scanline and Z80 interrupts remain unverified.
[Tests](../tests/interrupts.omg) check the edges, priority, masking,
handler execution, stack faults and checkpoint replay.

Timing and latch behavior use Genesis Plus GX as an implementation
reference for [vertical timing](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L54-L62),
[blanking](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/system.c#L465-L505),
[line counting](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/system.c#L573-L652)
and [acknowledgment](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L1483-L1522).

## VRAM fill

Enable DMA and Mode 5 in register 1 and set register 23 bits 7–6 to 10.
A VRAM write command with CD5 set arms a [fill](vram_fill.omg). The
next data write stores a normal word and increments the address. The high
byte then repeats at each subsequent address with bit 0 inverted. Register
15 supplies the stride, including zero. The 16-bit length in registers
19–20 counts these extra byte writes. Zero selects 65,536. Each byte
decrements the length and advances the low source word in registers 21–22.

Status bit 1 remains high from the command until completion. Status reads
can observe progress. Other control accesses and competing data transfers
stop explicitly. A checkpoint preserves the armed state, fill byte, count
and partial byte time. Power clears those fields. CPU-only reset advances
them with the same beam clock as normal execution.

The [Genesis Software Manual](https://nemesis.hacking-cult.org/MegaDrive/Documentation/GenesisSoftwareManual.pdf#page=41)
gives 15/166 bytes per H32 line and 17/204 per H40 line during active
display and blanking respectively. Display off uses blanking rates. This
model distributes transfers evenly across a scanline. Actual slot timing,
FIFO latency and the phase of the initiating CPU bus write remain open.
The byte lane and source increment follow the [ares DMA implementation](https://github.com/ares-emulator/ares/blob/master/ares/md/vdp/dma.cpp#L44-L59).
The [ares control port](https://github.com/ares-emulator/ares/blob/master/ares/md/vdp/io.cpp#L147-L180)
also supplies the pending status model. These details have no independent
hardware measurement here.

## Verification and references

Run `omega build --offline --compare-tests consoles/genesis/build.omg`.
The synthetic guest in `tests/vdp.omg` issues a status read through A4 and
split long writes through both port aliases. Direct tests cover canceled
commands, copied state, odd addresses, wraparound, narrow RAM readback,
unsupported requests and beam boundaries. No commercial ROM is required.

- [Sega Genesis Software Manual, VDP interface](https://nemesis.hacking-cult.org/MegaDrive/Documentation/GenesisSoftwareManual.pdf#page=17)
  gives the bus mapping and status bits.
- Plutiedev documents [command encoding](https://plutiedev.com/vdp-commands)
  and [register fields](https://plutiedev.com/vdp-registers).
- Genesis Plus GX provides independent implementation references for
  [control latches](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L770-L818),
  [status reads](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L1240-L1285),
  [VRAM writes](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L2176-L2200)
  and [RAM readback](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L2486-L2550).
  The beam model uses its [horizontal intervals](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L58-L62),
  [line and frame lengths](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/system.c#L107-L124)
  and [vertical blank boundaries](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/system.c#L438-L577).
