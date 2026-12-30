# Genesis implementation sources

Original Omega implementation in Nostalgia and Silicon. No emulator code, firmware or game payloads were imported. The tests use synthetic headers and short purpose-written machine instructions.

* [Mega Drive cartridge fields](https://plutiedev.com/rom-header) inform [header parsing](../../media/cartridges/genesis_header.omg). The export title falls back to the domestic field. The 32-byte catalog title is a prefix. Region mask bits 0 through 3 indicate domestic 60, domestic 50, overseas 60 and overseas 50 Hz. A lone E selects Europe. An RA declaration with E0, F0 or F8 suggests persistent RAM. The [backup SRAM model](core/SRAM.md) validates the F8 subtype, address range and ROM separation before enabling a device.
* [Memory map](https://plutiedev.com/memory-map) and [three-button protocol](https://plutiedev.com/controllers) describe register placement and active-low button multiplexing. The initial direction and data latches and mirrored word reads follow the behavior documented by [Genesis Plus GX I/O](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/io_ctrl.c#L294-L315) and its [68000 bus implementation](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L487-L494). This is emulator evidence. No hardware capture was used.
* [Silicon MC68000 verification](https://github.com/CathedralOS/Silicon/blob/f43737e6f2f841e691bf3d28c947fdecad8ca21c/processors/m68k/README.md) lists the instruction subset and independent vector comparisons.

## Revision one I/O

The [Genesis Software Manual](https://nemesis.hacking-cult.org/MegaDrive/Documentation/GenesisSoftwareManual.pdf#page=79)
assigns the low nibble of `$A10001` to hardware version. The
[probe](../../apps/genesis_probe/README.md) selects revision zero by
default. With `--rev1`, the [I/O device](core/ports.omg) reports one
independently of the territory and video pins.

The revision-one option models the [TMSS word register](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L1294-L1302)
and [VDP enable comparison](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/genesis.c#L391-L423).
The two words on the `$A140xx` page use address bit 1. Byte writes
have no effect and reads sample the floating bus. A matching pair
enables video ports and a later mismatch disables them again.
The [bus](core/memory.omg) reports a blocked 68000 access as a
fault. The [Z80 bank](core/audio/sound.omg) counts a blocked PSG
write as unmapped. Neither models an indefinite hardware lockup.
Cartridge execution starts directly at reset. System ROM execution
and the `$A14101` bank switch remain unimplemented.

## Cartridge memory mode

[Sega Technical Overview, page 76](https://www.backoldgaming.com/data/medias/files/documents/Genesis_Technical_Overview.pdf#page=76) defines a write-only memory mode selector at `$A11000`. Only D8 counts. Zero selects production ROM, while one requests refresh for a DRAM development cartridge. The [M68000 user manual, figures 5-6 and 5-7](https://www.nxp.com/docs/en/reference-manual/MC68000UM.pdf#page=51) places the even byte on D15–D8. That maps bit 0 of the even byte to D8. The [fixed-ROM board](core/memory.omg) already exposes the sole supported mapping, so selecting it changes no stored state. Rejection of the other lane and unsupported modes is an emulator boundary.

## Sound bus

[Sega Technical Overview, Z80 control](https://www.backoldgaming.com/data/medias/files/documents/Genesis_Technical_Overview.pdf#page=76) specifies the control addresses, bit 8, active-low acknowledgment and reset polarity. Its general statement about power-on access leaves the reset-held interval ambiguous. For the first guest transfer this board uses the reset-asserted, request-clear state from [Genesis Plus GX initialization](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/genesis.c#L290-L305). The [bus transition logic](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/genesis.c#L456-L551) and [Plutiedev upload procedure](https://www.plutiedev.com/using-the-z80) both require release of reset before RAM access.

The [Genesis Sound Software Manual, Z80 mapping](https://gendev.spritesmind.net/files/md/tech/Genesis%20Sound%20Software%20Manual%20%5B1992-02-21%5D.pdf#page=5) assigns the nine serial writes to address bits A15 through A23. For the MC68000 [byte register aliases](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L174-L194), [immediate shift](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/genesis.c#L554-L557) and [initial zero page](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/genesis.c#L290-L305) we follow Genesis Plus GX. Retention across sound reset is a modeling assumption. No physical reset trace is available.

[Genesis Plus GX memory decoding](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L140-L172) and [BUSACK readback](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L493-L512) inform the 13-bit RAM offset and grant predicate. [Genesis Plus GX word writes](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L210-L221) and [BlastEm word writes](https://github.com/libretro/blastem/blob/master/genesis.c#L827-L834) both route the upper byte to a single [sound RAM location](https://github.com/libretro/blastem/blob/master/genesis.c#L698-L709). We use that emulator evidence for aligned RAM writes with an active grant. No hardware capture was available. We use the [duplicated byte read](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L139-L183) and [open bus model](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L45-L60) as references. Sampling the next instruction word approximates prefetch. Failed transfers mark emulator limits. They do not predict physical bus exceptions.

The [granted read and write handlers in Genesis Plus GX](https://github.com/libretro/Genesis-Plus-GX/blob/5d0164bc3f6795c84bc1f0035554743d14604acc/core/mem68k.c#L141-L224)
add seven master ticks per crossing of the sound bus. The
[CPU bus](core/memory.omg) uses this estimate for successful transfers,
including the offset of subsequent operands in the same instruction.
It differs from the three Z80 wait states when the sound CPU accesses
the main bus. The [Micro Machines replay](../../apps/genesis_probe/compatibility.md#sound-bus-transfer-time)
checks the combined timing. Exact arbitration and pipeline timing
still need hardware measurements.

## Periodic bus waits

[Kabuto's hardware measurements](https://www.plutiedev.com/mirror/kabuto-hardware-notes)
describe a two-clock delay on the next transfer every 128 MC68000
clocks with an exception for VDP writes. The
[bus model](core/memory.omg) estimates transfer starts in four-clock
steps from instruction or interrupt entry and includes earlier waits.
The phase starts at reset. Internal instruction clocks and prefetch
can put individual accesses at different offsets on hardware.
The [BlastEm timing discussion](https://www.rhope.retrodev.com/blastem/trac/ticket/24)
also leaves the set of affected accesses uncertain. This approximation
does not model separate work RAM delays or assign the periodic wait
to a competing Z80 ROM read. The [Pac-Man 2 replay](../../apps/genesis_probe/compatibility.md#periodic-bus-waits-and-pac-man-2)
checks interrupt ordering. No physical trace was available for that game.

## VDP-integrated PSG

Sega's [Genesis Sound Software Manual, PSG Control](https://nemesis.hacking-cult.org/MegaDrive/Documentation/GenesisSoftwareManual.pdf#page=100) places the MC68000 port at `$C00011` and permits access independently of the Z80. The [tone and noise registers](https://nemesis.hacking-cult.org/MegaDrive/Documentation/GenesisSoftwareManual.pdf#page=115) and [attenuation table](https://nemesis.hacking-cult.org/MegaDrive/Documentation/GenesisSoftwareManual.pdf#page=116) define the ten-bit tone periods, periodic and white noise, third-tone clock selection and 2 dB steps. Channel amplitude is rounded to the nearest integer from `8191 × 10^(-n/10)` for codes 0–14. Code 15 mutes the channel.

Genesis Plus GX supplies secondary evidence for [the other low-byte aliases](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L1449-L1501), [clock division and feedback taps](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/sound/psg.c#L44-L53), [integrated-chip power defaults](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/sound/psg.c#L102-L133) and [data writes to the latched register](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/sound/psg.c#L226-L304). This model starts with registers cleared, latch 3 selected and the shift register seeded to `$8000`. A zero period counts as one. Rewriting noise control reseeds the shifter. Periodic feedback recirculates bit 0 and white feedback uses bit 0 XOR bit 3.

The board applies writes at instruction start and advances the dividers at retirement. Every 240 master clocks (15 × 16), each tone counter advances one step. After a full period the output toggles and reloads the latest value. Noise shifts every 32, 64 or 128 of those ticks, or on the third tone's rising edge. Fixed rates share a free-running divider. The initial low tone phases, the phase of that divider and the placement of writes within an instruction are deterministic approximations. No physical audio captures were used.
