# Library sweep

The [probe](probe.omg) samples the picture every 16 fields. It counts a change between successive nonzero samples. An error screen can animate, and a working game can wait indefinitely for input. Use the [reviewed pictures](README.md#reviewed-milestones) to check specific outcomes.

## Full rerun with shared character rows

I ran the [neutral procedure](../../../docs/snes/VERIFICATION.md#procedure-and-historical-baseline) at `891492c` with eight workers for the initial and extended passes. All 1,861 archive paths and selected members matched the [retail selection](#cartridge-and-pack-selection). Every row was measured again. No CPU stopped, no archive read failed and every accepted image reached its requested field count.

| Observation | 320 fields | After 161 extended runs | After ten companion runs |
| --- | ---: | ---: | ---: |
| Changing | 1,684 | 1,818 | 1,828 |
| Rejected | 16 | 16 | 6 |
| Black | 53 | 5 | 5 |
| Static nonzero | 108 | 22 | 22 |

The final status of every archive matched the [cumulative results](#paged-copier-firmware) after the adapter and modem changes. The earlier 320-field run missed the [Dokidoki Seishun logo](#dokidoki-seishun). This difference disappears in the extended totals. Output pixels and CPU state can differ even when status agrees.

The five black rows are broadcasts. The six rejected images are five BS-X magazines and a DSP loader. The 22 static rows include working menus, games that need specific input, and a [confirmed ST018 stall](#morita-shougi-2-startup-stall). The [input checks](README.md#reviewed-milestones) exercise specific scenes separately.

## Dokidoki Seishun

Daibakushou Jinsei Gekijou - Dokidoki Seishun (J) has SHA-256 prefix `f3f11e8a0ec83682`. The previous 320-field sweep recorded only black samples. Now 13 of the 20 samples are nonzero, with four changes. At field 160 line 112 has BGMODE $09 and TM $10. Only sprites are enabled. The logo has faded out by field 320. The older build already showed changing pictures through 1,600 fields.

The [Start tape](../start.sgc) stays neutral through field 520, then presses Start for four fields. All three pictures passed headless checkpoint replay. The [catalog](README.md#reviewed-milestones) checks the two tape positions.

| Field | Input | Observed picture | PPM SHA-256 prefix |
| ---: | --- | --- | --- |
| 160 | Tape | Taito logo | `fa5bb7ffb06d7918` |
| 1,950 | None | Title screen with Game Start selected | `9b3a5c1debb474b2` |
| 1,950 | Tape | Green background, map, bearded guide and dialogue | `e2aa05fb0b0e955a` |

## Morita Shougi 2 startup stall

**Resolved with [ST018 firmware](../st018/README.md).** With the ARM running, 16 samples were nonzero and 15 changed through field 320. Controller polls reached 268. Without firmware the catalog still records one static picture. Counting the firmware run in place of this row gives **1,829 changing, 6 rejected, 0 CPU stops, 5 black and 21 static**. This updates one result from the full rerun. The players now report missing firmware before starting the console.

The following trace uses the pre-ST018 player at `775e3f9`.

Hayazashi Nidan Morita Shougi 2 (J) has SHA-256 prefix `40cec32f4c1b5a25`. It shows TRANSMIT WAIT at field 320. At field 1,600 with the Start tape the PPM is identical (`0086c567dc4026ed`). Both runs report zero controller polls. The last 128 instructions alternate between $00:EFE3 and $00:EFE6. The CPU reads $3804 and branches back while bit 7 is clear.

```sh
7zz x -so "$HOME/Games/SNES/Hayazashi Nidan Morita Shougi 2.7z" >build/morita.sfc
build/engine/omega-program 320 --trace <build/morita.sfc >build/wait.ppm 2>build/wait.log
build/engine/omega-program 1600 --trace tests/snes/start.sgc <build/morita.sfc >build/start.ppm 2>build/start.log
cmp build/wait.ppm build/start.ppm
```

In `891492c` the [cartridge bus](../../../consoles/snes/core/bus/memory.omg) has no ST018 device. The [unmapped read](../../../consoles/snes/core/bus/io.omg) returns $38 from the preceding address fetch. In the [ares port model](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/armdsp/io.cpp), $3804 reads [bridge flags](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/armdsp/armdsp.hpp) including the ready bit. The game also sends bytes through $3802 and waits for bit 0 before reading $3800. Asserting ready alone would leave the next transaction unresolved. The local archive contains a 512 KiB game image without separate ARM program or data ROMs.

## Matched archives

I ran the [neutral procedure](../../../docs/snes/VERIFICATION.md#procedure-and-historical-baseline) with `24a187d`. All 1,861 archive paths and selected members matched the sweep at `877b1e7`. I reran all black and static rows through field 1,600, then replaced seven Sufami Turbo and three data pack rows with their companion runs.

| Observation | 320 fields | After longer runs | With ten companions | With new archive preferences |
| --- | ---: | ---: | ---: | ---: |
| Changing | 1,678 | 1,810 | 1,820 | 1,822 |
| Rejected | 19 | 19 | 9 | 9 |
| CPU stopped | 1 | 1 | 1 | 1 |
| Black | 58 | 10 | 10 | 8 |
| Static nonzero | 105 | 21 | 21 | 21 |
| Total | 1,861 | 1,861 | 1,861 | 1,861 |

With identical members, five previous black screens changed by field 320. They were [BS-X BIOS](../../../docs/snes/VERIFICATION.md#bs-x-base-cartridge), [Gamars Puzzle](../../../docs/snes/VERIFICATION.md#gamars-puzzle), [Itoi Shigesato no Bass Tsuri No.1](../../../docs/snes/VERIFICATION.md#itoi-shigesato-no-bass-tsuri-no1), [SD Gundam GX](../../../docs/snes/VERIFICATION.md#sd-gundam-gx) and [Top Gear 3000](../../../docs/snes/VERIFICATION.md#top-gear-3000). No other status changed. X-Band Modem BIOS still stopped the CPU. No archive reads failed.

## Cartridge and pack selection

The [picker](../../../apps/snes/host/archive.omg) previously broke a tie by taking the first listed file. That could load a broadcast from an archive containing a standalone game. Among ordinary releases it now prefers a filename beginning with `BS ` for a pack, and a filename without that prefix for the main cartridge. The catalog uses the pack preference when a companion is supplied. Explicit member selection still takes precedence.

I checked all 1,861 selections with the revised picker. I replayed the 58 previously selected `BS ` archives through field 320 and kept the existing measurements for unchanged members. Twenty-one defaults changed. Nineteen new choices produced changing pictures through 320 fields. Spriggan Powered and Zoo-tto Mahjong! needed the longer run. Only Dragon Quest I & II and Fire Emblem changed final status. In both cases the retail image replaced a black broadcast. The broadcasts still return to the [BS-X house menu](../../../docs/snes/VERIFICATION.md#bs-x-memory-packs).

Selecting each of the 21 old members explicitly reproduced its entire 320-field row. With BS-X BIOS as companion, the picker selected all 21 broadcasts again in short selection checks. Desktop smoke runs confirmed both choices for Dragon Quest and Fire Emblem and an explicit override to Fire Emblem V1.1.

## XBAND rerun

With [XBAND hardware](../../../consoles/snes/core/cartridge/xband/README.md) enabled, the US BIOS completed 320 fields with a black picture, then produced 80 nonzero samples and 33 changes through field 1,600. Replacing just this row in the last column gives **1,823 changing, 9 rejected, 0 CPU stops, 8 black and 21 static**. The other 1,860 rows retain their earlier measurements.

## Adapter menus

The [standalone adapter decoder](../../../consoles/snes/hardware/README.md#standalone-adapter-ram) changes two more default rows. Pro Action Replay Mk2 and X-Terminator 2 were black through 1,600 fields. Both now produce two changes by field 320, with the same final pictures at 1,600. Updating these two rows after XBAND gives **1,825 changing, 9 rejected, 0 CPU stops, 6 black and 21 static**.

Without adapter RAM, the Mk2 firmware could never advance the pointer at direct page $6100 during initialization. X-Terminator 2 used $2DFF for the stack and returned to an invalid address. The [tape](../cartridge/adapter.sgc) holds Down for four fields starting at field 521. Each menu moved its cursor from the first item to the second. Checkpoint replay passed both with and without input through field 575.

| Firmware | Neutral at 575 | Down at 575 |
| --- | --- | --- |
| Pro Action Replay | `742a10524593f0cf` | `7d3709e7f6e4f997` |
| Pro Action Replay Mk2 V1.0 | `a754b668eabe2b36` | `218a2d081885614c` |
| X-Terminator 2 Sauke | `bb8ef97975ee12c2` | `28395054cb2af4b6` |

## FC-301 startup

The [FC-301 controller and BIOS selector](../../../consoles/snes/core/cartridge/adapter/README.md) let the default V6 firmware leave its RAM test. A neutral run produced five changes by field 320 and 43 by field 1,600. Updating this row gives **1,826 changing, 9 rejected, 0 CPU stops, 5 black and 21 static**. This cumulative result keeps earlier measurements for other rows. The five remaining black rows are broadcast packs, including Radical Dreamers which has a separate [BS-X launch tape](README.md#reviewed-milestones).

## Multicart menus

The six Super N-in-1 archives wait for a selection in the neutral run. All six 1,600-field rows matched the earlier sweep byte for byte, so the count stays at 1,826 changing. In `e608f6f` the Super 6-in-1 menu issued a bank write from work RAM, but the CPU kept reading the first game at $80:FFC0. Selecting either Super Mario World or Puzzle Bobble showed the Mega Man X startup terminal at field 1,500. With the [cartridge latch](../../../consoles/snes/core/cartridge/multicart/README.md), those same tapes reached their own title screens. The [multicart suite](../multicart/README.md) checks all 45 menu positions, including explicit failures when the selected page lies beyond the file.

## Paged copier firmware

A one-field check of all 1,861 defaults selected the same members as the [revised picker](#cartridge-and-pack-selection). Only the five copier rows below changed status, map mode or type. The longer counts reuse the previous measurements for the other 1,856 rows.

I reran five defaults with `2623ec3`. Super Wild Card DX2 and Super Disk Interceptor were rejected before. They recorded 7 and 11 changes through field 320, then 87 and 42 through field 1,600. UFO Super Drive PRO 3 went from rejected to static. Super Magicom and Supercom Pro 2 stayed static. All three static menus moved the cursor on the [Down tape](../cartridge/adapter.sgc). See [paired pictures and controls](../../../consoles/snes/core/cartridge/adapter/README.md#menu-checks) for the input results.

Replacing these five measurements gives **1,828 changing, 6 rejected, 0 CPU stops, 5 black and 22 static**. The remaining standalone rejections are five [magazines that launch with BS-X](../../../docs/snes/VERIFICATION.md#bs-x-memory-packs) and Super Air Diver DSP Loader. The local loader is an 8 KiB image containing a nine-byte subroutine ending in RTS followed by zeroes, including the reset vector. It needs a caller.

## Reviewed inputs

The [overscan view](../../../docs/snes/VERIFICATION.md#overscan-timing) changed the Dragon Quest pictures below. All 216 overlapping rows agree with the earlier captures. The [mixed-width renderer](../../../docs/snes/VERIFICATION.md#wide-game-pictures) changed Fune Tarou to 512 samples per line. The neutral sweep counts above predate both changes.

All five [catalog commands](README.md#reviewed-milestones) matched the independently repacked headless pictures and passed headless checkpoint replay. Hashes below are SHA-256 prefixes. Start with empty cartridge RAM.

| Selected member | Image | Tape | Field | Picture | PPM |
| --- | --- | --- | ---: | --- | --- |
| Fune Tarou (J) | `e31b7f0de372e254` | [fune](fune.sgc) | 1,600 | Boat on the water and greeting | `3b77640133786be2` |
| Super Full Metal (Beta) | `6b01da96bbd6da76` | [metal](metal.sgc) | 2,090 | Spacecraft interior with Earth visible | `a5038bc9c3957d3b` |
| Dragon Quest I & II (J) | `b698dd6e1db1a3fb` | [dragon1](dragon1.sgc) | 2,450 | Blue Dragon Quest logo | `63cbae4ef68035df` |
| Dragon Quest I & II (J) | `b698dd6e1db1a3fb` | [dragon2](dragon2.sgc) | 2,450 | Red Dragon Quest II logo and shield | `e3e052bab9a77d3a` |
| Fire Emblem - Monshou no Nazo (J) (V1.0) | `23e45b26dc5a73d8` | [emblem](emblem.sgc) | 2,070 | Map and three unused save slots | `1912aed68820a75c` |

The two Dragon Quest tapes press A on the same field. The second adds five fields of Down. Fune Tarou and Super Full Metal both stayed static in the neutral sweep. Omitting the last A press in Fune Tarou left the name かい on the entry screen. Stopping the Super Full Metal tape after its first 12 lines left the map selector visible. Both controls replayed deterministically and failed their respective picture checks with row 8 and exit status 3.

Another static result, Laser Birdie, displays a warning that requests a dedicated controller in port one and a sensor mat in port two. Standard pad input leaves it there. Those peripherals remain unimplemented.
