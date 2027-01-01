# Genesis VDP ports

The [Silicon VDP](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/README.md) owns the port protocol, timing,
interrupt pins and internal DMA. The board maps the ports, samples the
interrupts and supplies external DMA words.

The MC68000 can transfer aligned words to the data port at `$C00000` or
`$C00002` and the control port at `$C00004` or `$C00006`. A long transfer
performs two word accesses in CPU bus order. The first word of a command
changes the low address and code bits immediately. A status read cancels
the pending second word and keeps those changes. The high address latch
survives a data transfer even when the low 16 bits wrap.

The [decoder](ports.omg) ignores A8–A15 and A19–A20. Port offsets repeat
every 256 bytes within the `$C0`, `$C8`, `$D0` and `$D8` 64 KiB banks.
The low byte still selects the port and lane. Data, control, counters
and PSG writes share this mapping. See the [Genesis Plus GX bank map](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/genesis.c#L88-L96)
and [port offsets](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L1434-L1470).

The [bus](../memory.omg) performs one port transfer per byte access. Reads
select the high byte at even addresses and the low byte at odd addresses.
For instance, `BTST #3,$C00005` samples the blanking flag and cancels a
partial command. Both lanes of a byte write carry the same byte. VRAM
auto-increment applies once per transfer. The six undriven high bits of
the status word still read as zero. See the Genesis Plus GX references
for [byte reads](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L1339-L1367)
and [byte writes](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L1434-L1447).

Mode 5 uses 64 KiB of VRAM, 64 color words and 40 vertical scroll words per
console. Register 15 sets the byte increment for each accepted data word.
In normal addressing odd VRAM writes swap bytes. VRAM reads align down. CRAM and VSRAM retain
only their color and scroll bits. The next slot in a four-word history of
raw data writes supplies the remaining readback bits. Copying a console
includes that history, the pending word, the registers, the beam phase
and the remaining time for each of the four CPU writes.

## CPU write queue

The [FIFO](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/fifo.omg) holds four words. An accepted MC68000 data write
reserves its slots after the preceding word. The fifth write waits until
the oldest word finishes. Round that wait up to CPU clocks and include it
in later operands of the same instruction. Both execution paths in
[console.omg](../../console.omg) charge the wait once, advancing sound,
the beam and interrupt latches with the retired instruction.

During active display the H32 and H40 schedules offer 16 and 18 slots
per line. Ordinary Mode 5 VRAM takes two byte slots per word. Extended
VRAM, CRAM and VSRAM take one. During blanking use 167 or 205 slots
per line, evenly spaced. See the
[Sega software manual](https://nemesis.hacking-cult.org/MegaDrive/Documentation/GenesisSoftwareManual.pdf#page=31),
[active slot times](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L167-L182)
and [VRAM byte writes](https://github.com/ares-emulator/ares/blob/master/ares/md/vdp/fifo.cpp#L20-L38).

Status bit 8 means full and bit 9 means empty. The read samples the
deadlines at the operand offset without consuming a slot. Control
writes, rejected transfers and direct device setup bypass this queue.
External DMA already has a [bus schedule](#memory-dma). Raw data history
and memory contents still update at acceptance. The [whole-plane scroll
fetch](PLANES.md#vertical-scroll-during-raster-execution) sees the pair
from before the first change due after that fetch. Individual byte visibility,
precise blanking slots, read contention and rescheduling outstanding
slots after a display mode change remain approximate or unmodeled.
The [chip tests](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/tests/fifo.omg) and [board tests](../../tests/fifo.omg) cover status, mixed targets, blanking,
two waits in a long write, a scroll write split by the fetch and copying
a full queue.

## Extended VRAM addressing

Register 1 bit 7 selects the 128 KiB address layout. The console still
has one 64 KiB chip. The [VRAM interface](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/vram.omg) maps each logical
word to one byte on that chip. Writes keep the low byte and reads repeat
it in both lanes. Address bit 0 is ignored for word transfers, bit 1
selects the physical byte and bit 10 selects the low physical word bit.
The second control word supplies A16 in bit 2. Auto-increment carries
through A16 without changing the latched command address.

Display fetches use the same wiring for names, patterns, sprite entries
and scroll data. Register 6 bit 5 selects the sprite pattern bank.
Register 14 bit 0 selects the A and window bank. B uses the upper bank
only when bits 0 and 4 are both set. External DMA to extended VRAM uses
the one-access-per-word rate of CRAM. Sprite cache differences and mode
changes with outstanding FIFO writes are outside the model.

See [Kabuto's hardware measurements](https://plutiedev.com/mirror/kabuto-hardware-notes)
and the ares [VRAM layout](https://github.com/ares-emulator/ares/blob/master/ares/md/vdp/memory.cpp#L1-L26)
and [pattern bank registers](https://github.com/ares-emulator/ares/blob/master/ares/md/vdp/io.cpp#L230-L302).

## Initialization before Mode 5

Before register 1 bit 2 selects Mode 5, each control word stands alone.
Register writes above 10 leave register storage unchanged. In Mode 5 this
also applies to unimplemented register numbers 24–31. Both paths still
latch the address and low command bits. See the [control port](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L789-L803)
and [register decode](https://github.com/ares-emulator/ares/blob/master/ares/md/vdp/io.cpp#L185-L200).

The [Mode 4 data path](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L2358-L2413)
uses the bottom 16 KiB of VRAM or 32 palette cells selected by CD1.
Reads return aligned VRAM words. Each access advances by register 15
plus one, a modeling assumption. Mode 4 rendering remains unsupported.

## Mode 5 command completion and discarded writes

When register 1 bit 4 disables DMA, the second word still completes the
command. The VDP updates address bits 15–14, keeps CD0–4 and clears the
pending latch. CD5 cannot arm a fill or start a transfer. For example,
`$0000,$00FF` selects address `$C000` and leaves code `$1C`. A subsequent
command can replace it. Reads with that code still stop. With DMA
enabled, unsupported transfer commands continue to stop at the second word.
This separation of command latching and DMA initiation follows
[Genesis Plus GX](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L805-L822)
and [ares](https://github.com/ares-emulator/ares/blob/master/ares/md/vdp/io.cpp#L162-L182).

The low four command bits select VRAM (1), CRAM (3) or VSRAM (5) on
CPU writes. All other values consume a FIFO slot without changing video
memory. This includes code 2 after a register write. Each word enters
the raw write history, cancels a pending command and advances the address.
The model follows the [ares FIFO](https://github.com/ares-emulator/ares/blob/master/ares/md/vdp/fifo.cpp#L36-L62)
and [Genesis Plus GX data port](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L2176-L2317).
Reads from write targets still stop.

## Vertical scroll RAM

VSRAM decodes address bits 6–1. As described in section 10 of
[Charles MacDonald’s VDP notes](https://www.neperos.com/article/picoxo1fc33c8979),
only slots 0–39 have storage. Writes to byte offsets `$50–$7F` within
each 128-byte window leave VSRAM unchanged. At `$80` the selected slot
returns to zero. The full 16-bit port address keeps advancing.

The model treats a discarded word as an ordinary data transfer for
command cancellation, raw write history and auto-increment. External DMA
also consumes its source word, length and transfer time. These effects
follow the shared data path and have no independent hardware capture here.
Tests cover [CPU writes](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/tests/vdp.omg) at both boundaries and
[external DMA](../../tests/transfer.omg) crossing into the next window.

## Timing and limits

Power starts with zeroed memory and registers, an empty FIFO and display
disabled. At the end of CPU reset, 112 master clocks have elapsed. The first
status read at that point yields `$0208` on NTSC or `$0209` on PAL. Display
disable forces bit 3 high. With display enabled, vertical blank begins at
line 224 (240 in 30-row mode) and ends at the start of the final line.
PAL fields have 313 lines. NTSC fields normally have 262 lines.
Register 12 selects the column count and dot clock separately.
[Hardware tests](https://gendev.spritesmind.net/forum/viewtopic.php?start=75&t=1357)
and [Kabuto's timing notes](https://www.plutiedev.com/mirror/kabuto-hardware-notes)
describe the internal H40 clock. The 420 dots each take eight master
ticks. The table gives master ticks from the start of each line.

| Register 12 masked by `$81` | Mode | Line length | Bit 2 high | H wraps |
| --- | --- | ---: | --- | ---: |
| `$00` | H32 | 3420 | 280–859 | 760 |
| `$81` | External H40 | 3420 | 228–871 | 780 |
| `$01` | Internal H40 | 3360 | 228–811 | 720 |

The [timing model](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/timing.omg) expresses phase in ticks using the
current line length. A clock switch preserves the row and adjusts the
position after sync by 60 ticks. Inside sync it approximates the
fraction of the pulse elapsed. The internal H40 slot during sync is
estimated at tick 344. Exact mid-line changes and external H32 timing
remain open.

In NTSC Mode 5, selecting 30 rows disables the V counter jump after
line 234. The counter then runs through all 512 lines as described in
[Kabuto's hardware notes](https://www.plutiedev.com/mirror/kabuto-hardware-notes).
[Field timing](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/timing.omg) keeps the chosen sequence through wrap if
the mode changes after that decision. The active height still follows
register 1. The raster presents the visible rows without simulating
analog display roll or mid-line border tricks.

The board samples the beam at instruction boundaries. Interrupt entry and
external DMA advance the beam and PSG during CPU waits. CPU reset preserves
VDP state and advances the beam by the reset cycles. See the
[CPU write queue](#cpu-write-queue) for data port waits. Live sprite
flags and open bus on the upper status bits remain unmodeled.

Unsupported accesses surface as bus faults for the caller to diagnose.
Examples include instruction fetches, double-density interlace,
nonzero test register writes, unimplemented transfer codes,
reads from write targets and reads
from VSRAM slots above 39. These stops mark emulator limits. They do
not assert that physical hardware raises an exception.

Reads of `$C00018–$C0001F` use the next instruction word as an
[open bus approximation](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L1419-L1425).
Writes to the unused port have no effect. Clearing the test register
at `$C0001C` leaves normal display operation selected.

## Single-density interlace

Register 12 bits 2–1 set to 01 reuse the same tile rows for both
fields. Each field produces one picture at the normal field height.
Status bit 4 alternates at field wrap and clears on mode changes.
The vertical counter replaces V0 with V8 after the regional counter
jump. A held sample retains its original mode. The board keeps the
existing whole-line field duration and omits half-line sync offsets.
See Genesis Plus GX for the [counter output](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L1436-L1459)
and [field flag](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/system.c#L447-L453).

## Free-running HV counter

The [counter port](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/counters.omg) is read-only at `$C00008` with word
mirrors at `$C0000A`, `$C0000C` and `$C0000E`. V is the upper byte
(even addresses) and H is the lower byte (odd addresses). Reading leaves
a pending command, the data address and the FIFO history untouched.
See [Sega Technical Overview, page 35](https://www.backoldgaming.com/data/medias/files/documents/Genesis_Technical_Overview.pdf#page=35)
and [Charles MacDonald’s VDP notes, port map and section 5](https://www.neperos.com/article/picoxo1fc33c8979).

The phase origin is the HINT edge where V increments. The H32 counter
starts at `$85` and advances every 20 master clocks. It jumps from
`$93` to `$E9` at tick 300 and wraps at 760. H40 starts at `$A5`,
jumps from `$B6` to `$E4` at 280 and wraps as shown above. Each side of that
jump lasts eight ticks. Other H40 counts normally last 16 ticks.
External clock stretching adds 60 ticks across `$E6–$F7`.
[Nemesis’s hardware measurements](https://gendev.spritesmind.net/forum/viewtopic.php?t=768)
give the sequences and half-count transitions. [Kabuto’s notes](https://www.plutiedev.com/mirror/kabuto-hardware-notes)
describe the H40 clock change. Exact edge placement follows the
[Genesis Plus GX timing tables](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/hvc.h#L139-L640).
The [tests](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/tests/vdp.omg) fold the 3,420 consecutive H bytes for each
width, starting at zero and multiplying by 257 before adding each byte
modulo 2^64. The expected folds were computed independently from those tables.

| Mode | V byte across a frame | First line after jump |
| --- | --- | ---: |
| NTSC Mode 4 | 00–DA, D5–FF | 219 |
| PAL Mode 4 | 00–F2, BA–FF | 243 |
| NTSC 224 | 00–EA, E5–FF | 235 |
| NTSC 240 | 00–FF twice | No jump |
| PAL 224 | 00–FF, 00–02, CA–FF | 259 |
| PAL 240 | 00–FF, 00–0A, D2–FF | 267 |

These [vertical sequences](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/hvc.h#L55-L123)
include blanking, where the byte alone cannot identify a unique line.
The model samples the current mode and phase at instruction boundaries.
It cannot reproduce changes within a bus transfer or the delay between
two halves of a long read. Double-density interlace, external H32
and H40 with register 12 bit 5 set remain unsupported for free-running
Mode 5 reads.

In Mode 4 the V byte runs while H holds its power-on value of zero
or the last sample taken on leaving Mode 5. In Mode 5 a rising M3 bit
in register 0 freezes both bytes until software clears it. Entering
Mode 5 with M3 already set also captures a sample. Rewriting a set bit
leaves the old sample intact. This follows the Genesis Plus GX
[initial latch](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L319-L325),
[counter reads](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L1407-L1446),
[register 0 handler](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L1598-L1619)
and [mode changes](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L1804-L1850).
An external HL edge can update the held Mode 5 sample while M3
stays set. Mode 4 rendering remains unimplemented.

### External input

The [Menacer or selected Justifier](../lightgun.omg) supplies a falling
TH edge at a caller-specified time. The [port](../ports.omg) drives
HL if control bit 7 is set and bit 6 selects input. The [bus](../memory.omg)
limits a batch of instructions or a STOP wait to this edge. The VDP
samples the beam at the requested tick even when the final instruction
retires later. Register 0 bit 1 controls counter capture independently
of the level 2 request. With M3 clear the handler reads the moving beam.

Register 11 bit 3 enables the external interrupt. A pulse with that
bit clear does not queue a request. An enabled request stays pending
until acknowledged and ranks below levels 4 and 6. The [interrupt
tests](../../tests/interrupts.omg) exercise priority, STOP, a field
wrap, counter capture and the port's output mask.

The [Justifier protocol](https://gendev.spritesmind.net/mirrors/eke/gen_lightgun.pdf#page=8)
uses TH as an output for identification. Driving it high then low gives
low nibbles 0 and 3 (device ID 1). With TH back on input, drive bit 4
low to acquire and use bit 5 to select blue (low) or pink (high).
Reading bits 0 and 1 gives the selected trigger and Start, active low.
An absent or disabled gun releases both buttons and supplies no edge.
Changing selection releases the previous pulse. It does not acknowledge
an interrupt already pending.

This follows the [port and counter observations in Sega Genesis
Lightguns](https://gendev.spritesmind.net/mirrors/eke/gen_lightgun.pdf#page=2).
These are software observations. Pulse duration is approximated as
16 master ticks. The caller supplies the time after receiver delay.
Brightness, pulse accumulation, IR reset timing and the optical path
are outside this model.

## Interrupts

The [line counter](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/interrupts.omg) starts at 255. At each line start
through the first blank line it decrements or, if already zero, requests
level 4 and reloads from register 10. Later blank lines reload it.
Level 6 arrives 770 master clocks into the first blank line in H32,
788 in external H40 and 728 in internal H40. The Z80 sees its pulse
from that point to the next line. Status bit 7 tracks the pending vertical request across reads
and frame boundaries. Both requests latch even with their enables off.
Register 0 bit 4 gates level 4 and register 1 bit 5 gates level 6.

For status bit 7, the [68000 bus](../memory.omg) samples through the
operand read. A flag raised during an instruction can be visible before
the CPU acknowledges the interrupt. Each preceding transfer accounts
for four CPU clocks, or 28 master clocks. For a
[MOVE.W into Dn](https://github.com/larsbrinkhoff/m68k-microcode/blob/master/doc/Yacht.txt#L375-L390),
the interpreter's opcode fetch takes the place of the final prefetch in
the count. The sample offset is 28 ticks for (An) and 84 ticks for
absolute long. This approximates the end of the read cycle. It omits
internal address calculation delays, bus waits and subcycle pin timing.

The offset starts at zero for each instruction in a raster slice.
Reading status still cancels a pending command. The preview leaves the
beam, request latch and device clocks alone until retirement. Other
status bits except the FIFO flags retain instruction-start timing. Direct device reads and
DMA use zero offset.

When a CPU control port write raises the interrupt level by enabling
an already pending request, keep the previous pin sample for the next
instruction boundary. Both words of a long write share the sample.
The board tests that level against the CPU mask, then consumes the
sample when the next instruction starts. A mask change alone introduces
no delay. See the [hardware timing tests](https://gendev.spritesmind.net/forum/viewtopic.php?f=2&p=27506&t=2202)
and the Genesis Plus GX implementation of [late enables](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L1545-L1566)
and [CPU latency](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/m68k/m68kcpu.c#L228-L251).

On successful autovector entry, the VDP clears the highest enabled
request at acknowledgment. For example, with both requests latched,
two successive instructions enabling HINT then VINT let the CPU take
level 4 while the VDP clears level 6. HINT remains pending. Both scalar
and raster execution stop batching across a saved sample. A board copy
retains it and a CPU reset discards it. Acknowledgment is modeled at
the start of entry. Exact bus phase, changes of mode during a scanline
and Z80 interrupts remain unverified.
[Tests](../../tests/interrupts.omg) check the edges, priority, masking,
handler execution, stack faults and checkpoint replay.

Timing and latch behavior use Genesis Plus GX as an implementation
reference for [vertical timing](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L54-L62),
[blanking](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/system.c#L465-L505),
[line counting](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/system.c#L573-L652)
and [acknowledgment](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L1483-L1522).

## Memory DMA

Enable Mode 5 and DMA in register 1. With register 23 bit 7 clear, CD5
requests the external bus. The [transfer](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/transfer.omg)
reads aligned words from the [DMA bus](../memory.omg). Registers 21–23
give the 23-bit word address. Incrementing only registers 21–22 wraps the
source within its 128 KiB bank. Length zero means 65,536 words. Each word
uses the ordinary data path, including lane swaps, palette masks and stride.
An unbacked source stops before committing the failing word.

When the low command nibble selects no writable RAM, the VDP still
reads the bus and advances the data history, address, source and length.
Only codes 1, 3 and 5 write VRAM, CRAM and VSRAM respectively. The timing
model uses the VRAM rate when CD1 and CD2 are both clear in 64 KiB mode
and the single-slot rate otherwise. See the
[VDP research notes](https://board.mddc.dev/threads/md-vdp-research-thread.76/),
the Genesis Plus GX [rate selection](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L853-L935)
and [bus write path](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L2236-L2373),
and the [transfer tests](../../tests/transfer.omg).

DMA uses the cartridge mapping below `$400000`. External addresses
from `$400000` to `$7FFFFF` still stop. From `$800000` up, the low
16 bits normally select work RAM, even where a CPU read would access
a VDP port. In `$A00000–$A0FFFF` a sound bus grant instead yields
`$FFFF`. At `$A10000–$A1001F` the model uses the I/O byte on both lanes
as a deterministic approximation of bus contention. See the
[Genesis Plus GX internal DMA handlers](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L3047-L3118).

A guest command arms the transfer. At the next nonempty instruction budget
the VDP owns the bus before the CPU samples interrupt levels. Each
[stall](../../console.omg) clocks the beam and PSG to a transfer or row boundary.
No instruction retires during this interval. [Frame stepping](../../raster.omg)
can return on a wrap with words outstanding. Fractional credit, source,
length and destination persist in the checkpoint.

If the first word of a long control write at `$C00004` launches memory
DMA, the second word waits in the checkpoint until the last DMA word
commits. This follows the [Genesis Plus GX control latch](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L775-L787).

| Destination | H32 active | H32 blank | H40 active | H40 blank |
| --- | ---: | ---: | ---: | ---: |
| VRAM words per line | 8 | 83 | 9 | 102 |
| CRAM or VSRAM words per line | 16 | 161 | 18 | 198 |

These rates follow [Genesis Plus GX](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L628-L664),
including its blanking refresh adjustment. See [Plutiedev](https://plutiedev.com/dma-transfer)
for bank wrapping. The model distributes work uniformly over each line
and rounds time up to a CPU clock, carrying unused credit. Exact slot
positions, mid-instruction bus handoff and cartridge wait states are open.
[Tests](../../tests/transfer.omg) cover command issue, checkpoints, bank wrap,
narrow memories, first faults and a change of rate at frame wrap.

## Internal DMA

With register 23 bits 7–6 both set, a DMA command with CD4 set starts a
[VRAM copy](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L3120-L3161).
The source is the 16-bit byte address in registers 21–22. Both source
and destination invert address bit zero. Bytes transfer in order, so
overlapping copies see earlier writes. Source advances by one, destination
by register 15. The [copy rates](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L632-L647)
are 8/83 bytes per active/blank line at H32 and 9/102 at H40.
Copy starts immediately and shares the fill engine's status and clocks.

Enable DMA and Mode 5 in register 1 and set register 23 bits 7–6 to 10.
A VRAM write command with CD5 set arms a [fill](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/vram_fill.omg). The
next data write stores a normal word and increments the address. The high
byte then repeats at each subsequent address with bit 0 inverted. Register
15 supplies the stride, including zero. The 16-bit length in registers
19–20 counts these extra byte writes. Zero selects 65,536. Each byte
decrements the length and advances the low source word in registers 21–22.

For [CRAM and VSRAM fills](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L3198-L3258)
the trigger word writes normally. The repeated word comes from the next
FIFO history slot after the trigger. Each step applies the destination
mask and stride. Unpopulated VSRAM slots still consume a step. The model
uses the VRAM fill rate for these words.

Status bit 1 remains high until completion or interruption. Status reads
can observe progress. A supported register write during an active fill
or copy [aborts the internal transfer](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L677-L678).
Completed writes and partially advanced length and source registers
survive. The model applies the same interruption rule to a fill waiting
for its trigger. The new register value takes effect without a FIFO
write or fill byte. An unsupported register write leaves the pending
fill intact. Other control commands while waiting for the trigger,
competing data transfers during a running fill and new commands during
the transfer still stop.

[Kabuto's hardware notes](https://www.plutiedev.com/mirror/kabuto-hardware-notes)
describe CPU access to the control port during internal DMA. The exact
pre-trigger cancellation point is an assumption. Keeping the fill
request through a new ordinary VRAM command caused the second half of
a longword write to stop in [Tony La Russa Baseball](../../../../apps/genesis_probe/compatibility.md#tony-la-russa-baseball).
A checkpoint preserves the armed state, fill byte, count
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
