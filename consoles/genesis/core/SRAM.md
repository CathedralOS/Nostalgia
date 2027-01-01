# Cartridge backup memory and expansion registers

[The device](https://github.com/CathedralOS/Silicon/blob/main/cartridge/storage/sram.omg) models a low byte lane on a linear or banked
cartridge. The [Sega Genesis Software Development Manual, v2.0, p. 26](https://gendev.spritesmind.net/files/md/tech/Genesis%20Software%20Development%20Manual%20%5BVersion%202.0%5D%20%5B1991-07-09%5D.pdf#page=26)
describes 8 KiB and 32 KiB of backup RAM on odd addresses in the
$200000–$203FFF and $200000–$20FFFF windows, respectively.
[Header fields](https://www.plutiedev.com/rom-header) describe the
device type and range. [Genesis Plus GX](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L400-L412)
also enables separate SRAM at power-on.

## Volatile cartridge RAM

The [RAM descriptor](https://www.plutiedev.com/rom-header) with
`RA A0 20` specifies 16-bit RAM without a battery. The
[linear decoder](https://github.com/CathedralOS/Silicon/blob/main/cartridge/slot.omg) accepts an even first address and an
inclusive odd last address in `$200000–$3FFFFF`. The window must fit
128 KiB and start above both the declared ROM end and the image.
Rejecting overlaps keeps the program visible even when an old header
describes RAM where the image now contains code.

The [probe](../../../apps/genesis_probe/README.md) can also request
128 KiB at `$3E0000–$3FFFFF` on a plain linear cartridge with no
declared RAM or EEPROM. This models a possible development board
for [software that probes writable memory](../../../apps/genesis_probe/compatibility.md#volatile-cartridge-ram).
The placement and capacity are an explicit assumption. The image
alone does not identify the development hardware.

Within the window both byte strobes work. The even byte holds the
high half of a word. CPU fetches, DMA and banked Z80 accesses see
the same storage. Power starts it at zero for deterministic replay.
A reset preserves it and a board copy gets its own bytes. Neither
save import nor export includes volatile memory.

## Lock-on cartridges

The [MK-1563 board](https://github.com/CathedralOS/Silicon/blob/main/cartridge/mappers/stacked.omg) places a 2 MiB ROM at zero.
The connector receives the upper half of the cartridge select.
At `$200000–$3FFFFF` an attached cartridge sees the original address
and mirrors its ROM according to its own chip size. With no attachment,
68000 data reads sample the undriven bus. Mirroring the base ROM
would expose a second header at `$200100` and signal a false insertion.
Fetches and DMA from the empty connector remain unsupported.

The [lock-on wiring](https://www.plutiedev.com/lockon) shares bit 0
of register `$A130F1` between the guest save switch and a separate
256 KiB ROM. At power the guest ROM is visible. Setting the bit
enables guest SRAM when present and selects the patch chip, when
supplied, at `$300000–$3FFFFF`. Its four mirrors take priority over
the guest. Clearing the bit restores the attached ROM. The CPU, DMA
and banked Z80 share these selects. A copied board keeps its latch
and save bytes independently.

| Packed length | First attachment at `$200000` | Second at `$400000` | Patch offset |
| --- | --- | --- | --- |
| 2 MiB | Empty | — | — |
| 2.5 MiB | 512 KiB | — | — |
| 3.25 MiB | 1 MiB | — | `$300000` |
| 4 MiB | 2 MiB | — | — |
| 5.25 MiB | 2 MiB | 1 MiB | `$500000` |

These layouts come from local image comparisons. Require the base
product field and zero-based ROM declarations matching the chip sizes.
The two attachments in the largest layout are alternatives. Choose
one at power with [the probe](../../../apps/genesis_probe/README.md#lock-on-selection).
The base and first attachment exactly match the combined 4 MiB
image. The base, second attachment and patch exactly match the
3.25 MiB image. A missing patch is never synthesized. Other guest
sizes, arbitrary add-on boards and hot swapping are unverified.

## Extended linear ROM

Some cartridges also supply contiguous ROM above `$3FFFFF`. Compare
the [extended map in Genesis Plus GX](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L870-L880).
After checking the paged boards, the [decoder](https://github.com/CathedralOS/Silicon/blob/main/cartridge/slot.omg) accepts
an even-sized image over 4 MiB through 8 MiB if its Genesis header
declares the entire image starting at zero. We exclude EP and RA
save declarations because the extended save wiring is unknown.

CPU data, fetches, DMA and Z80 bank reads use the same ROM offsets.
Writes to those bytes have no effect. The expansion select past
the declared end stays empty. This is a conservative bound on a
board whose physical mirrors have not been measured.

## Fixed ROM chip selects

The [insertion check](split_rom.omg) selects a [split ROM layout](https://github.com/CathedralOS/Silicon/blob/main/cartridge/mappers/split_rom.omg) once at power.
It keeps the source bytes intact. The CPU, undriven bus preview, VDP
memory DMA and Z80 bank reads all consult the same mapping. A direct
read from a file offset would be incorrect even inside the file.

* [Two 256 KiB chips](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L373-L389)
  with product `00004054-01` and checksum `$A4B3` use A20 for chip
  selection. Only A0–A17 address bytes within a chip. A18, A19 and
  A21 repeat the data. The second chip starts at file offset `$40000`
  in a 512 KiB image or `$100000` in a `$140000`-byte image. The
  latter local image contains four identical copies of the first chip.
* [Two ROMs with dedicated backup RAM](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L430-L456)
  use product `T-172026` or `T-172116`. The first ROM occupies
  `$000000–$1FFFFF`. The second occupies `$300000–$3FFFFF`. In a
  3 MiB dump the second ROM follows the first immediately. For 4 MiB
  dumps we assume the same packing only if the entire last MiB is
  `$FF` padding. Otherwise ROM offsets match CPU addresses.

On the latter board, 32 KiB of odd-lane SRAM repeats every 64 KiB
throughout `$200000–$2FFFFF`. The SRAM is always selected there and
`$A130F1` does not hide it. Data in that part of an expanded dump
does not initialize the save. As with other low-lane boards, reads
duplicate the low byte and instruction fetches from SRAM are unsupported.

## Backup RAM without a header

Some images omit the RA descriptor even though their startup routines
initialize saves. Select the wiring by image CRC at power in
[expansion](expansion.omg). The existing SRAM device handles odd bytes
starting at `$200001` with no bank switch. The sizes below cover the
observed storage. Physical capacity and mirroring still need confirmation.

* Ya Se Chuan Shuo (`095B9A15`, `6C097CB1`) checks markers at
  `$200001` and `$201001` and clears 2048 odd bytes per invalid slot.
  Map 4 KiB. Only `095B9A15` also needs the four high-byte registers
  at `$400000–$400006`. Compare [MAME's board entry](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L34730-L34742)
  and [register reads](https://github.com/mamedev/mame/blob/master/src/devices/bus/megadrive/rom.cpp#L587-L598).
  The RAM mapping comes from the game accesses.
* Feng Shen Ying Jie Chuan (`6A382B60`) keeps the two expansion
  latches. Its erased header omits the save descriptor.
  [MAME lists an SRAM board](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L18044-L18062)
  with a 16384-byte area. The game checks four odd addresses
  beginning at `$200101` and spaced `$7C0` apart. With blank storage
  it initializes 3968 odd bytes through `$201FFF`. Saving to slot
  four also stops at that address. Map the observed 4 KiB, including
  128 bytes before the first record. Larger sizes and mirrors
  remain unverified.
* Wu Kong Wai Zhuan (`0BD70E54`) uses the same 400-byte blocks at
  `$320` address intervals as `880A916E`. Map the 8 KiB declared by
  the latter revision through `$203FFF`. See also the
  [catalogued range](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L34322-L34329).
  Keep using the header for `880A916E`.
* Chao Ji Da Fu Weng (`2E2EA687`) writes a marker at `$200FE9` and
  reads it back before continuing. The board replay accessed odd bytes
  from `$200001` through `$2012BF`. Use 8 KiB on the low lane within
  the [provisional 16 KiB window in MAME](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L14423-L14428).
* NBA Action, January 4, 1994 (`2491DF2F`) declares volatile RAM over
  program ROM at `$080000–$0FFFFF`. Its statistics code accesses
  `$200065–$20078F` on the same byte lane as January 16 and retail.
  Both later headers specify 8 KiB from `$200001` through `$203FFF`.
  Use that wiring for the earlier board. The overlapping descriptor
  remains invalid for volatile storage.
* NHL 96 (`8135702C`) sums the low bytes of 8190 words, with two
  more positions for the sum and its complement. Buck Rogers
  (`44E3BFFF`) writes two test bytes at `$200005` and `$200007`.
  When those stick, reads extend to `$203B95`. Map 8 KiB for each.
  Compare the address windows for [NHL](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L6026-L6031)
  and [Buck Rogers](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L1318-L1323).
* Madden NFL 98 (`E051EA62`) accesses odd bytes through `$208003`
  on the setup route. Use 32 KiB on the low lane of the
  [provisional 64 KiB window](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L21280-L21285).
* Might and Magic III, Isles of Terra prototype (`6EF7104A`) leaves
  the descriptor blank. New Game clears 8192 even addresses from
  `$200000` through `$203FFE` but checks the marker on odd addresses
  `$200001–$200007`. With the low lane connected, all 13844 reads
  in a 4200-field startup trace were odd, reaching `$203EF3`.
  Use 8 KiB provisionally. [MAME lists a 32768-byte SRAM area](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L22219-L22233).
  The [power-cycle replay](../../../apps/genesis_probe/compatibility.md#role-playing-games-and-cartridge-ram)
  checks the observed range. Capacity above it and the effect of
  even-byte writes on the prototype board remain unknown.
* HardBall III (`A4F2F011`, `ACLD012`) leaves the descriptor blank.
  [MAME identifies this dump as an SRAM cartridge](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L19264-L19274).
  [BlastEm's board table](https://sources.debian.org/src/blastem/0.6.3.4-3/rom.db/)
  gives 32 KiB on the odd lane. The program at `$1C972` probes
  `$200001 + $FFFE`, inverting the byte, comparing it and restoring it.
  The [exhibition replay](../../../apps/genesis_probe/compatibility.md#hardball-iii)
  accessed odd addresses from `$200001` through `$20FFFF`. Mirroring
  above this range remains unverified.
* College Football USA 96 (`E70BD01D`, `B9075385`) clears overlapping
  groups of four odd bytes with `MOVEP.L`, advancing four addresses
  per group. The last write reaches `$202003`, two bytes of storage
  beyond 4 KiB. Use 8 KiB provisionally.
* Slam (`C19C200E`) tests a word with `MOVEP.W` and initializes odd
  bytes through `$203FFF`. The dump ends at length `$1F485A`. That
  length only admits a CRC check. It does not select the device.
* Barver Battle Saga (`D37A37C6`) fills 8192 positions with `$09`
  and reads them back. Shui Hu Zhuan (`61E458C3`) and Tun Shi Tian
  Di III (`EA57B668`, `B23C4166`) clear 8192 odd bytes each. Keep
  the expansion latches on Barver and Shui Hu Zhuan independent of
  save RAM.

See the [readback and controller checks](../../../apps/genesis_probe/compatibility.md#odd-byte-backup-ram).

### Save windows detected during play

These eight images lack a usable save descriptor. The address spans
agree with the SRAM entries in [MAME's Mega Drive catalog](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml).
The table gives **stored bytes**, one per word. Match the image CRC
before connecting the device. The extra 768 KiB size in the header
filter admits the Might and Magic image.

| Image | Capacity | Observed accesses |
| --- | --- | --- |
| NBA Live 98 (USA) | 8 KiB | Tests and restores the byte at `$203FFF`. NBA Live 95–97 declare this range on the odd lane. |
| Starflight (USA, Europe) and Rev A | 8 KiB | Writes 4096 odd bytes from `$201001` through `$203FFF`. |
| PGA Tour Golf (PGA07) | 8 KiB | Combines word transfers with odd-byte writes and reads through `$203F7D`. The catalog identifies an 8 KiB CXK5864. |
| ATP Tour Championship Tennis (July 19, 1994) | 8 KiB | Initializes all 8192 odd bytes through `$203FFF`. |
| Might and Magic – Gates to Another World | 8 KiB | Writes odd bytes across `$200001–$203FFF`. |
| NHL 98 (USA) | 32 KiB | Scans 32768 positions through `$20FFFF`, then writes words up to `$20FFFE` on first use. |
| World Pro Baseball 94 (Taiwan) | 32 KiB | Reads through `$20FFFF` and writes words in `$200000–$20293C`. The lane assignment is provisional. |

See the [cold boot comparisons](../../../apps/genesis_probe/compatibility.md#save-windows-after-a-cold-boot).

## Development cartridges with large saves

From August 10, the NFL '95 development images below use a 2 MiB ROM and an independent
odd-byte save window starting at `$200001`. Their RA headers are
absent, displaced by two bytes or too short for the program's data.
Compare the [prototype declarations](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L23545-L23769)
with the [retail window](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L23512-L23524).
The mapping below is inferred from local CPU traces. The physical
development boards have not been measured.

| 1994 revision | Save capacity | Evidence from the program |
| --- | ---: | --- |
| August 10, both August 12 images, August 17 (regular), August 22 | 32 KiB | Writes team lists as groups of three low bytes for two 12-bit player numbers. Initialization accesses reach at least `$2054C8`. |
| August 30, August 31, September 1 | 64 KiB | Clears 108 records at `$212297`, stride 82 bytes, then reads the last byte of each record during lineup selection. |
| September 2, September 4, both September 5 images | 64 KiB | The same array starts at `$2127A7` with a stride of 94 bytes. The final odd byte is `$214F4D`. |
| September 6–9 | 32 KiB | The array moved down to `$20D857`, ending at `$20FFFD` as in retail. |

The [insertion check](expansion.omg) uses the stored checksum only to
decide whether to calculate the full CRC. Only matching payloads select
these boards. August 1 and 5 use [lower addresses](#relocated-development-ram).
August 17 Alt 1 tries to execute in the save window and stays on
normal header detection. Both September 11 builds and the
retail image already declare the 32 KiB chip.

The [linear decoder](https://github.com/CathedralOS/Silicon/blob/main/cartridge/slot.omg) selects `$200000–$20FFFF` for the
32 KiB chip. The 64 KiB chip additionally decodes A16 and extends
through `$21FFFF`. Neither needs a bank register. A word store updates
one low byte. A read outside the window returns to the ROM mapping.
Existing 8 KiB saves for the undersized headers no longer match the
required buffer length. The import API rejects them and cannot
recover records that previously aliased each other.

See the [controller and save checks](../../../apps/genesis_probe/compatibility.md#nfl-95-development-cartridges).

## Relocated development RAM

CPU traces show five development images using writable space inside
the padding of a 2 MiB dump. Both processors must go through the
[cartridge decoder](https://github.com/CathedralOS/Silicon/blob/main/cartridge/slot.omg) there, including prefetch and DMA.
An even first address in the parallel board table selects consecutive
bytes on both lanes. The exclusive limit bounds this window, while
the nonzero save length distinguishes it from volatile work RAM.

| NFL '95, 1994 | CRC-32 | Both lanes | Program evidence |
| --- | --- | --- | --- |
| August 1 | `5A57EA4E` | `$1F8000–$1FFFFF` | `$DBE0` packs two 12-bit player numbers into three consecutive bytes at `$1F81DE`, with 81 bytes per row. `$DB9A` reads them back. |
| August 5 | `88D51773` | `$1F0000–$1FFFFF` | `$DED0` uses three words at `$1F04AC`, with 162 bytes per row. `$DE86` retains the high byte of the first word. August 10 masks it off. |

The failing movement runs wrote through `$1FA1EC` and `$1F4DE6`
respectively. The lower bounds follow initialization. The upper
bounds assume power-of-two devices ending at the ROM boundary.
Persistence is inferred from the Save Records option. The
[prototype listings](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L23529-L23543)
do not confirm the capacity or battery.

These NBA Action '95 images all declare 8 KiB at `$200001`. They
access a larger array on the low lane. The table uses 32 KiB,
as on later revisions. Addresses below give the first connected byte.

| Revision | CRC-32 in date order | First byte |
| --- | --- | --- |
| November 18 and December 2, 1994 | `2D411E4B`, `04BF6F6E` | `$1F0001` |
| November 23 | `4650CFCC` | `$1E0001` |
| December 15 | `10A3B46D` | `$210001` |
| December 9 and 30, January 3, 8 and 12, 1995 | `2B198487`, `D87956C9`, `374AF160`, `0A6B7B9E`, `B47FF025` | `$200001` |

On December 2, the checksum loop at `$1C184C` visits `$59BF` low
bytes starting with the word at `$1F0002`. On December 15 the loop
at `$1C4252` visits `$61D4` starting at `$210002`. An undersized
mirror can corrupt a record without causing a bus fault. Previous
8 KiB saves fail the length check and cannot supply the missing data.
See the [replay checks](../../../apps/genesis_probe/compatibility.md#relocated-sports-saves).

## Switched backup without a descriptor

Two World Series Baseball '95 development images contain 3 MiB of
ROM but declare only 2 MiB and omit the RA field. The December 8
and 14 builds have CRC-32 `8846B050` and `385BE354` respectively.
The [board table](expansion.omg) selects a switchable 32 KiB odd-lane
device at power. ROM starts visible. The same register and storage
paths handle the later builds with a descriptor.

The December 14 program writes 1 to `$A130F1` at `$3D204`, stores
a byte at an odd address above `$200000`, then writes 2 at `$3D20E`
to restore ROM. The read loop at `$3D286` brackets each load the same
way. The [replays](../../../apps/genesis_probe/compatibility.md#world-series-baseball-95-save-switch)
reached `$20E587` on December 8 and `$20E5BF` on December 14. All
observed save transfers used odd addresses. A 16 KiB device would
alias the upper records. The 32 KiB capacity follows the December 28
descriptor and remains an inference for the two earlier boards.

## Expansion registers

[The cartridge mapping](linear.omg) selects an [expansion decoder](https://github.com/CathedralOS/Silicon/blob/main/cartridge/expansion.omg)
once at power. The 68000, external DMA and the Z80 bank see the same
registers. A copy of the board retains the latch values. These volatile
bytes stay separate from the persistent save buffer.

Outside any extended ROM and without an expansion decoder, bank selector or Super Fighter board,
68000 data reads at `$400000–$7FFFFF` sample the next instruction word.
Byte reads take the addressed lane and writes have no effect. Compare
the [Genesis Plus GX default map](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L361-L371)
and its [open bus reads](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L42-L62).
This is the same prefetch approximation used for absent Mega-CD ports.
Instruction fetches, external DMA and Z80 banking do not use this
fallback. A missing board identification can now look like an empty
window, so check bank switching and saves separately on unknown boards.

The affected boards lack a reliable mapper field. Some share the same
serial even though different address pins select the second register.
We filter by size and header checksum, then use the CRC-32 of the
uncompressed cartridge to select the wiring for known dumps. A different
dump needs independent identification. The fourfold overdump of Chao Ji
Poker has the same hardware as the 1 MiB image. No ROM bytes change.

| Decoder | Address selection | Upper data byte |
| --- | --- | --- |
| Creaton A1 or A12 | $400000 and either $400002 or $401000 | $90, $D3 |
| Two latches | $400000 through $400007, A2 selects the latch, A1 is ignored | Last byte written, initially zero |
| Fixed outputs | $400000, $400002, $400004, $400006 | $55 $0F $AA $F0, $55 $0F $C9 $18, $63 $98 $C9 $18 or $63 $98 $C9 $F0 |
| Four-bit latch | $400002 repeated every 16 bytes on page $40 | Latched value minus one, wrapping to $FF at zero |
| Partial fixed outputs | First pair, only $400004 or last pair | $55 $0F, $C9 or $C9 $F0 |
| Upper pages | $48xxxx, $4Axxxx, $4Cxxxx, $4Fxxxx | $AA, $0A, $F0, $00 |

The [Genesis Plus GX board table](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L162-L226)
documents these layouts by stored and calculated ROM checksums. Compare
[MAME's Creaton address selection](https://github.com/mamedev/mame/blob/master/src/devices/bus/megadrive/rom.cpp#L726-L756)
and [PicoDrive's latch masks](https://github.com/notaz/picodrive/blob/master/pico/carthw.cfg#L418-L462).
Only the documented register words are decoded here. Wider mirrors,
the undriven low lane (modeled as zero) and word writes to the byte
latches need hardware confirmation.

For partial fixed outputs, unpopulated words inside the four-word
block leave the CPU bus undriven. The board uses the same next-word
approximation as an empty expansion slot and counts the read. For
example a board with only the `$C9` output drives `$400004` and leaves
`$400006` open. See the [register selection](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L198-L209),
[unmatched reads](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L2327-L2341)
and [bus sampling](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L42-L62)
in Genesis Plus GX. This is an emulator comparison. The physical
boards have not been measured. The fallback does not apply to writes,
instruction fetches, DMA or addresses outside the block.

For the [two fighting games](../../../apps/genesis_probe/compatibility.md#fighting-game-cartridge-registers)
the CRC identifies different circuits at the same addresses.

* Soul Blade (`F26F88D1`, `0000/0C5B`) uses the fixed `$63 $98 $C9 $F0`
  [output sequence](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L227-L228).
  [MAME](https://github.com/mamedev/mame/blob/master/src/devices/bus/megadrive/rom.cpp#L777-L787)
  agrees on the last three bytes. The first output remains uncertain.
* Tekken Special (`010F6369`, `0000/C2F0`) writes the upper byte at
  `$400000` to reset a four-bit latch. Writes with bit zero set at
  offsets 4, 6, 8 and 10 set bits 0 through 3 respectively. Zero
  writes leave them set. The output is at offset 2. Compare
  [MAME's data lane](https://github.com/mamedev/mame/blob/master/src/devices/bus/megadrive/rom.cpp#L1087-L1126)
  and the [Genesis Plus GX registers](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L2393-L2446).
  The decoder ignores writes to the output, the lower byte and
  offsets 12 and 14. The latter two may be mode pins. Their effects,
  the zero readback and the extent of mirroring need hardware confirmation.

Two boards use the same registers through Z80 bank `$400000`.
The checksum pairs below are the stored value followed by the sum
of the big-endian words from `$200` to the end of the cartridge.

* Barver Battle Saga (`D37A37C6`, `30B9/1C2A`) writes at Z80
  `$8004` and reads the same byte at `$8006`. The A1 alias matches
  [the paired latches on Shui Hu Zhuan](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L168-L171).
  Both boards also use 8 KiB of [backup RAM](#backup-ram-without-a-header).
* Meng Huan Shui Guo Pan – 777 Casino (`42DC03E4`, `0000/F8D9`)
  reads all four even addresses from Z80 `$8000` through `$8006`.
  Use the provisional [fixed output table](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L223-L224)
  `$63 $98 $C9 $18`. The trace confirms the reads. It cannot prove
  the values on the original pins.

The upper pages use the [PicoDrive page values](https://github.com/notaz/picodrive/blob/master/pico/carthw.cfg#L389-L396)
and [MAME's four documented page selections](https://github.com/mamedev/mame/blob/master/src/devices/bus/megadrive/rom.cpp#L604-L611).
Mirroring throughout each 64 KiB page is an assumption. No other pages
are enabled on those boards.

## Realtec cartridges

The [Realtec decoder](https://github.com/CathedralOS/Silicon/blob/main/cartridge/mappers/realtec.omg) selects the final 8 KiB of a
512 KiB ROM at power and board reset. This block repeats throughout
the 4 MiB window, including the 68000 vectors. The game programs the
two address lines below before enabling the rest of the ROM. The
68000, VDP DMA and banked Z80 use the same mapping.

| Byte address | Effect before enable |
| --- | --- |
| `$402000` | Bits 0 and 1 select which of byte address bits 17 and 18 to override. |
| `$404000` | Bits 0 and 1 supply the levels for those overrides. |
| `$400000` | Setting bit 0 enables the full ROM and locks both settings until board reset. |

All other address bits below 19 pass through once enabled. The
registers are write-only. Unselected data reads use the normal
prefetch approximation. The mapping follows the [startup
mirror](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L986-L999)
and [hardware-tested address selection](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L1864-L1920)
in Genesis Plus GX. The high byte of word writes follows
[MAME's lane selection](https://github.com/mamedev/mame/blob/master/src/devices/bus/megadrive/rom.cpp#L833-L849).
Word strobes and the cartridge reset signal during a TMSS header
check still need physical confirmation. The board starts without a
TMSS boot ROM.

## SMW64 cartridge

The [SMW64 board](https://github.com/CathedralOS/Silicon/blob/main/cartridge/mappers/smw64.omg) has a 1 MiB ROM. The lower 512 KiB
repeats once. The 68000 sees floating data at `$100000–$3FFFFF`.
The upper 512 KiB supplies four 64 KiB windows at `$600000–$63FFFF`,
all initially on the last page. A19 is ignored across `$6xxxxx`.
See the [reference map](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L833-L864)
and [register behavior](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L1698-L1862).

* With D7 enabled at `$610003`, D2–D4 at `$670001` select the first
  window. Command 7 at `$600001` uses the same bits at `$600003`
  for the second window. The last two remain fixed.
* Commands 0 and 1 update the first and second pairs of outputs at
  `$66xxxx`. The first uses the change in the data latch, the second
  uses the written value. Each pair has an even base.
* A read at `$670001` returns either the complement of the first
  `$64xxxx` operand or the AND of both operands while enabled. The
  control bits can also update the first pair or the group of four
  outputs in the second half of the `$66xxxx` table. Reading `$670003`
  clears D7 in the result and skips that update.

The 68000, banked Z80 and VDP DMA share the window selection and
read strobes. Prefetch previews leave the latches alone. The device
uses the low eight bits of writes and zero-extends word reads.
Byte lane behavior, undocumented commands and power-on register
values still need confirmation on a physical cartridge.

## 64 KiB page selector

The [Bank64 decoder](https://github.com/CathedralOS/Silicon/blob/main/cartridge/expansion.omg) uses four byte latches and a
separate page selector. The Tenchi o Kurau III image has CRC-32
`E833BC6E` and the stored and computed checksums `9490` and `8180`
from the [Genesis Plus GX board list](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L137-L138).
The CRC selects the wiring only at insertion.

* In `$400000–$4FFFFF`, A3 and A2 select one of four latches.
  Byte reads at either parity return the stored byte. Word reads
  zero-extend it. Writes store the low eight bits. This follows the
  [byte and word handlers](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L491-L505)
  and [register logic](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L2285-L2323).
* [Writes in `$600000–$6FFFFF`](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L2378-L2390)
  select a [64 KiB page](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L1992-L2016).
  Zero restores the linear map. For any nonzero write, D0–D3 replace
  A16–A19 throughout the first MiB, even when selecting page zero.
  Higher ROM addresses retain their original mapping.

The selector and latches power up at zero. Unselected addresses use
the absent expansion behavior. The wiring is based on emulator
evidence. Word access and reset behavior need hardware confirmation.
See the [controller comparisons](../../../apps/genesis_probe/compatibility.md#64-kib-bank-replays).

## LK3 cartridge boards

The [board list](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L140-L157)
identifies eight local images with both registers and bank selection.
It lists only bank selection for Pokémon Stadium. The game also
[exercises the registers during battle](../../../apps/genesis_probe/compatibility.md#stadium-battles-and-campaign-orders).
At PC `$1B88` it starts a transaction that writes `$20` to `$660031`
and mode `$02` to `$660033`, then checks for `$02` at `$660035`.
Nostalgia selects the full LK3 model for this image based on that
nibble exchange. Other modes on this cartridge remain unverified.

A write to the low byte in
`$700000–$7FFFFF` latches D0–D5. In the first MiB those bits force the
corresponding ROM lines A15–A20 high. For example, writing 1 makes the
first two 32 KiB blocks both read from the second block. Writing zero
restores the original mapping. Addresses from `$100000` upward are unchanged.
See the [32 KiB mapper](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L1962-L1990)
and [MAME's address calculation](https://github.com/mamedev/mame/blob/master/src/devices/bus/megadrive/rom.cpp#L650-L679).

On the full board, low bytes in `$600000–$6FFFFF` select the data latch
at +1, mode latch at +3 and readout at +5. The low two mode bits select
left shift by one, right shift by one, nibble exchange or bit reversal.
Both latches power up at zero. The [register logic](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L2340-L2377)
and board list suggest aliases every eight bytes. MAME uses a wider
decode. The exact mirrors, zero on the high lane and low-byte behavior
on word writes still need hardware confirmation.

## Cartridge /TIME select

The cartridge receives /TIME for accesses in $A13000–$A130FF.
The [register model](https://github.com/CathedralOS/Silicon/blob/main/cartridge/expansion.omg) handles the following boards separately
from save control and the Sega page mapper.

* [Radica](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L2126-L2187)
  reads return ones and latch A1–A6. These bits force the corresponding
  ROM lines A16–A21 high. For example, reading $A1307E maps the last
  64 KiB throughout the window. Reading $A13000 restores the linear view.
  The 68000, DMA and Z80 bank all see the same mapping. The $A144xx
  [I/O page](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L608-L616)
  floats on reads and [ignores writes](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L1318-L1325).
  This implementation covers the 64 KiB design. Some collections may
  instead ignore A1 and use 128 KiB banks.
* [Low-byte registers](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L242-L260)
  occupy $A13000 alone or $A13000, $A13002 and $A1303E. Fixed outputs
  ignore writes at their decoded addresses. The [shift variant](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L2325-L2337)
  stores three independent bytes and reads each back shifted right one
  bit. A read leaves the byte intact. Only the low lane captures data.
  The upper window on /TIME-only boards has no write select. A board
  with additional upper outputs still uses its own decoder there.

The CRC entries identify dump revisions. Alternate dumps sharing the
same wiring and fixed values read by software that ignores the result
need independent hardware confirmation. The model does not edit the
image, inspect guest code or vary its behavior by program counter.

## Parallel memory selection at power

* Require a [recognized Genesis header](../../../media/cartridges/genesis_header.omg)
  with bytes `52 41 F8 20` at $1B0. Read the inclusive big-endian addresses
  at $1B4 and $1B8. F8 selects the odd lane, so set bit zero of both endpoints before checking that they increase and stay below $400000.
  The supported device holds 2 through 32,768 bytes.
* The declared ROM starts at zero and includes the header. SRAM is selected
  at power when its first word follows both supplied and declared ROM.
  The ROM mirror mask uses the supplied image length.
* Overlap requires the switchable configuration below. In that case the
  upper 2 MiB starts in ROM mode and write protection starts clear.
* Also accept [parallel EEPROM](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/sram.c#L46-L59)
  with `RA F8 40` on the odd lane starting at $200001 and spanning
  at least 512 stored bytes. Treat these ranges as byte storage with
  immediate writes. High-lane and 16-bit devices remain unsupported.

## Two-wire EEPROM

[Board identification](eeprom.omg) uses the header product field, image
length and `RA E8 40` declaration. These are heuristics based on the
[Genesis Plus GX cartridge list](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/eeprom_i2c.c#L117-L140)
and [bus wiring](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/eeprom_i2c.c#L582-L761).
The header alone cannot identify the fitted memory. Some EA boards
and the 3 and 4 MiB Acclaim `T-81406` boards need identification even
without that declaration.

The [4 MiB board](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L12822-L12835)
shares the 3 MiB board's product field and 24C04 interface.
The routine at `$AF8` selects serial reads with a zero word at
`$200000` and drives SCL low. The loop at `$7CC` drives SDA high and
low with byte writes to `$200001`, reading back each level 256 times.
Failure leads to blue stripes and a loop at `$80C`. Success restores
ROM reads with a word of one. See the [bus test](../tests/sram.omg)
and [tournament replays](../../../apps/genesis_probe/compatibility.md#acclaim-tournament-boards).

| Board | Chip | Clock | Data in | Data out |
| --- | --- | --- | --- | --- |
| Sega, up to 2 MiB | X24C01 | D1 | D0 | D0 |
| Electronic Arts | X24C01 | D6 | D7 | D7 |
| Acclaim 16 Mbit | X24C02 | D1 | D0 | D1 |
| Acclaim 32 Mbit | 24C02, 04, 16 or 65 | Even byte D0 | Odd byte D0 | D0 |

The first three boards decode the upper 2 MiB. On the last board
an aligned word write in $200000–$2FFFFF selects ROM reads with D0
set or serial reads with D0 clear. Power selects ROM. Byte writes
drive the lines independently. The uppermost MiB stays in ROM mode.
Unused even byte reads return $FF as an open-bus approximation.

Silicon handles the pin transitions. A STOP commits pending writes
immediately. Busy timing and write protection on the chip remain
unmodeled. The save API below returns committed bytes in device address
order. Copy the entire board to preserve an in-flight transaction.

### Codemasters and J-Cart

The [port decoder](https://github.com/CathedralOS/Silicon/blob/main/cartridge/storage/eeprom.omg) distinguishes the serial clock and data
writes at `$300000–$37FFFF` from the pad select at `$380000–$3FFFFF`.
The former drives SCL from D1 and SDA from D0. Reads in that range
still select ROM. In the upper window D7 returns SDA and a write to
D0 changes TH for both [cartridge pads](https://github.com/CathedralOS/Silicon/blob/main/cartridge/storage/jcart.omg). On a pad-only
board SDA stays high. Cricket boards have only the serial device.

The caller supplies pressed-button masks with
[`set_cartridge_pads`](../console.omg). The register at `$38FFFE`
returns pad three on D0–D5, TH on D6 and pad four on D8–D13.
The pads use the same [three-button lines](https://github.com/CathedralOS/Silicon/blob/main/cartridge/storage/jcart.omg) as P1 and P2.
They leave the expansion port alone.

| Product | Initial stack | Header checksum | Pads | Serial device |
| --- | --- | --- | --- | --- |
| `T-120066`, `T-123456` | Any | Any | Yes | None |
| `00000000` | `$FFFFFFFC` | `$165E` or `$168B` | Yes | None |
| `00000000` | `DNLD` | `$168B` | Yes | 24C08 |
| `00000000` | `DNLD` | `$165E` | Yes | 24C16 |
| `T-120096` | Any | Any | Yes | 24C16 |
| `T-120106` | Any | Any | No | 24C08 |
| `T-120146` | Any | Any | No | 24C65 |

These are identification heuristics for unpaged images up to 2 MiB.
They follow the Genesis Plus GX [board table](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/eeprom_i2c.c#L146-L156),
[address decoding](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/eeprom_i2c.c#L817-L885)
and [TH readback](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/input_hw/gamepad.c#L294-L305).
[MAME](https://github.com/mamedev/mame/blob/master/src/devices/bus/megadrive/jcart.cpp)
models Micro Machines 2 with a smaller 24C08 and decodes narrower
addresses. The fitted capacity and aliased addresses need hardware
confirmation. The [bus tests](../tests/sram.omg) cover byte lanes,
pad select, serial acknowledgments and a save round trip.

## ROM pages

The [cartridge decoder](https://github.com/CathedralOS/Silicon/blob/main/cartridge/slot.omg) follows the
[Sega mapper register layout](https://plutiedev.com/beyond-4mb).
Power maps pages 0–7 in order across the 4 MiB window. The first
512 KiB stays fixed. Odd byte writes at `$A130F3` through `$A130FF`
or the low byte of aligned word writes select pages for banks 1–7.
The 68000, DMA and Z80 read the same selection. Physical address bits
wrap at the next power of two, following the
[Genesis Plus GX page mask](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L1275-L1306).
Unpopulated bytes below that bound read as `$FF`.

The decoder accepts the `SEGA SSF` system marker. For older headers
it also infers the board when the declared ROM spans `$000000–$3FFFFF`
and the image has whole extra 512 KiB pages, up to 8 MiB total.
This heuristic can misidentify other boards with the same layout.
Ordinary linear cartridges ignore writes to these page registers.
Combining this mapper with serial saves, extended page-zero switching and lock-on wiring
remain outside this model.

## Super Fighter cartridges

[The SF decoder](https://github.com/CathedralOS/Silicon/blob/main/cartridge/mappers/super_fighter.omg) uses the six bytes from header
offset `$180`, image length and, for SF-001, the stored checksum.
Power resets the bank, enable and lock latches. CPU reset keeps
them. Bank writes use the supplied byte or low byte of a word in
the first 64 KiB. The 68000, DMA and banked Z80 reads use the same
mapping. The [board tests](../tests/sram.omg) use synthetic images.

* **SF-001, 4 MiB.** Writes with A11–A8 equal to `$E` control
  [the first 256 KiB](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L1311-L1393).
  Bit 7 places ROM at `$380000` in that window. Bit 6 disconnects
  the first 4 MiB. Bit 5 locks the configuration until power.
  The [save layout](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/sram.c#L190-L205)
  normally supplies 32 KiB on odd addresses in `$400000–$40FFFF`.
  Checksum `$3E08` instead overlays the same capacity across
  `$3C0000–$3FFFFF` while bit 7 selects the alternate bank and bit 6
  is clear. ROM is visible there at power.
* **SF-002, `$220000` bytes.** Bit 7 of a write to the first
  64 KiB [maps the low ROM](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L1404-L1426)
  into `$200000–$3BFFFF`. Clearing the bit exposes the upper
  image and erased padding. The low lane at `$3C0000` holds 8 KiB
  of SRAM. The shorter 2 MiB image has a different save header
  and retains its ordinary linear mapping.
* **SF-004, 2 MiB.** At [power](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L612-L649)
  the first 256 KiB repeats throughout the first 2 MiB. For
  [register writes](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L1431-L1567)
  A11–A8 select `$D` for SRAM enable (bit 7), `$E` for ROM mode and
  `$F` for the starting bank (bits 6–4). Mode bit 6 selects five
  consecutive banks with wrap, bit 5 disconnects ROM and clearing
  bit 7 locks the controls. The /TIME low lane reads the starting
  bank in bits 6–4. SRAM repeats across `$200000–$2FFFFF` when
  enabled. The physical capacity needs confirmation. This model
  follows the 32 KiB odd-lane mapping described by the bank handler.
  The [save header override](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/sram.c#L207-L213)
  gives a smaller range.

Unselected cartridge data reads use the board's prefetch approximation
on the 68000 and pull-ups on the Z80. Fetches from these holes or SRAM
stop. Exact lane behavior, lock timing and save mirrors need physical
measurements. The common save API transfers only the physical bytes.

## T-5740 cartridges

The [board](https://github.com/CathedralOS/Silicon/blob/main/cartridge/mappers/t5740.omg) requires an 8 MiB Genesis image with product
prefix `T-5740` at offset `$183` and `EP` at `$1B0`. The [ROM decoder](https://github.com/CathedralOS/Silicon/blob/main/cartridge/slot.omg)
shares its page table between 68000 reads, external DMA and the Z80.
During startup it mirrors the low 32 KiB throughout the cartridge
window until the third byte read in `$010000–$01FFFF` inclusive.
This is an approximation based on [PicoDrive's startup count](https://github.com/notaz/picodrive/blob/master/pico/carthw/carthw.c#L378-L412)
and [reset mapping](https://github.com/notaz/picodrive/blob/master/pico/carthw/carthw.c#L429-L455).
The exact address decode and reset sequence need board measurements.

After startup, pages 0–4 remain fixed. The [bank registers](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L1570-L1633)
select three 512 KiB windows. Use odd byte writes or the low byte of
aligned word writes. The standard Sega page register writes are ignored.

| Low byte | Pins |
| --- | --- |
| `$A13001` | Mode, initially 1. Bit 1 enables page changes. |
| `$A13003`, `$A13005`, `$A13007` | D0–D3 select ROM pages 0–15 at `$280000`, `$300000`, `$380000` respectively. |
| `$A13009` | D0 data in, D1 clock, D2 /HOLD, D3 /CS. |
| `$A1300B` | D0 data out. |

The [mode gate](https://github.com/notaz/picodrive/blob/master/pico/carthw/carthw.c#L310-L337)
and [output port](https://github.com/notaz/picodrive/blob/master/pico/carthw/carthw.c#L365-L375)
follow PicoDrive. The [SPI wiring](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/eeprom_spi.c#L39-L47)
uses the 64 KiB, 128-byte page model in Silicon. The device completes
programming on deselect. No busy delay or mode-based SPI gate is modeled.
The common save API transfers committed bytes. Copy the board for the
chip's live pins, status and pending page. The [bus tests](../tests/sram.omg)
cover byte and word selection, startup, bank visibility and save round trips.

## Cartridge register zero

[Sega's Mega Drive Technical Information, Regarding MEGA DRIVE Bank Switching](https://device.report/m/55cc8ed622c4bb453d08032a76b03b32ee4e41a5f3c09382b5fecdd0afe6268d#:~:text=Regarding%20MEGA%20DRIVE%20Bank%20Switching)
defines register zero and its reset state. This register controls only
SRAM starting at $200001 and a 2–4 MiB image whose length matches the
declared ROM end plus one. On Sega banked images of at least 2 MiB
the header can describe just the initially visible ROM. Switching back
from SRAM restores the selected pages. At exactly 2 MiB some boards still use the
[switch for save RAM](https://www.plutiedev.com/lockon). We allow the switch
there while preserving initial access for separate RAM. This is a board
selection heuristic. Headers do not specify the wiring.

Write a byte at $A130F1 or the low byte of a word at $A130F0. On ordinary linear boards without a switch the write has no effect. The serial boards above use separate pin wiring.

* D0 set selects SRAM and disconnects ROM across $200000–$3FFFFF for
  CPU, DMA and Z80 bank reads. D0 clear
  restores the original ROM mapping and hides SRAM without erasing it.
* D1 set protects selected SRAM. Valid writes complete without changing
  the bytes. This follows the Sega register table and
  [Genesis Plus GX](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L1201-L1235).
  [Some boards may omit protection](https://github.com/ares-emulator/ares/blob/master/ares/md/cartridge/board/linear.cpp#L55-L59).
* Reserved bits must be zero. Reads, upper-byte writes and undeclared
  save devices stay unsupported.

## Transfers and state

For parallel storage an odd-address byte selects one stored byte. An aligned word write keeps
only its low byte. Word reads repeat that byte in both lanes, including
reads via the shared DMA path. This choice follows the
[ares linear board read](https://github.com/ares-emulator/ares/blob/master/ares/md/cartridge/board/linear.cpp#L30-L40)
and [write](https://github.com/ares-emulator/ares/blob/master/ares/md/cartridge/board/linear.cpp#L70-L72)
model. We have no hardware trace for the undriven upper lane. Standalone
even-byte reads repeat the low byte and even-byte writes have no effect. Instruction fetches from SRAM stop.

The [linear decoder](https://github.com/CathedralOS/Silicon/blob/main/cartridge/slot.omg) assumes a power-of-two device of at least 512 bytes at $200001 repeats across the selected 64 KiB bank, or across the upper 2 MiB when switched in. This approximates missing upper address lines. Other sizes and placements retain exact device bounds within the selected window.

The [console](../console.omg) owns 128 KiB of cartridge storage per
instance. A persistent device uses up to 64 KiB of that buffer.
For persistent devices `power` seeds active bytes with $FF, a deterministic blank-state convention
also used by [Genesis Plus GX](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/sram.c#L70-L79).
An actual battery-backed cartridge can contain arbitrary initial values.
CPU-only `reset` preserves SRAM and the latch. A checkpoint copy includes
the bytes and mapping. `power` reconfigures both.

After power, query `sram_size(@g)`. Zero means no supported persistent device. Call
`import_sram(@mutable g, @input[..])` before running or
`export_sram(@g, @mutable output[..])` to save. For parallel devices byte zero corresponds to
the first odd address and each next byte advances two bus addresses.
Both operations require the exact nonzero size and return false without
copying on failure. The caller associates data with the correct image,
records initial contents for replay and handles files outside the board.
[Tests](../tests/sram.omg) use synthetic headers, instructions and payloads.
