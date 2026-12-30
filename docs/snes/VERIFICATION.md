# Verification

Use the [build instructions](README.md) from this directory. The recorded runs used Omega 0.1.0 at dc282c6287ff8af8d0134a5f4968e47f014ea282 on macOS ARM64. Evidence here ranges from individual bus transactions to visual inspection. No hardware capture has established whole-system equivalence.

## Package checks

```sh
omega --check build.omg
omega build --compare-tests ../Silicon/processors/arm/build.omg
omega build --compare-tests ../Silicon/processors/upd96050/build.omg
omega build --compare-tests ../Silicon/processors/hg51b/build.omg
omega build --compare-tests ../Silicon/processors/wdc65816/build.omg
omega build --compare-tests ../Silicon/processors/spc700/build.omg
omega build --compare-tests ../Silicon/processors/gsu/build.omg
omega build --compare-tests consoles/snes/hardware/build.omg
omega build --compare-tests consoles/snes/core/build.omg
omega build --compare-tests consoles/snes/lab/build.omg
omega build --compare-tests apps/snes/host/build.omg
omega build --compare-tests apps/snes/desktop/build.omg
omega build --compare-tests tests/snes/catalog/build.omg
```

All twenty-two workspace members checked. The 216 tests passed on Psi and native execution. They include reset and banking, DMA across a field boundary, NMI, manual and automatic pad reads, IPL port transfer, arithmetic, beam latching, APU clock phase, OAM writes, window logic and mosaic, cable faults, movie parsing, checkpoint restoration and archive ranking. Ten [SA-1 tests](../../consoles/snes/core/chips/sa1/tests.omg) cover inter-CPU signals, sequential and redirected ROM fetches, bus handoffs, I-RAM waits during refresh, protected memory, packed pixels, arithmetic, timer latching, bit reads, concurrent DMA and planar conversion. A [checkpoint test](../../consoles/snes/lab/tests.omg) restores a prefetched instruction and two in-flight DMA transfers, then verifies the resumed clock, memory, interrupt flag and pad input. Two [desktop tests](../../apps/snes/desktop/controls.omg) feed synthetic key events to the player’s input handler. They cover F10 while paused, single stepping, key repeat, takeover and the A button. Agreement checks two execution paths of the same source.

The [console DMA test](../../consoles/snes/core/bus/dma/tests.omg) also exercises the [documented three-byte transfer](https://wiki.superfamicom.org/timing#dma). A NOP fetched before the pause must still execute if memory changes during the pause. With an eight-clock alignment wait and a six-clock CPU idle cycle, the pause lasts 54 master clocks. The field-boundary test checks that line-zero HDMA initialization can intervene between bytes.

### Mid-frame HDMA

The [channel tests](../../consoles/snes/core/bus/dma/tests.omg) exercise the two [Fullsnes mid-frame starts](https://patrickjohnston.org/ASM/ROM%20data/snestek.htm) with the same direct table. With no channel enabled at setup, the first blank consumes a count. With another channel enabled at setup, the late channel initially consumes data. The second case is provisional. The hardware notes leave the exact priming condition open. Additional tests exercise an indirect table, disabling and resuming a channel, a terminal zero, a live repeat-bit change and a [same-channel collision with general DMA](https://wiki.superfamicom.org/registers#hdmaen-hdma-enable). These are synthetic register sequences. The controller still services HDMA at CPU instruction or DMA byte boundaries.

#### Itoi Shigesato no Bass Tsuri No.1

The Japanese image has SHA-256 `4dfba33201de6b5dec952d0f327aeb44ed784c025a72c982356dd41b52efc219`. In `03653ae` both layer masks stayed zero on line 112 at field 900. The game programs channel 2 for indirect writes to $212C, waits for the beam at $00:84DB, sets $432A to one and loads $4328 with $E5B6 before enabling HDMA. The [controller](../../consoles/snes/core/bus/dma/hdma.omg) previously skipped channels absent at line zero. Tracking table termination independently from $420C allows the channel to start with those live registers. The same sample now shows HDMA $04 and TM $15.

```sh
mkdir -p build/bass
7zz x -so "$HOME/Games/SNES/Itoi Shigesato no Bass Tsuri No.1.7z" 'Itoi Shigesato no Bass Tsuri No.1 (J).smc' > build/bass/itoi.sfc
build/engine/omega-program 900 --trace < build/bass/itoi.sfc > build/bass/title.ppm
build/engine/omega-program 1150 --verify tests/snes/sa1/start.sgc < build/bass/itoi.sfc > build/bass/lake.ppm
build/engine/omega-program 1650 --verify tests/snes/sa1/free.sgc < build/bass/itoi.sfc > build/bass/calendar.ppm
```

| Input | Field | Observed picture | PPM SHA-256 prefix |
| --- | ---: | --- | --- |
| None | 900 | Title and menu with START highlighted | `959b6ea225fb11c3` |
| [A](../../tests/snes/sa1/start.sgc) | 1,150 | Lake, angler, date and weather | `dae56a4df86f0555` |
| [Down then A](../../tests/snes/sa1/free.sgc) | 1,650 | Free Fishing calendar and weather controls | `b49701788701a088` |

Both tapes passed checkpoint replay. The desktop smoke run opened the archive and accepted all samples in the dummy stereo queue. Catalog status changed from 5 to 0 by field 320 and stayed 0 through 1,600. The [SA-1 timing diagnostic](#sa-1-hardware-comparison) produced byte-identical reports before and after this change, including the nine outliers.

## NMI sampling cartridge

The [diagnostic generator](../../tests/snes/nmi/main.omg) produces a standalone 32 KiB LoROM with no commercial game data. Its only dependencies are Omega and the system package. Run the image from reset. The result stays on screen.

```sh
omega build --offline --build-dir build/nmi tests/snes/nmi/build.omg
build/nmi/omega-program > build/nmi.sfc
build/engine/omega-program 4 --verify < build/nmi.sfc > build/nmi.ppm
shasum -a 256 build/nmi.sfc build/nmi.ppm
```

With NMI disabled, the program acknowledges the previous edge and waits for vertical blank using HVBJOY. It then enables NMI through a write to $4200 followed by two increments of a counter. The handler copies the counter into a separate byte and reads $4210. The main program uses that byte to select the background color.

| Screen | Counter seen by handler |
| --- | --- |
| Red | 0, immediate entry |
| Green | 1, one more instruction completed |
| Blue | 2, both increments completed |
| Magenta | No handler result captured |

The [documented interrupt sampling point](https://wiki.superfamicom.org/timing#interrupts) predicts green because the write occurs after the CPU checks for an edge on the last bus cycle. The previous build showed red. The [console bus](../../consoles/snes/core/console.omg) now retains the edge until the CPU samples it, and the same ROM shows green. ROM SHA-256 is `d9fbde2e85804750d0621fcd8587fcd703215050a2fed9e1fcadd2f5688f5e66`. The green PPM SHA-256 is `49996470e856c1ca1ecaa2707bd59999f6a0bf75e853c6ca29fac4a001b9c857`. Physical-console confirmation is outstanding. This experiment isolates a software-triggered edge. It does not establish the exact vertical blank phase or IRQ behavior.

Jaki Crush (J) exposed this bug after the sound scheduling change. Its enable routine writes $4200 and then saves the enable byte at $03F0. An immediate handler restored the old byte, disabling further NMIs. The CPU waited forever at $80:914A for another increment of $34. With the sampling delay the game reaches a visible pinball table at field 1,600, and checkpoint replay agrees.

## SA-1 hardware comparison

Use [SnesSpeedTest v5.1](https://github.com/VitorVilela7/SnesSpeedTest/tree/747003bbdc24b2bb90b02d983825db0706b096de) and the [four hardware captures](https://github.com/VitorVilela7/SnesSpeedTest/tree/747003bbdc24b2bb90b02d983825db0706b096de/img/hardware/v51-1L8B-10) for the 1L8B-10 board. The diagnostic image SHA-256 is `21c24e4b0ec2cb32eeba25c5311aa39bd3228fc1327d2719c0b88671884c2541`.

```sh
mkdir -p build/sa1
git clone --branch multest https://github.com/VitorVilela7/SnesSpeedTest.git build/sa1/multest
git -C build/sa1/multest checkout --detach 747003bbdc24b2bb90b02d983825db0706b096de
omega build --offline --build-dir build/meter tests/snes/sa1/build.omg
build/meter/omega-program < build/sa1/multest/speed_test_v51.sfc > build/sa1/timing.txt
```

The [runner](../../tests/snes/sa1/main.omg) powers on the unmodified 64 KiB diagnostic. It reads the displayed digits from VRAM after 120 fields, then holds Right for eight fields and releases for 136 per subsequent page. It checks the page number each time. The [reference table](../../tests/snes/sa1/reference.omg) records 75 numeric readings in 10 Hz units. Five nonnumeric slots are skipped. Status 2 indicates the wrong input size, a stop or an unexpected page. Status 1 means at least one reading exceeded a provisional 1% relative error threshold. The threshold is a debugging aid. Exact clock and bus traces are still needed.

**Current result is status 0.** All 75 measurements are within 1% and 28 match to displayed precision. The largest relative error is 0.712% on page 4, rows 4 and 6 (ROM to I-RAM DMA). The report SHA-256 is `2cb760d883f5526d029b637a4b2ab67c977c09721214d4e64ba848ec057a28d0`. The table tracks the nine readings that exceeded 1% in `5614537`.

| Page and rows | Operation | Hardware MHz | Model MHz |
| --- | --- | ---: | ---: |
| 1 row 7 and 2 rows 7, 9, 11 | Both CPUs using I-RAM | 3.72218–3.72308 | 3.70235–3.70592 |
| 2 rows 17 and 18 | Console DMA and cartridge CPU using I-RAM | 5.50620 | 5.48366–5.49448 |
| 3 row 17 | RTL with shared ROM | 8.61093 | 8.59266 |
| 3 row 19 | RTI with console executing in WRAM | 15.58648 | 15.58648 |
| 3 row 20 | RTI with shared ROM | 7.32808 | 7.32627 |

These are values computed by the diagnostic. The [RTI loop](https://github.com/VitorVilela7/SnesSpeedTest/blob/747003bbdc24b2bb90b02d983825db0706b096de/speed_test.asm#L1481-L1498) pushes and restores flags. Its two increments using ADC add a total of three when carry enters set, two when clear. The preceding measurement can change that flag. In a diagnostic trace, row 19 entered with carry set on fields 303, 345 and 387. Row 20 entered with it clear on fields 305, 347 and 389. The [hardware video](https://github.com/VitorVilela7/SnesSpeedTest/blob/747003bbdc24b2bb90b02d983825db0706b096de/img/hardware/v51-1L8B-10/video.mkv) shows row 19 varying between 15.58648 and 15.58918 around 13–18 seconds.

Keeping shared ROM grants on eight-clock boundaries corrected the RTL loop. A first version still lost carry on the second pass of row 19. Tracing the interrupt handler showed that polling I-RAM also charged the preceding WRAM fetches for contention. Synchronizing when the console CPU changes devices reduced setup from 50 to 34 master clocks for that loop. The [bus tests](../../consoles/snes/core/chips/sa1/tests.omg) cover both cases. See [the chip guide](../../consoles/snes/core/chips/sa1/README.md) for limits of the scheduler.

In `5614537` all six shared I-RAM measurements fell short. The console held I-RAM busy throughout DRAM refresh. Sampling the [refresh pulses](../../consoles/snes/core/chips/sa1/README.md) reduced the largest error among these six rows from over 3.5% to below 0.56%. The bus test checks reads, writes, retries, the end of the fifth pulse, console DMA and an unaffected BW-RAM wait.

Between `5614537` and `77856f1`, only Panic Bomber W changed its sampled picture hash among the 35 selections below. Both builds showed the sunset at field 320 and produced the same tutorial picture at field 1,600 (PPM SHA-256 prefix `4bf4cea46201a0f2`). Both Kirby tapes passed checkpoint replay and retained their field 3,280 pictures.

Both CPU bus tests failed on `77856f1` and passed on both engines after the fix. All 35 runs still produced changing samples. Four final hashes differed from `77856f1`. Panic Bomber W still showed the sunset and the three G Next selections still showed the animated title. Both Kirby and both Itoi tapes passed checkpoint replay. The Free Fishing calendar changed by 264 RGB bytes from `d824fb41a26e1626`, with the same day and weather selected.

DMA still uses the existing setup timing. In a separate experiment, treating the entire 18-clock HDMA setup as idle and synchronizing on DMA bus changes put page 1 row 9 at 8.64152 MHz against 8.55048 MHz. The current model gives 8.58383 MHz. More evidence is needed for the setup, handoff and release phases.

### SA-1 shared RAM

In `57e1078`, Kirby's Dream Land 3 (U) reached a loop at $C1:0910 waiting for the word at $40:0014. At field 900 the screen was white, only objects were enabled and the first three OAM entries were offscreen. The game set SWEN to $80, CWEN to $00 and BWPA to $02. The emulator rejected cartridge CPU stores to the first KiB even though the console had enabled writes. The [mapper](../../consoles/snes/core/chips/sa1/map.omg) now combines both enables, consistent with [ares' documentation of the same state](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/sa1/bwram.cpp).

The [regression test](../../consoles/snes/core/chips/sa1/tests.omg) runs a cartridge CPU program that stores to $40:03FF. The console reads through the $63FF window, then the processors exchange which side enables writes. It also checks register ownership and both sides of the $0400 boundary. Against the preceding mapper this test alone failed in both engines. The [speed diagnostic](#sa-1-hardware-comparison) was unchanged across the two builds. Neither result is a hardware capture of write permissions.

```sh
mkdir -p build/dream
archive="$HOME/Games/SNES/Kirby's Dream Land 3.7z"
7zz x -so "$archive" "Kirby's Dream Land 3 (U).smc" > build/dream/us.sfc
7zz x -so "$archive" 'Hoshi no Kirby 3 (J).smc' > build/dream/jp.sfc
for tape in grass jump; do
  build/engine/omega-program 3280 --verify "tests/snes/sa1/$tape.sgc" < build/dream/us.sfc > "build/dream/$tape.ppm"
done
build/engine/omega-program 3205 tests/snes/sa1/jump.sgc < build/dream/us.sfc > build/dream/midair.ppm
build/engine/omega-program 3280 tests/snes/sa1/jump.sgc < build/dream/jp.sfc > build/dream/jp.ppm
cmp build/dream/jump.ppm build/dream/jp.ppm
```

Both US runs passed checkpoint replay. The US and Japanese images have SHA-256 prefixes `b50bf9d95485e8ae` and `0c637df08d73e13e`. With the same input, the Japanese single pass at field 3,280 produced a byte-identical picture in 11.13 seconds of wall time on Apple silicon.

| US input | Field | Observed picture | PPM SHA-256 prefix |
| --- | ---: | --- | --- |
| None | 900 | Opening comic panels | `10519dfe757c57f6` |
| [Grass](../../tests/snes/sa1/grass.sgc) | 3,280 | Stationary at the first stage entrance | `38a1daefa6fbe890` |
| [Jump](../../tests/snes/sa1/jump.sgc) | 3,205 | Airborne above the path | `d17766fe5763a048` |
| Jump | 3,280 | Scrolled to the first enemy | `a9cd056b5d457d27` |

Rerunning the same 35 mode-$23 SA-1 selections before and after the change altered only the US Kirby row. The comparison included 33 runs of 320 fields and two of 1,600 fields, including the G Next expansion with its base. All returned changing pictures. The old Kirby row also reported changes despite subsequently getting stuck.

## Overscan timing

The [board tests](../../consoles/snes/core/tests/tests.omg) set SETINI bit 2 on line 224. They check the absence of an interrupt or pad request at 225, the last HDMA request and pixel on 239, then VBlank, NMI and automatic pad scheduling on 240. Clearing overscan during the extra lines shortens the display. Re-enabling it during VBlank leaves the field height and acknowledged NMI alone.

The US SNES Test Program (SHA-256 prefix `f732685db2bfc93e`) polls RDNMI, latches the beam through $2137 and checks OPVCT for $F0 and $E1 with overscan on and off. The routine at $00:951E left WRAM $70 at zero on `8269d5a`. With [overscan timing](../../consoles/snes/core/video/raster/README.md#overscan) it stored $FF. At this point the overall electronics test still failed the object checks.

I compared the old and new 224-row captures of both [Dragon Quest titles](../../tests/snes/catalog/SWEEP.md#reviewed-inputs) at field 2,450, [Tom & Jerry](../../tests/snes/multicart/README.md) at 1,500 and [two-player Baseball](#bs-x-baseball) at 6,800. In all four cases the first 216 rows now match the old last 216 rows byte for byte. The 239-row field shifts the monitor view up by eight. The altered VBlank timing also changes the outcome of the one-player Baseball tape.

## Object limits and electronics test

The [service tape](../../tests/snes/raster/electronics.sgc) presses Start for five fields after 120 neutral fields. At field 630 the US test program above displayed FAILED ELECTRONICS TEST in both `8269d5a` and `6c13908`. Overscan corrected WRAM $70, but $73 was still zero. The cartridge checks bits 6–7 of STAT77 after lines containing 32 and 33 small objects, then 17 and 18 wide objects. The old renderer stopped at object 32 and reported neither overflow. With the [two fetch limits](../../consoles/snes/core/video/raster/README.md#object-pipeline), $73 became $FF and the program displayed PASSED ELECTRONICS TEST. Pressing Select after field 630 returned to the menu. The diagnostic never reads a result supplied by the host.

```sh
7zz x -so "$HOME/Games/SNES/SNES Test Program.7z" 'SNES Test Program (U).smc' | build/engine/omega-program 630 --verify tests/snes/raster/electronics.sgc >build/electronics.ppm
shasum -a 256 build/electronics.ppm
```

Checkpoint replay passed. PPM SHA-256 changed from `5920b7ae2ba6b27a` to `0fdb46b1778ebf77` (prefixes). The desktop smoke run covered only the first 180 fields. The [Fabrica monitor bench](../../consoles/snes/hardware/README.md#optional-fabrica-comparison) reproduced the same ramp and NMI boot images after both changes.

### Independent object picture

Use the checkout, assembler, memory macro fix and font from the [SETINI instructions](#setini-diagnostic) below. [Marcus Rowe's object dropout test v3](https://github.com/undisbeliever/snes-test-roms/blob/ac6ef8006809c0ff5dabc8ff137a4623967697fe/src/hardware-tests/snes/object-dropout-test.asm) uses palette indices 0, 1 and 2. Preserve the index values even though the last two palette entries have the same RGB. Each tile stores two low planes followed by two zero planes.

```sh
(
  cd build/setini
  mkdir -p gen/obj-tests
  ffmpeg -v error -i resources/obj-tests/snes/hex8-4bpp-tiles.png -pix_fmt pal8 -f rawvideo - | head -c 16384 >pal
  ffmpeg -v error -f rawvideo -pix_fmt gray -s 128x128 -i pal -filter_complex "untile=16x16,split[a][b];[a]lut=y='bitand(val,1)*255'[lo];[b]lut=y='bitand(val,2)*127'[hi];[lo][hi]hstack,pad=16:16:0:0:black,format=monob" -f rawvideo - >gen/obj-tests/snes/hex8-4bpp-tiles.tiles
  bass-untech/bass/out/bass-untech -strict -o ../drop.sfc src/hardware-tests/snes/object-dropout-test.asm
)
build/engine/omega-program 66 --verify <build/drop.sfc >build/drop.ppm
tail -c 172032 build/drop.ppm | 7zz h -scrcCRC32 -si
```

The test image had SHA-256 prefix `c0fb8f54f703e573`. The former renderer showed complete rows through the middle of the ordinary and flipped patterns. Its RGB888 CRC32 was `54F4D18C`. The corrected rows lose tiles on the left, including in the bottom test where objects at X = −256 consume slots. The new CRC32 `E9AFDDE6` matches the [NESER reference checked against Mesen2 at frame 66](https://github.com/rmstdope/neser/blob/329bfcd7d0659858d9a1b700cbe527aaa4389d9a/src/snes/integration_tests/undisbeliever_ppu_obj_tests.rs). This is an emulator cross-check. Independent console captures are still needed.

## Offset per tile

With [NovaSquirrel's Mode 2 explorer](https://code.novasquirrel.com/Maffi/EmulatorTestROMs/src/commit/c875e26624d71e63a435c517c2f8a481ef22658d/SNES/opt-big-map.sfc) (image SHA-256 prefix `439e0ee236baeac6`), the checkerboard had a straight top edge in `5c0935e`. The [offset table](../../consoles/snes/core/video/raster/README.md#offset-per-tile) produces the programmed staircase. Running `build/engine/omega-program 60 --verify` with this image on stdin changed the PPM prefix from `1120abe1fda3b59a` to `a4ed8e3fb1ea4962`.

The [scroll tests](../../consoles/snes/core/video/raster/scroll_tests.omg) exercise all four map pages, layer selection, 16-pixel BG3 tiles and a Mode 4 scanline with three pixels of fine scroll. The first five pixels take the normal scroll. The two following columns separately change horizontal and vertical position. There is no Mode 4 console comparison yet.

Both games below used US [!] images. The [Start tape](../../tests/snes/gsu/start.sgc) selects the Battletoads opening. Tetris Attack uses neutral input. Line 112 selected Mode 2 at each position. The new pictures passed checkpoint replay. These are regression checks, without field-matched console footage.

| Image and SHA-256 prefix | Field | Picture | Previous PPM | New PPM |
| --- | ---: | --- | --- | --- |
| Battletoads in Battlemaniacs `b0dbd4d7e5689c32` | 620 | Waving logo behind the licensing text | `99b512dc5c27e6cc` | `95048545f13c99fd` |
| Tetris Attack `579bf1a1988d4af0` | 2,500 | Tutorial and control pad | `0935969836a125ba` | `e585954fcb1b00a6` |
| Tetris Attack | 3,500 | Button and block arrangement instructions | `faae692576a1eaf3` | `fa5f1c09a11da164` |

## Mode 6 console comparison

Use the diagnostic and capture in [NovaSquirrel's hardware report](https://github.com/bsnes-emu/bsnes/issues/384). The attached cartridge starts at BG3 X=$0160, Y=$0008. In `5c0935e` only the sprites appeared. With [Mode 6](../../consoles/snes/core/video/raster/README.md#high-resolution) the field shows a two-color staircase with a change of direction. The 512 × 224 PPM has SHA-256 prefix `361069146a87bf59` at field 60. The desktop smoke run presented 180 fields and accepted all audio samples.

The [edge measurement](../../tests/snes/raster/main.omg) takes raw RGB24. It samples the center of each of 32 columns across rows 128–160. A red/green difference above 40 identifies the two checker colors and excludes pale text. The console capture has a manually located 708 × 493 aperture at (72,101). The tool maps row and column centers into that rectangle. It prints the first color transition relative to row 128. A missing edge returns 1 and an invalid input length returns 2.

```sh
mkdir -p build/opt
omega build --offline --build-dir build/edge tests/snes/raster/build.omg
curl -fLsS https://github.com/user-attachments/files/27216301/opt-big-map6.zip -o build/opt/test.zip
unzip -p build/opt/test.zip opt-big-map6.sfc >build/opt/test.sfc
curl -fLsS https://github.com/user-attachments/assets/789254f9-8670-4450-9f13-8666eafb7b68 -o build/opt/console.png
shasum -a 256 build/opt/test.sfc build/opt/console.png
build/engine/omega-program 60 --verify <build/opt/test.sfc >build/opt/field.ppm
ffmpeg -v error -y -i build/opt/console.png -pix_fmt rgb24 -f rawvideo build/opt/console.raw
tail -c 344064 build/opt/field.ppm >build/opt/field.raw
build/edge/omega-program <build/opt/console.raw >build/opt/console.txt
build/edge/omega-program <build/opt/field.raw >build/opt/field.txt
cmp build/opt/console.txt build/opt/field.txt
```

Input SHA-256 prefixes were `ffe86d99b7da59f7` for the cartridge and `27acefd3aabf508e` for the capture. Both measurements gave the same 32 values.

```text
32 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 30 29 28 27 26 25 24 23 22 21
```

The [zero-scroll build](https://code.novasquirrel.com/Maffi/EmulatorTestROMs/src/commit/c875e26624d71e63a435c517c2f8a481ef22658d/SNES/opt-big-map6.sfc) (`3b0d50d17a80b198`) gave 32 down to 1. Its comparison failed at the second column. A black field returned 1. This checks edge geometry in one band of a scaled capture. It leaves color values, phase within a dot and the rest of the raster unverified.

### Wide game pictures

The [Secret of Mana tape](../../tests/snes/raster/mana.sgc) uses the US image with SHA-256 prefix `4c15013131351e69`. In `5c0935e` the name screen lost alternate characters (`4072839e261d841d`). Mode 5 now shows the alphabet and three lines of instructions. The [catalog checks](../../tests/snes/catalog/README.md#reviewed-milestones) follow the transition back to ordinary resolution. Headless checkpoint replay passed at all three positions.

| Field | Size | Observation | PPM SHA-256 prefix |
| ---: | --- | --- | --- |
| 1,800 | 512 × 224 | Cursor on A, name empty | `c8d842b0bb77a546` |
| 1,860 | 512 × 224 | Cursor on B, B entered | `36ed901b8cbcbe16` |
| 2,220 | 256 × 224 | First lines of the story | `b2f15f4f141ffdff` |

Substituting A for the B press at field 1,821 moved the cursor but left the name empty (`926add54f953144d`). Two unpaced 1,850-field runs with the [Start tape](../../tests/snes/gsu/start.sgc) took 6.19 and 5.22 seconds elapsed (5.26 and 4.99 seconds user CPU). The older build took 4.54 and 3.91 seconds (3.68 and 3.56 CPU). The new renderer computes both samples on wide lines. Host load varied. These measurements exclude desktop pacing and verification.

Of 68 previously checked positions, [Fune Tarou](../../tests/snes/catalog/SWEEP.md#reviewed-inputs) alone changed. At field 1,600, BGMODE was $01 on line 112, then $35 on line 207. Both the boat and dialogue remain visible. The PPM changed from `d2675e3acf7c5b87` to `3b77640133786be2`. Omitting the final A press still failed the picture check with exit 3.

## Mode 1 priority

The [BG3 test](../../consoles/snes/core/video/raster/tests.omg) places four sprites of increasing priority under the same tile pattern. In `14eae65`, promoting BG3 left the last sprite visible because both pixels had rank 12. The test failed under Psi and native execution. With [distinct ranks](../../consoles/snes/core/video/raster/README.md#mode-1-priority), the promoted tile covers the last sprite on the main screen and in sub-screen color addition. Its transparent neighbor still shows the sprite. This checks the documented ordering with synthetic OAM, VRAM and CGRAM.

I replayed all 68 catalog and multicart positions. Two pictures changed relative to `14eae65`. Comparing the RGB triples in each PPM, 504 pixels changed in the [Radical Dreamers narration](#bs-x-memory-packs) at field 7,900. Strokes previously lost over the illustration are visible again. In the [TwinBee sample](#popn-twinbee-sample), 20 pixels changed around the second player label at field 3,100. The control without the last button hold retained its old picture. Both affected tapes passed checkpoint replay. Their PCM digests stayed `43e83ee5f675a57f` and `a5dd8cb91996b700` respectively. Neither comparison uses a physical console.

## Direct color and Mode 7

The [raster tests](../../consoles/snes/core/video/raster/tests.omg) generate a 256-pixel row with a different eight-bit value in each column. They repeat it for all eight tile palettes in Modes 3 and 4, covering 4,096 outputs including transparent pixels. Separate cases check priority against BG2, switching CGRAM back on, direct color on the sub screen, EXTBG transparency and the two priority levels. These are tests of the specified bit assignments. They use no recorded hardware pixels.

### Game observations

The US Romance of the Three Kingdoms II image (`815bfcf4fd6eb23a`, SHA-256 prefix) selected BG1 in Mode 7 with CGWSEL bit 0 set. Reading every pixel from CGRAM lost the entire opening. With the [direct-color path](../../consoles/snes/core/video/raster/README.md) the Koei logo is visible at field 320 and the historical series caption at 950. The [scenario tape](../../tests/snes/raster/scenario.sgc) presses Down and A after the Start-only branch.

```sh
build/engine/omega-program 1880 --verify tests/snes/start.sgc < "$ROMANCE" > build/list.ppm
build/engine/omega-program 1880 --verify tests/snes/raster/scenario.sgc < "$ROMANCE" > build/map.ppm
```

| Field 1,880 | PPM SHA-256 prefix |
| --- | --- |
| Scenario list, first item selected | `ccd9b753c0ffae60` |
| Province map | `4d42d719d4f8eccd` |

With James Pond 3 – Operation Starfish (E), image prefix `2ec71aca4efc3791`, field 320 changed from black to the US Gold logo (`15b0816a2608b8c8`). The before and after headless summaries including CPU position, clocks and PCM digest were byte-identical.

Winter Extreme Skiing and Snowboarding (U) [!] (image prefix `d99008d2181986dc`) uses the second Mode 7 background. At field 320 enabling that layer filled the formerly solid blue area below the mountains with the snowfield. Its PPM changed from `8be3e3c2703b26b9` to `9b410b84afe939d6` with identical replay summaries.

### SETINI diagnostic

[Marcus Rowe's test](https://github.com/undisbeliever/snes-test-roms/blob/ac6ef8006809c0ff5dabc8ff137a4623967697fe/src/hardware-glitch-tests/snes/setini-early-read-mode7ex.asm) repeatedly enables EXTBG. It displays $81 texels through BG2 alone. The red backdrop indicates a missing layer. Treating bit 7 as color would produce blue. A clean field should be light green.

To reproduce on macOS, build only this test. The local assembler did not recognize two empty presence flags in the shared memory macros. Give them explicit values. The test source is unchanged. FFmpeg packs the crash-handler font. These commands omit the optional checksum postprocessing step.

```sh
git clone https://github.com/undisbeliever/snes-test-roms.git build/setini
(
  cd build/setini
  git checkout --detach ac6ef8006809c0ff5dabc8ff137a4623967697fe
  git submodule update --init bass-untech
  make -C bass-untech/bass
  mkdir -p gen/textbuffer
  ffmpeg -v error -y -i resources/textbuffer/font-1bpp-tiles.png -vf 'format=gray,untile=16x6' -fps_mode passthrough -pix_fmt monow -f rawvideo gen/textbuffer/font-1bpp-tiles.tiles
  sed -i '' -E 's/^(    define __MEMORY__\.(rom|ram)Blocks\.\{[^}]+\})$/\1 = 1 \/\/ Local change for explicit presence flags/' src/_common/memory.inc
  bass-untech/bass/out/bass-untech -strict -o ../extbg.sfc src/hardware-glitch-tests/snes/setini-early-read-mode7ex.asm
)
build/engine/omega-program 16 --verify < build/extbg.sfc > build/extbg.ppm
tail -c 172032 build/extbg.ppm | xxd -p -c 3 | sort | uniq -c
```

The image SHA-256 was `879ab3d992129a5a9302b3e21001e7bff095eb86a6f132e12920f843bcfddff6`. At field 16, all 57,344 pixels changed from `ff0000` to `7bff7b`. The author observed intermittent dots on both one-chip and three-chip consoles. The scanline renderer does not emulate those early register samples. This result checks stable BG2 behavior only.

## Cx4

The [HG51B processor](https://github.com/CathedralOS/Silicon/tree/dba6dcd/processors/hg51b) executes the programs in Mega Man X2 and X3. [Board tests](../../consoles/snes/core/chips/cx4/tests.omg) check the IRQ flag and line separately, cache load timing, DMA, vector interception and shared memory. The [table comparison](../../tests/snes/cx4/README.md#constant-table) matched all 1,024 24-bit words. At field 900, the earlier build had produced a black screen in both US games with a single Start press. The [new tapes](../../tests/snes/cx4/README.md#gameplay-tapes) reach playable opening stages in six releases. All 14 positions passed checkpoint replay. Exact timing and electrical bus behavior still need measurements.

## ST010 and ST011

The [board tests](../../consoles/snes/core/chips/setadsp/tests.omg) cover DSP ROM separation, data and status phases, shared RAM mirrors, clock conversion and power cycling. The [Silicon tests](https://github.com/CathedralOS/Silicon/blob/8220ee0/processors/upd96050/tests.omg) exercise instruction behavior with synthetic vectors. All [seven new replay positions](../../tests/snes/setadsp/README.md) passed alongside the previous 83 catalog checks. The two racing releases reached qualifying and the shogi opponent replied twice. Disabling loop detection preserved the final picture and verification log in the US throttle and shogi runs. No capture from a physical cartridge was used.

## ST018

The [ARM cartridge](../../consoles/snes/core/chips/st018/README.md) passed its startup transactions and reached human versus computer play in Hayazashi Nidan Morita Shougi 2. The [two tapes](../../tests/snes/st018/README.md) follow different pawn advances and include a promotion and recapture. The firmware runs on Silicon's ARM7TDMI in ARM mode. The tests use an independent ARM program for the port round trip, then the actual firmware for replay. This leaves exact ARMv3 instruction timing and the timer signal open.

## SPC7110

The [Omega comparison tool](../../tests/snes/spc7110/main.omg) accepts two input formats. With 256 bytes of target output and a 32 KiB SRAM dump, it follows that path through the byte-mode contexts and checks the predicted symbol and minority interval width before each decision. [Neviksti's experiment](https://forums.nesdev.org/viewtopic.php?start=210&t=4106) measured those values by adjusting the coded input until the output bit changed. Both paths matched through all 2,048 decisions each. Clearing the final measured byte of the second path caused exit 1. This check exercises the model, leaving the input shifter and tile layout to separate tests.

```sh
omega build --offline --build-dir build/spc/compare tests/snes/spc7110/build.omg
(
  set -e
  cd build/spc
  base=https://www.neviksti.com/SPC7110
  for f in inputFFFF0FFF.bin outputFFFF0FFF.bin outputFFFF.bin; do
    curl -fsSL "$base/$f" -o "$f"
  done
  { head -c 128 inputFFFF0FFF.bin; head -c 128 inputFFFF0FFF.bin; cat outputFFFF.bin; } | compare/omega-program
  cat inputFFFF0FFF.bin outputFFFF0FFF.bin | compare/omega-program
)
```

With 65,536 compressed bytes, the tool emits 8,192 bytes in each of the three modes. Compare them with neviksti's [byte](https://www.neviksti.com/SPC7110/DecompTest.c), [two-plane](https://www.neviksti.com/SPC7110/DecompTest1.c) and [four-plane](https://www.neviksti.com/SPC7110/DecompTest2.c) programs. These standalone references share the underlying research. The emulator never loads them. The example runs one random input. The reference programs report mismatches in text, so check the success message.

```sh
(
  set -e
  cd build/spc
  head -c 65536 /dev/urandom > sample.compressed
  compare/omega-program < sample.compressed > sample.raw
  for mode in 0 1 2; do
    suffix=$mode
    if [ "$mode" = 0 ]; then suffix=""; fi
    curl -fsSL "https://www.neviksti.com/SPC7110/DecompTest$suffix.c" -o "test$mode.c"
    clang -O2 "test$mode.c" -o "test$mode"
    dd if=sample.raw of=sample.uncompressed bs=8192 count=1 skip="$mode"
    "./test$mode" sample | grep -F 'Success! No mismatches.'
  done
)
```

The first run exposed reversed plane order. For example, a two-plane row came out $0C $60 in place of $60 $0C. After correcting the spread of color bits, all 198 comparisons matched (64 random inputs, all zeros and all ones, 1,622,016 output bytes). The [package tests](../../consoles/snes/core/chips/spc7110/tests.omg) pin the all-ones results, including the four-plane split and nonunit row strides.

### SPC7110 cartridge checks

The three local releases below display a static prompt with cleared SRAM. A starts the chip check. B on the next boot checks battery retention. Both stages ask for a power cycle. On the third boot the game starts without input. These images still count as static in the neutral library probe.

Set `ROM` to the raw image and use a separate empty directory per run.

```sh
out=$(mktemp -d build/boot.XXXXXX)
build/engine/omega-program 500 --save "$out/game.srm" --verify tests/snes/spc7110/initialize.sgc < "$ROM" > "$out/first.ppm"
build/engine/omega-program 500 --save "$out/game.srm" --verify tests/snes/spc7110/backup.sgc < "$ROM" > "$out/second.ppm"
build/engine/omega-program 1100 --save "$out/game.srm" < "$ROM" > "$out/opening.ppm"
```

All three Mode 1 checks read 65,536 bytes from one decompression stream and 33 bytes from the data port, ran six arithmetic operations and displayed ALL OK. Every Mode 2 check reported S-RAM BACKUP OK. Tengai initially reported RTC BACKUP NG when only SRAM survived a cold start. Saving and loading the clock registers produced RTC BACKUP OK and allowed the third boot. The [player](../../apps/snes/host/saves.omg) keeps the clock in `game.srm.rtc`. The table uses SHA-256 prefixes for the selected image and the final PPM.

| Game | Image | Field 1,100 on third boot | PPM |
| --- | --- | --- | --- |
| Momotarou Dentetsu Happy (J) [!] | `9fc7a66464e71d0f` | Balloons over the water | `06468e1efb71dc4e` |
| Super Power League 4 (J) [!] | `0847c8f8021af9c7` | Title with running players | `f944b9fe8152d43c` |
| Tengai Makyou Zero, Shounen Jump (J) [!] | `69d06a3f3a4f3ba7` | Dragon and title logo | `77f4766ec8b34283` |

### Power-cycle replay

The [cold-start tape](../../tests/snes/spc7110/boot.sgc) presses A for six fields, starts the next boot after field 500, presses B for six fields and starts the third boot after field 1,000. The three-boot runs below used empty backup storage and crossed both power boundaries inside a 64-field replay batch. All three games reproduced the separate launches' final PPM and SRAM byte for byte. The timed cartridge also reproduced the calendar file. Use the same `ROM` and `out` as above.

```sh
build/engine/omega-program 2100 --save "$out/combined.srm" --verify tests/snes/spc7110/boot.sgc < "$ROM" > "$out/combined.ppm"
cmp "$out/combined.ppm" "$out/opening.ppm"
cmp "$out/combined.srm" "$out/game.srm"
if [ -f "$out/game.srm.rtc" ]; then cmp "$out/combined.srm.rtc" "$out/game.srm.rtc"; fi
```

The [power-cycle test](../../consoles/snes/lab/tests.omg) checks volatile memory, the DMA request, CPU stop state, beam field, startup clock, battery memory, RTC tick, sample rate and DAC write position. A separate recorder test checks identical pad masks across power loss, malformed markers and the last available buffer space. This operation is a cold start with retained cartridge storage. The physical reset button and analog effects of a short power interruption remain separate work.

To test the [desktop recorder](../../apps/snes/desktop/timeline.omg), use the [generated NMI diagnostic](#nmi-sampling-cartridge). The following 180-field tape exercises two consecutive cycles on opposite sides of a batch boundary and a third on the last field. The recorded bytes compared equal, the player queued all audio through the dummy device and the final image matched a fresh one-field run.

```sh
printf 'SGC1 32076\n63 0000 0000\npower\n1 0000 0000\npower\n10 0100 8000\n105 0000 0000\npower\n1 1000 0000\n' > build/markers.sgc
SDL_AUDIODRIVER=dummy build/player/omega-program --smoke --record --replay build/markers.sgc build/nmi.sfc > build/markers-copy.sgc
cmp build/markers.sgc build/markers-copy.sgc
build/engine/omega-program 180 --verify build/markers-copy.sgc < build/nmi.sfc > build/markers.ppm
build/engine/omega-program 1 < build/nmi.sfc > build/one.ppm
cmp build/markers.ppm build/one.ppm
```

### First pitch at Tokyo Dome

Set `LEAGUE` to the raw Super Power League 4 image identified above. The [batting tape](../../tests/snes/spc7110/swing.sgc) starts with both cartridge checks, selects a game against the computer and holds A for 36 fields after 4,571 fields have elapsed. Delay just that swing by three fields and compare the same point in the game.

```sh
sed 's/^456 0000 0000$/459 0000 0000/' tests/snes/spc7110/swing.sgc > build/delayed.sgc
build/engine/omega-program 4660 --verify tests/snes/spc7110/swing.sgc < "$LEAGUE" > build/swing.ppm
build/engine/omega-program 4660 --verify build/delayed.sgc < "$LEAGUE" > build/delayed.ppm
shasum -a 256 build/swing.ppm build/delayed.ppm
```

At field 4,660 the original displayed OUT on the field (`87c1f72d9528dd37`). The delayed swing displayed STRIKE at the plate (`987e2bb415eb8cc0`). Each image matched a separate 3,660-field run starting from the checked save. This tests input sensitivity and repeatability through two power cycles. The swing window still needs comparison with a console.

## Dungeon Master

In `a3a5049`, the Japanese 1.0 cartridge gave changing samples through field 320. The US game also showed its title and New Game menu. At field 1,800 on the [entrance tape](../../tests/snes/dsp2/entrance.sgc), the dungeon viewport contained a repeating multicolor pattern (PPM SHA-256 prefix `7303a5f8095fb1cf`). The CPU was reading ordinary ROM where the board should return DSP-2 results. With [DSP-2](../../consoles/snes/core/chips/dsp2/README.md), the same input shows a stone corridor and pointer (`b6a8cbc6783e16f4`). The Japanese catalog row at 320 is unchanged.

The [route tape](../../tests/snes/dsp2/route.sgc) accommodates the different menu timings, waits after one step, then follows the passage and turns to face a wall ring. Movement uses X with the directional controls as described in the [US manual](https://www.retrogames.cz/manualy/SNES/Dungeon_Master_-_Manual_-_SNES.pdf#page=14). All four images passed checkpoint replay at both fields. The first step at 2,700 gave identical pictures across the releases (`adfc9d2657662ae8`), as did the ring at 4,430 (`4e39720d007f73c8`).

| Release | Image SHA-256 prefix | DSP-2 data digest at 4,430 |
| --- | --- | --- |
| US | `2dfc2e037679a62a` | `4a5fc9481a20928a` |
| Europe | `e68eaed4eae2b123` | `14e446618b3bdadc` |
| Japan 1.0 | `5c5e49edd42f3f9d` | `2a8bd48cb94a5b78` |
| Japan 1.1 | `35ff99319ecc7ce1` | `2a8bd48cb94a5b78` |

```sh
mkdir -p build/dm
archive="$HOME/Games/SNES/Dungeon Master.7z"
7zz x -so "$archive" 'Dungeon Master (U).smc' > build/dm/us.sfc
7zz x -so "$archive" 'Dungeon Master (E).smc' > build/dm/eu.sfc
7zz x -so "$archive" 'Dungeon Master (J) (V1.0) [!].smc' > build/dm/jp.sfc
7zz x -so "$archive" 'Dungeon Master (J) (V1.1).smc' > build/dm/jp1.sfc
build/engine/omega-program 1800 --verify tests/snes/dsp2/entrance.sgc < build/dm/us.sfc > build/dm/entrance.ppm
for n in 2700 4430; do
  for revision in us eu jp jp1; do
    build/engine/omega-program "$n" --verify tests/snes/dsp2/route.sgc < "build/dm/$revision.sfc" > "build/dm/$revision-$n.ppm"
    cmp "build/dm/us-$n.ppm" "build/dm/$revision-$n.ppm"
  done
done
omega build --offline --build-dir build/dm/pixels tests/snes/dsp2/build.omg
build/dm/pixels/omega-program
```

The final mask was `a26a` on every release, covering $01, $03, $05, $06, $09, $0D and $0F. All reported zero unexpected transfers. The [checkpoint test](../../consoles/snes/lab/tests.omg) restores a partially consumed mirror reply. The [pixel checker](../../tests/snes/dsp2/main.omg) passed 256 single-bit tiles, all 1,048,576 combinations of two packed bytes and a transparency key, and 256 mirrored single bytes. It tests the specified pixel operations with generated inputs. It does not measure cartridge timing or establish the behavior of the other commands.

A US single pass took 10.15 seconds wall time under concurrent load and reproduced the verified picture and data digest. The desktop smoke check selected the US member and accepted all samples on the dummy output through 180 fields. The Super Mario World control picture at field 900 matched the preceding build. Independent cartridge traces, party selection and later dungeon play remain unverified.

## Top Gear 3000

Before [DSP-4](../../consoles/snes/core/chips/dsp4/README.md), the US game waited at $80:8088 for the first of 257 consecutive $FFFF words from $30:8000. In `7e62c0e` it progressed through the intro and championship menus. A targeted catalog rerun changed from status 5 to 0 by field 320. The final picture at 320 is still black during a transition. The intro text is visible at 900, and the title menu at 3,300 without input.

The [grid tape](../../tests/snes/dsp4/grid.sgc) navigates the menus and stops giving input after field 3,228. The [race tape](../../tests/snes/dsp4/race.sgc) then waits 655 fields and holds X for 1,300 fields. Both US tapes passed checkpoint verification. At field 4,230 a separate single pass matched the verified race picture and DSP-4 digest `9d1703601e3b52a2` in 11.08 seconds wall time on Apple silicon. The desktop smoke run selected the US member and accepted every audio sample through 180 fields with the dummy output driver.

```sh
mkdir -p build/tg
archive="$HOME/Games/SNES/Top Gear 3000.7z"
7zz x -so "$archive" 'Top Gear 3000 (U) [!].smc' > build/tg/us.sfc
7zz x -so "$archive" 'Top Gear 3000 (E) [!].smc' > build/tg/eu.sfc
7zz x -so "$archive" "Planet's Champ TG3000, The (J).smc" > build/tg/jp.sfc
for t in grid race; do
  build/engine/omega-program 4230 --verify "tests/snes/dsp4/$t.sgc" < build/tg/us.sfc > "build/tg/$t.ppm"
done
for region in us eu jp; do
  build/engine/omega-program 4230 tests/snes/dsp4/race.sgc < "build/tg/$region.sfc" > "build/tg/$region-race.ppm"
done
cmp build/tg/race.ppm build/tg/us-race.ppm
```

| Region and tape | Image SHA-256 prefix | Observed at field 4,230 | PPM SHA-256 prefix |
| --- | --- | --- | --- |
| US grid | `6be49983976564f1` | Stationary car on the grid | `d411c5a6acf8ea74` |
| US race | `6be49983976564f1` | Single view, 186 mph | `ece4b9d7501d8487` |
| Europe race | `4d7c81b0bad57a4c` | Single view, 111 mph | `7cc04f5950b4ab6b` |
| Japan race | `7611e662666a33a9` | Split screen, 166 and 178 km/h | `b407b4f08263291a` |

The Japanese menu selected a different mode with the same input. Only the US runs used checkpoint verification. These pictures demonstrate a response to the controller. They do not validate individual scanlines.

### DSP-4 interface

[The Dumper’s US recording](https://www.crazysmart.net.au/dsp/) has 366,566 bytes, SHA-256 `62725647e0cee8b345e90f8889ce6ab420623e9911aa923b4c59af80cd9c8d42`. It provides data and status reads without input events, CPU writes or timing. The [runner](../../tests/snes/dsp4/main.omg) consumes the 1 MiB game, the entire log and an SGC1 tape up to 64 KiB. It compares reads in order after each CPU step and fails on any difference. It stops on a different multiply result, 32 differences, or more than eight reads in a step. It never feeds expected values to the console.

```sh
curl -fsSL https://www.crazysmart.net.au/dsp/logs/topgear3.rar -o build/tg/dump.rar
tar -xOf build/tg/dump.rar topgear3.bin > build/tg/capture
omega build --offline --build-dir build/tg/log tests/snes/dsp4/build.omg
cat build/tg/us.sfc build/tg/capture tests/snes/dsp4/grid.sgc | build/tg/log/omega-program
```

**The last command exits 1.** The first 2,088 bytes agreed. Four $01 vertical scroll bytes were one low starting at $0828. Four $09 object Y bytes were one high starting at $1D5D. At field 3,460, offset $2162, command $00 returned $80 where the capture has $00. The CPU supplied 3 and 128 in this run. Without the hardware writes we cannot establish whether the same operands were used. Nine of the first 8,547 bytes differed. The remainder is unverified.

## DSP-3 interface

The [trace runner](../../tests/snes/dsp3/main.omg) drives the [DSP-3 model](../../consoles/snes/core/chips/dsp3/README.md) directly from [Overload’s recorded GX transactions](https://www.crazysmart.net.au/dsp/). Keep the original CRLF line endings. The extracted file has SHA-256 `0503ff5022c04ddb20a004ae0fe1608db3213d1278061d56e23bc8ee2bca4259`.

```sh
mkdir -p build/gx
curl -fsSL https://www.crazysmart.net.au/dsp/logs/dsp3-intro.rar -o build/gx/intro.rar
tar -xOf build/gx/intro.rar dsp3-intro.txt > build/gx/intro.log
omega build --offline --build-dir build/gx/log tests/snes/dsp3/build.omg
build/gx/log/omega-program < build/gx/intro.log
```

**The last command exits 1.** Of 407,580 accesses the runner applied 105,669 writes, compared 160,960 data bytes and 136,079 ready status bytes, and counted 4,872 busy polls separately. The recording lacks timestamps. The model currently responds immediately.

All 186 mismatches were among the 9,282 movement weights from command $1E. At record 317,193 the log gives $0D and the driver gives $0C. A first outward pass missed some obstacle detours and gave 278 differences. Adding the return pass and limiting finite costs to 30 reduced this to 197. Preserving prior rings across extensions reduced it to 186. The full status comparison at readiness and the 151,678 other data bytes agreed, including all 1,024 words read by $1F. Changing the first recorded result to $F0 flagged row four and increased the error count to 187. Truncating the log at 2,048 bytes also returned 1.

### SD Gundam GX

The unmodified Japanese image has SHA-256 `0cfea1ceee12d8276fedaf08f64e9413dccbd71ab83ae404b10276b893d46f6d`. In `adf2d9e` it waited for the memory-test status at $82:EBF5, with black samples through field 1,600. The cartridge data port had been reading ordinary LoROM. The [board selection](../../consoles/snes/core/chips/dsp3/driver.omg) uses the maker byte and image size to distinguish this cartridge from other mode $30 type $05 boards.

```sh
7zz x -so "$HOME/Games/SNES/SD Gundam GX.7z" 'SD Gundam GX (J) [!].smc' > build/gx/gx.sfc
build/engine/omega-program 900 < build/gx/gx.sfc > build/gx/title.ppm
for t in range move; do
  build/engine/omega-program 3460 --verify "tests/snes/dsp3/$t.sgc" < build/gx/gx.sfc > "build/gx/$t.ppm"
done
build/engine/omega-program 3460 tests/snes/dsp3/move.sgc < build/gx/gx.sfc > build/gx/single.ppm
cmp build/gx/single.ppm build/gx/move.ppm
```

| Input | Field | Visible result | PPM SHA-256 prefix |
| --- | ---: | --- | --- |
| Neutral | 320 | GX emblem | `381b9293f98462a6` |
| Neutral | 900 | Title and rotating flags | `2f1690cc815553ee` |
| [Range](../../tests/snes/dsp3/range.sgc) | 3,460 | Selected unit and movement grid | `3f75b9cecfb70ff2` |
| [Move](../../tests/snes/dsp3/move.sgc) | 3,460 | Unit two columns to the right, range dismissed | `1c6fcd24e5a5d3ee` |

Both tapes passed checkpoint replay. Single-pass movement matched the verified picture and DSP-3 digest in 12.13 seconds of wall time on Apple silicon under concurrent load. The 180-field desktop check opened the same archive and submitted every sample to the dummy device. A [checkpoint test](../../consoles/snes/lab/tests.omg) restores the upper byte of a coefficient read. The headless Super Mario World control at 900 fields and the Super Bases Loaded 2 catalog row at 320 fields were unchanged.

### Reproducing the GX recording in game

The recording includes no controller tape. With neutral input the first 31,938 data bytes agree, then the game continues drawing title objects at $84:9EE9 while the recording starts another compressed stream. Pressing Start after 1,324 fields and taking the default setup extended agreement to 104,076 bytes. The next difference fell in the map stream. Keeping planet 3 and choosing satellite 5 reached 111,830 matching bytes. The recording then requested an origin on the far side of the map while the player cursor waited for input. Selecting COM for both sides reached the same first weight difference as the direct chip test.

The [inferred tape](../../tests/snes/dsp3/intro.sgc) is one way to reproduce those transactions. The [game runner](../../tests/snes/dsp3/game.omg) reads the raw 1 MiB image, the complete text recording, then an optional SGC1 tape up to 64 KiB at 32 kHz. The game supplies all writes. The runner compares data reads and checks the cumulative digest after each host instruction. It leaves the emulated results in place, counts weight differences and stops on any other discrepancy. The direct chip test above covers the ready flags separately.

```sh
cat build/gx/gx.sfc build/gx/intro.log tests/snes/dsp3/intro.sgc | build/gx/log/omega-program --game
build/engine/omega-program 2900 --verify tests/snes/dsp3/intro.sgc < build/gx/gx.sfc > build/gx/intro.ppm
```

**The first command exits 1.** The first 113,516 data bytes matched. After field 2,551 the CPU read $0C at $82:90A4 where the recording contains $0D. The comparison reached all 160,960 data reads after 2,584 fields. It reported 186 weight differences and the same digest as direct chip testing (`30991cefdc0c69e9`). Thus the observed cost differences did not desynchronize the rest of the recorded reads. The second command passed checkpoint replay, with the battle visible and PPM SHA-256 prefix `998666b793540412`. The recording ends before this screen. It cannot establish subsequent AI decisions or exact timing.

## Cartridge DSP-1

The [Omega comparison](../../tests/snes/dsp1/main.omg) binds the Snes9x DSP Team's [fixed-point library](https://www.crazysmart.net.au/dsp/files/dsp1.cpp) only in this optional macOS ARM64 executable. The expected SHA-256 of the source is `9aec56f72f1f7834fdba42ed6c2d2220f84b58650be31c29d64b9899c6fbfc13`. See [credits and module notes](../../consoles/snes/core/chips/dsp1/README.md).

```sh
mkdir -p build/dsp1/compare
curl -fsSL https://www.crazysmart.net.au/dsp/files/dsp1.cpp -o build/dsp1/original.cpp
shasum -a 256 build/dsp1/original.cpp
clang++ -dynamiclib -O2 build/dsp1/original.cpp -o build/dsp1/compare/libdsp1.dylib
omega build --offline --build-dir build/dsp1/compare tests/snes/dsp1/build.omg
build/dsp1/compare/omega-program
```

Result `words=001c0000 errors=00000000`. Each of 65,536 cases uses a different signed word for the angle and reciprocal coefficient. A fixed sequence supplies the other inputs. Each case checks 28 words from trigonometry, reciprocal, projection setup, one raster line, one ground target, vector distance, two rotations, both matrix directions and a scalar product. The runner compares the DSP-1B distance variant. Agreement with the source of the equations checks the translation. It leaves object projection, the port protocol, command latency and physical chip behavior open.

### DSP-1 port trace

The [runner](../../tests/snes/dsp1/trace/main.omg) starts the European Super Mario Kart cartridge from reset with no buttons pressed. Set `KART_PAL` to the raw 524,288-byte image with SHA-256 `1bdf422695a30e704e8abb7743b9c178d1ef2b200515a83cd41daef85e6b99e2`. [Overload's recording](https://www.crazysmart.net.au/dsp/) contains 1,001,538 bytes of DSP port data, SHA-256 `dca2281d70d25dcab42b36db4bc8548a77814a9c882f7d661848f944cda323c9`. Keep both under the ignored build directory.

```sh
mkdir -p build/dsp1/reference
curl -fsSL https://www.crazysmart.net.au/dsp/logs/smkdemo.rar -o build/dsp1/smkdemo.rar
unar -f -o build/dsp1/reference build/dsp1/smkdemo.rar
omega build --offline --build-dir build/dsp1/trace tests/snes/dsp1/trace/build.omg
cat "$KART_PAL" 'build/dsp1/reference/Super Mario Kart (E) [!].bin' | build/dsp1/trace/omega-program
```

At field 12,557 the runner reached the end of the recording. All **742,330 data bytes** matched in order. Replacing the first result byte with 01 failed at offset 2. Removing the last byte also failed. Counts on stdout are hexadecimal.

The recording has no timestamps. The runner compares successful status polls, allowing only bit 7 of the first byte of a two-byte status read to change. Of 259,208 status bytes, 26,508 differed on that bit. The runner separately counted 2,241,266 bytes read while still busy. It rejects an instruction that mixes register types or exceeds the available read history. This comparison leaves chip timing and physical capture conditions open.

The run exposed four differences. Offsets refer to bytes of the original recording.

| First difference | Finding |
| --- | --- |
| `$1EA6C` | A status pair written back over the last raster word could be $8080. Continuing the stream misinterpreted the next command. |
| `$1F24E` | The $0101 distance calculation returned 674 for (-32, 674, 0). The earlier $0100 interpolation gave the recorded 662. The runner selects that chip revision explicitly. |
| `$20398` | Alignment at zero shift still multiplies by $7FFF. Bypassing the multiplier gave a scale of 37 in place of 38. |
| `$9D35E` | A zero projection denominator left the horizontal coordinate at $45A0. Propagating the reciprocal exponent saturated all three outputs to $7FFF. |

The [port tests](../../consoles/snes/core/chips/dsp1/tests.omg) also read both complete coefficient tables through command $1F. Comparing the generated values with the [published tables](https://www.crazysmart.net.au/dsp/dsp1.html) gave zero differences in 2,048 words. A [checkpoint test](../../consoles/snes/lab/tests.omg) restores the DSP between the low and high bytes of a parameter. [Overload's diagnostic](https://www.crazysmart.net.au/dsp/files/dsp1test.zip) displayed DSP1 READY and a zero product for two zero inputs at field 900.

### Super Mario Kart race

Use the US image with SHA-256 `2ada8919688087be60a6a48cace8f877add60c45d2e5d09e2442faa55be62a49` and no save. These runs use the default $0101 chip. Each tape chooses one player, Mario GP, 50cc, Mario and Mushroom Cup.

```sh
build/engine/omega-program 2960 --verify tests/snes/dsp1/grid.sgc < "$KART_US" > build/grid.ppm
build/engine/omega-program 2960 --verify tests/snes/dsp1/race.sgc < "$KART_US" > build/race.ppm
time build/engine/omega-program 2960 tests/snes/dsp1/race.sgc < "$KART_US" > build/single.ppm
cmp build/race.ppm build/single.ppm
```

Both verified runs showed 7.58 seconds on the race clock. The [control](../../tests/snes/dsp1/grid.sgc) stayed on the starting grid in eighth place (PPM SHA-256 prefix `ad6b691354d1cd81`). The [race tape](../../tests/snes/dsp1/race.sgc) held B for 420 fields, reaching the grass on the first bend in sixth (`302cea2d6663437f`). Single-pass playback reproduced the race image in 8.03 seconds of wall time during a concurrent catalog scan. The desktop smoke check opened the same archive member and accepted all queued audio with SDL's dummy driver. Frame pacing and real speaker output remain unmeasured.

### Suzuka 8 Hours

Set `SUZUKA` to the US image with SHA-256 `ed8fa0dd7bb99957304e2de37f7dd79769d6534f9b01e290332b862f8ab43c4e`. Both tapes start A-Course on a 250cc bike. The [control](../../tests/snes/dsp1/bike.sgc) stops at the grid. The [riding tape](../../tests/snes/dsp1/suzuka.sgc) adds A for the final 464 fields. Both verified through field 2,150. The stationary bike and moving bike produced PPM SHA-256 prefixes `66453fb3349d5981` and `661f26dc0a60aafa`.

```sh
build/engine/omega-program 2150 --verify tests/snes/dsp1/bike.sgc < "$SUZUKA" > build/bike.ppm
build/engine/omega-program 2150 --verify tests/snes/dsp1/suzuka.sgc < "$SUZUKA" > build/suzuka.ppm
curl -fsSL https://www.crazysmart.net.au/dsp/logs/suzuka.rar -o build/dsp1/suzuka.rar
unar -f -o build/dsp1/reference build/dsp1/suzuka.rar
cat "$SUZUKA" build/dsp1/reference/suzuka.bin tests/snes/dsp1/suzuka.sgc | build/dsp1/trace/omega-program
```

**The last command exits 1.** [The Dumper's log](https://www.crazysmart.net.au/dsp/) contains 189,640 bytes, SHA-256 `974861805a4b79ed1ec3d37c9a8072ceb90ca92d7dd7c776a6cd8c54a8a3d378`. The recording lacks an input tape. With no buttons the US intro performed 4,096 idle data reads during graphics DMA. Starting a race gave the same initial calculations as the log. The runner selects DSP-1A and accepts a nominal-clock SGC1 tape after the log.

With the control, the first 103,110 data bytes agreed. At offset $1FA3A the game returned $00 and the log contained $57. Pressing A at field 1,686 matched another 48 data bytes. Holding it produced $AE at offset $1FA78 where the log contained $48. The result depends on the throttle input. The rest of the recording remains unverified.

## 5A22 arithmetic

The [register unit](../../consoles/snes/core/bus/arithmetic/driver.omg) shifts one bit per CPU bus cycle. A read samples the partial result before the last edge of its bus cycle. A write arrives after that edge. If it coincides with the last iteration, the registers can change but a new operation cannot start. The [tests](../../consoles/snes/core/bus/arithmetic/tests.omg) exercise the multiply and divide boundaries, 6-, 8- and 12-clock CPU cycles, zero divisors and a refresh pause. The [checkpoint test](../../consoles/snes/lab/tests.omg) branches at the seventh iteration and checks both possible write timings.

[Marcus Rowe's report](https://forums.nesdev.org/viewtopic.php?p=282641) describes zero with seven intervening cycles. A [second console experiment](https://forums.nesdev.org/viewtopic.php?p=282644) also reports the new operands in RDDIV. The [Mesen implementation](https://github.com/SourMesen/Mesen2/blob/master/Core/SNES/AluMulDiv.cpp#L74-L106) models these write effects. The five additional cycles during DRAM refresh follow [ares](https://github.com/ares-emulator/ares/blob/master/ares/sfc/cpu/timing.cpp#L19-L27). Refresh still uses a fixed horizontal position. DMA overlap and mixed multiply/divide writes need hardware measurements.

### WRMPYB diagnostic

Use the prepared [SETINI tree](#setini-diagnostic) to assemble [Rowe's diagnostic](https://github.com/undisbeliever/snes-test-roms/blob/ac6ef8006809c0ff5dabc8ff137a4623967697fe/src/hardware-tests/snes/wrmpyb-in-flight.asm). As with the shared include, give the two presence flags explicit values.

```sh
(
  cd build/setini
  sed -i '' -E 's/^define (USES_IRQ_INTERRUPTS|VBLANK_READS_JOYPAD)$/define \1 = 1 \/\/ Local change for explicit presence flags/' src/hardware-tests/snes/wrmpyb-in-flight.asm
  bass-untech/bass/out/bass-untech -strict -o ../inflight.sfc src/hardware-tests/snes/wrmpyb-in-flight.asm
)
build/engine/omega-program 90 --verify < build/inflight.sfc > build/inflight.ppm
```

ROM SHA-256 was `a42117ceecad1d7576ef99ed5936f3c247b0eecd01c59ab98532ff947d746e54`. The PPM hash was `b1bcc2ca81303df5db85a77724adb8d6856a14d57aee97875bb70eb8868c7105`. With A and B1 both $FF, the diagnostic varies B2 over ten rows. The former immediate calculation returned A × B2 for every gap. The new picture shows the following results.

| Intervening cycles | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RDMPY, hexadecimal | F708 | EF10 | DF20 | BF40 | 7F80 | 0000 | FF × B2 | FF × B2 |

The seven-cycle column agrees with the published hardware observation. The full table records emulator output. We have no independent console capture for all 80 cells.

### Early quotient read

The [library sweep](#library-sweep) retained every status and selected member. Only SD Gundam Gaiden – Knight Gundam Monogatari – Ooinaru Isan (J) V1.0 changed its row. In the opening animation the store at $0D:8DC5 starts a divide by eight. The ADC at $0D:8DCD samples the low quotient byte after eleven iterations when uninterrupted. For 16 ÷ 8 that byte is still zero. The high-byte read comes after completion.

Both builds replayed through fields 320 and 1,200 with identical audio digests and PPU write counts at each comparison. The flying character's position changed. The new PPM SHA-256 prefixes were `3dc37982e46ce7ef` and `10829f31eaf8a60f` for cartridge `9e41736fc1a078e3`. The trajectory still needs comparison with hardware.

Two headless runs of the [Batman jump](../../tests/snes/cartridge/jump.sgc) at 2,318 fields took 7.53 and 4.04 seconds. The [scenario tape](../../tests/snes/raster/scenario.sgc) at 1,880 fields took 2.64 and 2.43 seconds. Both tapes retained their previous PPM and audio digests. Wall time varied under host load. These runs omit desktop display pacing.

## Competing reset vectors

Batman – Revenge of the Joker (U), image SHA-256 `51cc42c58145f3e33b762e8ff36e9a9b7016ca831306d0d5f84830948a1a5967`, has a HiROM checksum and complement at $FFDC. In that mapping reset leads to $00:8011 inside an audio transfer. The CPU keeps polling $2140 without ever writing a PPU register.

The [cartridge parser](../../consoles/snes/core/cartridge/cartridge.omg) now awards additional weight to a plausible startup instruction with native NMI, native IRQ and emulation IRQ targets in populated program ROM. The [synthetic conflict test](../../consoles/snes/core/tests/tests.omg) failed on both engines before the change. One blank handler must leave the checksummed candidate ahead. This is a dump identification heuristic. The bus and CPU see the original bytes, with no filename or title check.

Here the LoROM vectors select $00:8000 for reset, $00:927C for native NMI and $00:929E for both IRQs. Run from cleared memory with the unmodified image.

```sh
build/engine/omega-program 2300 --verify < "$JOKER" > build/title.ppm
build/engine/omega-program 2300 --verify tests/snes/cartridge/password.sgc < "$JOKER" > build/password.ppm
build/engine/omega-program 2318 --verify tests/snes/cartridge/enter.sgc < "$JOKER" > build/still.ppm
build/engine/omega-program 2318 --verify tests/snes/cartridge/jump.sgc < "$JOKER" > build/jump.ppm
```

| Field | Input | Visible result | PPM SHA-256 prefix |
| ---: | --- | --- | --- |
| 2,300 | Neutral | Title and menu | `dc7ad7e9d74930ac` |
| 2,300 | Right, then Start | Password screen | `ea0c37b0b1224653` |
| 2,318 | Start | Standing on the rooftop | `00ed28f0b3f04817` |
| 2,318 | Start, then Right and B | Airborne to the right | `e00c71565b02b38a` |

## Gamars Puzzle

The 1 MiB image has SHA-256 `aea54542e71c550318461f41c3212f4b98ed0632cceca692af0e116193aad98b`. In `97f1452` the catalog stayed black through 1,600 fields. The program copies code to WRAM and sets the long pointer at $9B to $31:6000. At $7E:9DAC it repeatedly copies initialization bytes to this window. The readback never matched because the unrecognized $20 RAM exponent left those addresses on open bus.

The [cartridge decoder](../../consoles/snes/core/cartridge/cartridge.omg) now selects a separate 8 KiB window at $31:6000–7FFF. The program itself writes the data. Among 354 mode $20 type $00 entries in the 1,861-archive scan, only this image matched the LoROM size, RAM field and maker combination. [Board tests](../../consoles/snes/core/tests/tests.omg) cover the boundaries, the conventional LoROM alternative and a copier prefix. The exact capacity, aliases and battery wiring still need verification on hardware.

With the new mapping, the title appears by field 320. The [tape](../../tests/snes/cartridge/gamars.sgc) starts a single-player game, moves the cursor to the center and uses 26 swaps to clear the first stage. Use empty cartridge RAM. To reproduce the control, omit the last three-field Up+A record.

After the [controller timing change](../../consoles/snes/core/bus/controllers/README.md), the shuffle at field 900 changed before the first move. Numbering the solved tiles 0 through 8 in reading order, the board changed from `584 316 270` to `784 620 315`. The 24-swap tape from `0f13559` left the first puzzle unsolved (catalog digest `fdeabeb2878d94d5` at 1,100). The revised tape preserves both original milestone hashes. These observations do not establish which shuffle a console will produce.

```sh
7zz x -so "$HOME/Games/SNES/Gamars Puzzle.7z" 'Gamars Puzzle (Unl).smc' | build/engine/omega-program 1500 --verify tests/snes/cartridge/gamars.sgc >build/gamars.ppm
```

| Field | Input | Picture | PPM SHA-256 prefix |
| ---: | --- | --- | --- |
| 1,100 | Complete | Plush toys assembled, timer stopped at 00:03 | `60f6c24749da0b5f` |
| 1,500 | Complete | Second stage, aerial view | `90d65b752a6bf1d1` |
| 1,500 | Last swap omitted | First stage with two misplaced pieces | `11e0e9a530cb6534` |

All three runs verified. The 8,192-byte save after the clear differed from the neutral title save only at byte zero, which changed from 0 to 1. The desktop smoke run accepted all audio samples.

## Pro Mahjong Kiwame III

For the Japanese release (SHA-256 `e8aece82fd3421529611c3c303221267d28cd46a9580d3f28dce6aba83bc97a4`), a fresh boot shows BACK UP RAM VERSION ERROR and requests a reset. This was the only visible sample during the 1,600-field neutral run. The game wrote an 8 KiB save. Starting again with that file and the [Start tape](../../tests/snes/start.sgc) reached the data selection screen.

The [quiz tape](../../tests/snes/cartridge/kiwame3.sgc) starts with empty RAM, power cycles after 320 fields, selects the second slot, registers a name, chooses quiz mode and submits a discard. The first question produced feedback and a score of zero. At field 4,780 the second hand was visible. Headless checkpoint replay verified with 4,460 fields since power-on, PCM digest `c8907efe0aff4a02` and PPM SHA-256 prefix `b9ad4cbea1b64a82`.

```sh
7zz x -so "$HOME/Games/SNES/Pro Mahjong Kiwame III.7z" 'Pro Mahjong Kiwame III (J).smc' | build/engine/omega-program 4780 --verify tests/snes/cartridge/kiwame3.sgc >build/quiz.ppm
```

## BS-X base cartridge

The Japanese 1 MiB BIOS has SHA-256 `3ce321496edc5d77038de2034eb3fb354d7724afd0bc7fd0319f3eb5d57b984d`. In `ad43421`, its jump to $10:597C landed in an unmapped battery RAM window. The catalog stayed black through 1,600 fields, ending at $80:939B. With the [memory controller](../../consoles/snes/core/cartridge/bsx/README.md), the catalog sees changing video by field 320. The title is visible at 900.

```sh
7zz x -so "$HOME/Games/SNES/BS-X BIOS.7z" 'BS-X BIOS.smc' | build/engine/omega-program 3120 --verify tests/snes/bsx/town.sgc >build/town.ppm
```

The [tape](../../tests/snes/bsx/town.sgc) selects あ on the name screen, chooses the first character, waits through the no-reception message and walks south. With empty RAM, both runs verified through field 3,120 with MCC $0B8C and PCM digest `89924b13ce31f9fa`.

| Input | Final picture | PPM SHA-256 prefix |
| --- | --- | --- |
| Omit the final Down press | Outside the house | `701edae4f5df2cb8` |
| Complete tape | Street by the tower | `c6bf8a6245c81bd9` |

The complete tape with a fresh `--save` wrote 32,768 bytes (SHA-256 prefix `3718d5e6951d216f`). A second power-on with that file and only the first Start press skipped registration and reached the no-reception message by field 1,600. Desktop smoke accepted all audio samples. The Japanese Dungeon Master control gave identical verified headless output and PPM bytes at field 320 before and after the change. This covers offline town access. Broadcast data and physical bus captures remain outstanding.

## BS-X memory packs

Insert a [read-only pack](../../consoles/snes/core/cartridge/bsx/README.md#broadcast-memory-packs) in the BIOS above. The [launch tape](../../tests/snes/bsx/launch.sgc) starts with empty battery RAM, registers the player, turns toward the house and selects the first program. Each row passed checkpoint replay and the final picture was inspected. Hashes are SHA-256 prefixes.

```sh
games="$HOME/Games/SNES"
7zz x -so "$games/BS-X BIOS.7z" 'BS-X BIOS.smc' | build/engine/omega-program 7900 --pack "$games/Radical Dreamers.7z" --pack-member 'BS Radical Dreamers (J).smc' --verify tests/snes/bsx/launch.sgc >build/story.ppm
```

| Pack archive | Image | Field | Picture | PPM |
| --- | --- | ---: | --- | --- |
| Radical Dreamers | `3b3b8ea66eba1b3c` | 7,900 | Opening narration over the journal | `b5c4a3292b9cf116` |
| 3ji no Wide Shou | `853289e88681b53d` | 4,800 | June issue | `556b1ce08b6367c3` |
| Fenek - June Edition | `15547ffcb6395d00` | 4,800 | June 1998 contents | `449352cda3a6a9ca` |
| Kobo Kenshou Magazine | `fc19be1062b1a8a0` | 4,800 | May issue of 3ji no Wide Shou | `f8d2b86db722275c` |
| NP Magazine 107 | `0a5b75df148cfa07` | 4,800 | Nintendo Power Magazine 107 | `1e05d745f823f423` |
| Tora no Maki | `5b9aafeb278ecdd5` | 4,800 | May 17 issue | `7d64ce9435e8e2b8` |

One timed headless run of Radical Dreamers with the raw BIOS, archive pack and verification disabled took 17.01 seconds for 7,900 fields (464 fields/s). That timing predates the Mode 1 priority change. The PPM matched the verified run at the time byte for byte. This includes time spent in the BIOS. Desktop smoke with both archives accepted all audio samples.

Radical Dreamers alone was black and silent at field 6,000 in `ad43421`. With the BIOS, MCC reached $0A6C. The earlier PCM digest at 7,900 was `790fd53f48407c85`. See the [Mode 1 rerun](#mode-1-priority) for the current digest. Omitting the final A press left the program highlighted at 4,800 (`04fc74d296d57eaf`). Running the same full tape with the socket empty displayed BIOS error 08 (`a9d65f7ccd47c37f`). All five magazines previously failed standalone identification. The catalog at field 320 still samples the BIOS logo, so a successful paired catalog row alone cannot verify pack launches.

The local BS Dragon Quest, Fire Emblem, both Marvelous courses, Satella Walker 2 and Tantei Club packs all returned to the house menu by field 4,800 (`8e1b1914d0046b94`). All have $8000 in the [limited-start field](https://wiki.superfamicom.org/bs-x-satellaview-header), indicating no starts left. This is consistent with the BIOS declining to list them. The original headers were retained. No broadcast streams were supplied.

### BS-X Baseball

The 512 KiB `BS Kirby no Omochabako - Baseball (J).smc` (SHA-256 prefix `5653628818c1c4d1`) specifies blocks 4–7. With the launch tape at field 4,800, placing the bytes at zero gave BIOS error 09 (`c7ba0fe1f51cc40f`). [Mapping the allocated blocks](../../consoles/snes/core/cartridge/bsx/README.md#broadcast-memory-packs) reached the toy box (`da475b90852d9c8e`). A full image with an erased lower half and the original data above it gave the same picture byte for byte, PCM digest `d503bb524dfef803` and MCC $3A1A. A full image with the halves reversed still gave error 09. These controls test the interpretation of a short dump using the BIOS. They do not establish the physical layout of other dumps.

The original [swing after 6,948 fields](../../tests/snes/bsx/baseball-out.sgc) used to put a runner on third (`6226da1a92c037ff`). With [overscan timing](#overscan-timing) it records an out. These Homerun Race tapes start from power-on, use controller one and differ only after the final Start press. Each swing holds A for five fields. The pictures at field 7,500 show the following results.

| Tape | Completed fields before A | Result | PPM SHA-256 prefix |
| --- | ---: | --- | --- |
| [Take](../../tests/snes/bsx/baseball-take.sgc) | — | Two balls | `5a9d5675a32b8886` |
| [Out](../../tests/snes/bsx/baseball-out.sgc) | 6,948 | One out | `1a013be725d8d2c9` |
| [Single](../../tests/snes/bsx/baseball-single.sgc) | 6,961 | Runner on first | `f23b48f396b37622` |
| [Double](../../tests/snes/bsx/baseball-double.sgc) | 6,941 | Runner on second | `b6b9ee0a11c5959d` |
| [Triple](../../tests/snes/bsx/baseball.sgc) | 6,947 | Runner on third | `f9c69f03f3b8f91d` |

The triple also holds Up for ten fields after 6,900 neutral and setup fields. The [two-player tape](../../tests/snes/bsx/baseball-2p.sgc) selects Down before Start and shows two scoreboards at field 6,800 (`08699a2b365715d3`). The [catalog checks](../../tests/snes/catalog/README.md#reviewed-milestones) use the default archive selection. Desktop smoke selected Baseball and accepted every sample over the first 180 fields.

The headless runner warned of depleted starts for all eight Marvelous course images, all three Tantei Club episodes and Satella Walker 2. It issued no such warning for Radical Dreamers or Baseball. The warning leaves all pack bytes intact.

## Satellaview cartridge slots

The [24 Mbit decoder](../../consoles/snes/core/cartridge/bsc/README.md) changed both affected images from black through 1,600 fields to changing pictures by field 320. At field 800 Derby Stallion 96 displayed its title. The control, Wizardry VI (image SHA-256 prefix `621180a73a555289`), gave identical final PPM bytes and a byte-identical 128-step trace at field 800 on the two builds.

For Sound Novel Tsukuru start with no save. Its first prompt asks for A to initialize memory. The [tape](../../tests/snes/bsc/initialize.sgc) presses A for four fields after field 800. The game initialized 64 KiB and a subsequent power cycle with that save skipped the prompt. The title image matched a single pass with the same tape.

```sh
out=$(mktemp -d build/novel.XXXXXX)
build/engine/omega-program 1600 --verify tests/snes/start.sgc < "$DERBY" > "$out/race.ppm"
build/engine/omega-program 1600 < "$NOVEL" > "$out/prompt.ppm"
build/engine/omega-program 1600 --save "$out/game.srm" --verify tests/snes/bsc/initialize.sgc < "$NOVEL" > "$out/title.ppm"
build/engine/omega-program 1600 --save "$out/game.srm" --verify < "$NOVEL" > "$out/credits.ppm"
```

| Field 1,600 | Image SHA-256 prefix | PPM SHA-256 prefix |
| --- | --- | --- |
| Derby Stallion 96, horse and trainer dialogue | `38a855229eab468c` | `beb51faebce02b91` |
| Sound Novel Tsukuru, waiting for A | `7be858fc681df672` | `dfa01bf5672ab65b` |
| After initialization, title | Same | `1d3c0b98ff861e9b` |
| With initialized RAM, credits | Same | `61379dbe45a93ac8` |

### Removable mask ROMs

The [pieces tape](../../tests/snes/bsc/pieces.sgc) presses Start, selects normal play and the middle difficulty, moves down one piece set and confirms. These runs use Same Game (J) [!] with SHA-256 prefix `3a709383208d8258` and no save.

```sh
build/engine/omega-program 2000 --verify tests/snes/bsc/pieces.sgc < "$SAME" > build/plain.ppm
build/engine/omega-program 2000 --pack "$KOMA" --verify tests/snes/bsc/pieces.sgc < "$SAME" > build/koma.ppm
build/engine/omega-program 2000 --pack "$TENGAI" --verify tests/snes/bsc/pieces.sgc < "$SAME" > build/tengai.ppm
build/engine/omega-program 2000 --verify tests/snes/bsc/pieces.sgc < "$COMBINED" > build/combined.ppm
cmp build/tengai.ppm build/combined.ppm
```

| Socket or combined dump | Pack or combined image SHA-256 prefix | Visible board | PPM SHA-256 prefix |
| --- | --- | --- | --- |
| Empty | — | Frogs, rabbits and other animals | `d798af6879c9f0f7` |
| Koma Data | `80c34b50817d5882` | Hearts, faces and octopuses | `2a56ad002bd71c77` |
| Tengai Makyou Zero Jikei | `859c7f7b4771d920` | Character portraits | `5a5de565d0c7a249` |
| Same Game + Tengai Makyou Zero Jikei | `40259f92d3b255cb` | Same portraits | `5a5de565d0c7a249` |

Each final PPM matched a single pass. Both portrait runs gave identical replay logs. Both players rejected standalone packs in the shared cartridge parser. Headless also returned status 2 for mismatched layouts, duplicate packs and mixing a pack with a Sufami BIOS. Desktop smoke tests opened the two base games with their separate pack archives and queued every audio sample.

The [maps tape](../../tests/snes/bsc/maps.sgc) takes the pointer to Config Map in SD Gundam G Next, presses A and holds Right for 1,300 fields. The starting scenario looked the same with and without the pack. The map selector gives a visible control at field 2,870.

```sh
build/engine/omega-program 2870 --verify tests/snes/bsc/maps.sgc < "$GNEXT" > build/base.ppm
build/engine/omega-program 2870 --pack "$DATA2" --verify tests/snes/bsc/maps.sgc < "$GNEXT" > build/data.ppm
build/engine/omega-program 2870 --verify tests/snes/bsc/maps.sgc < "$COLLECTION" > build/collection.ppm
cmp build/data.ppm build/collection.ppm
```

| G Next image SHA-256 prefix | Selected map | PPM SHA-256 prefix |
| --- | --- | --- |
| Base `208f5ecb7a82b336` | 0152, 10 cities, 5 bases and 5 ports | `e5bcd7700d9f6621` |
| Base with Data Pack 2 `c92a15fdd9b0133f` | 0079, 8 cities, 3 bases and no ports | `fc26869b5e978fdc` |
| Senyou Rom Pack & Map Collection `1223c4e83c525a5b` | Same 0079 map | `fc26869b5e978fdc` |

## Sufami Turbo

The [PT-923 adapter](../../consoles/snes/core/cartridge/sufami/README.md) uses a local BIOS with SHA-256 `edacb453da14f825f05d1134d6035f4bf034e55f7cfb97c70c4ee107eabc7342`. Treating that 256 KiB image as a single LoROM mirrored the BIOS into the game sockets. Execution stopped in WRAM at $80:10AB after 290 fields. With an undriven empty slot the BIOS displayed its insert-cartridge message at field 800 and stayed running through 1,600.

I extracted the 13 standalone images, each with a member name ending in ` (ST).smc`, from seven local archives. Each reached game code by field 800 with the BIOS in front of it. The pictures showed the Sailor Moon, Kitarou, Car Rangers and Poi Poi title art, the two Shin-chan figures, green animated lettering for Gundam A–F and two different backgrounds for the Ultra Battle titles. These are startup observations. All seven primary selections and two additional images containing embedded BIOS data also had changing samples through 1,600 fields. Counting the common BIOS animation alone would overstate coverage.

With Gundam A and B in the two sockets and zeroed SRAM, the game reported that B needed initialization in slot A. The [socket test](../../consoles/snes/core/cartridge/sufami/tests.omg) uses synthetic headers and independent save patterns to check capacity, mirrors, truncation, missing sockets, copier prefixes and WRAM priority. The [decoder test](../../consoles/snes/hardware/tests.omg) covers address lines and selection. No electrical measurements were taken.

### Linked cartridges and saves

These tests use the same BIOS and two raw game images. Set `BIOS` to the raw BIOS or its archive, `A` to Gundam A (SHA-256 prefix `3e82215bed082748`) and `B` to Gundam B (`8547a08ed11fe408`). Use a fresh output directory.

```sh
out=$(mktemp -d build/link.XXXXXX)
build/engine/omega-program 800 --sufami "$BIOS" --slot-b "$B" --verify < "$A" > "$out/blank.ppm"
build/engine/omega-program 800 --sufami "$BIOS" --save "$out/b.srm" --verify < "$B" > "$out/b.ppm"
build/engine/omega-program 800 --sufami "$BIOS" --slot-b "$B" --save "$out/a.srm" --save-b "$out/b.srm" --verify < "$A" > "$out/link.ppm"
shasum -a 256 "$out/"*
```

The empty B warning at field 800 (`4ba1525560bfda6d`, PPM SHA-256 prefix) gave way to Gundam A's green animated title (`b3cc6c641e51bb12`). B wrote an 8,192-byte save with its own ID while in slot A. Its digest `20a988e24b5ac186` stayed unchanged in slot B. A initialized a separate 8,192-byte file (`0ea75d1bb060b1a1`). A 180-field desktop smoke run with both members from one archive reproduced the recorded pad tape and preserved the B save. This checks detection and startup. Exchange of later game data still needs testing.

[Save I/O](../../apps/snes/host/battery.omg) rejects a 3-byte or 8,193-byte file for an 8 KiB chip with status 2. A malformed tape returned 3. In a separate test an existing `.part` file prevented replacement and returned 5. The original file and the recovery file survived. Each replacement is independent. A failure on B can occur after A has been written. The raw files carry no emulator-level game identifier. Keep them separate and retain the original RAM contents needed for a replay.

### Car Rangers input

The [stage tape](../../tests/snes/sufami/stage.sgc) uses image SHA-256 `89aecd4e23d8219c8de3e71bb75db3dfe667d51c1eba4ea7239d2f772743d0cc`. At field 1,650 the selection changed from Red to Yellow. At field 2,410 the player had advanced toward the enemy. Removing the final Right+A record left the player near the left edge. PPM SHA-256 prefixes were `c432d2d9388ae020` and `ee14b65016a9ffb0`, respectively.

```sh
sed '$d' tests/snes/sufami/stage.sgc > build/coast.sgc
build/engine/omega-program 2410 --sufami "$BIOS" --verify tests/snes/sufami/stage.sgc < "$RANGERS" > build/advance.ppm
build/engine/omega-program 2410 --sufami "$BIOS" build/coast.sgc < "$RANGERS" > build/coast.ppm
```

## S-DD1

The [board](../../consoles/snes/core/chips/sdd1/README.md) selects the cartridge from its header. Without the mapper both images stayed black through 1,600 fields. The console repeatedly executed code near $00:FE80 and $00:FFAC without polling the controllers. With just the mapper, both started polling, but Street Fighter Alpha 2 displayed stripes at field 240. Adding the data stream produced the scenes below.

### Decoder comparison

The optional [comparison](../../tests/snes/sdd1/main.omg) binds the unmodified [Snes9x decoder](https://github.com/snes9xgit/snes9x/blob/e466fef5b122825090097eb78370638d554fd492/sdd1emu.cpp) in a test process on macOS ARM64. The application and core use only Omega. Build the reference locally in the ignored directory.

```sh
mkdir -p build/ddcompare
git clone --no-checkout https://github.com/snes9xgit/snes9x.git build/sdd1-ref
git -C build/sdd1-ref checkout e466fef5b122825090097eb78370638d554fd492 -- '*.h' sdd1emu.cpp
clang++ -fwrapv -O2 -std=c++17 -dynamiclib build/sdd1-ref/sdd1emu.cpp -o build/ddcompare/libstream.dylib
omega build --offline --build-dir build/ddcompare tests/snes/sdd1/build.omg
build/ddcompare/omega-program
```

Each of the 16 header modes ran five streams. Zero, one and patterned bits each produced 4,097 bytes. Two seeded inputs produced 65,535 and 65,536 bytes. All 2,293,792 bytes agreed (`bytes_checked=00230020`). In a separate build, flipping bit zero of reference byte 513 caused status 1 with `offset=0201 expected=01 actual=00 mode=f variant=4`. Both implementations draw on the same reverse engineering. This comparison measures the decoded bytes only.

The [board tests](../../consoles/snes/core/chips/sdd1/tests.omg) also exposed a missing A23 fold. The page-8 alias on a 6 MiB image returned ROM offset zero instead of $123 in both engines before the fix. The [checkpoint test](../../consoles/snes/lab/tests.omg) pauses with an odd planar byte pending, restores the stream and checks the output and elapsed clocks. Physical bus traces remain outstanding.

### Input and replay

Use the uncompressed US Street Fighter Alpha 2 image with SHA-256 `910a29f834199c63c22beddc749baba746da9922196a553255deade59f4fc127` and Japanese Star Ocean image with SHA-256 `efae37be832d0ea1490784d57bef00761a8bf0b5bcef9c23f558e063441c3876`. The desktop commands are in [Play](README.md#play).

```sh
build/engine/omega-program 5840 --verify tests/snes/sdd1/ocean.sgc < "$OCEAN" > build/bridge.ppm
build/engine/omega-program 3436 --verify tests/snes/sdd1/arcade.sgc < "$ALPHA" > build/attack.ppm
sed '/^1196 0000/,$d' tests/snes/sdd1/arcade.sgc > build/still.sgc
build/engine/omega-program 3398 tests/snes/sdd1/arcade.sgc < "$ALPHA" > build/advance.ppm
build/engine/omega-program 3398 build/still.sgc < "$ALPHA" > build/still.ppm
build/engine/omega-program 3436 build/still.sgc < "$ALPHA" > build/watch.ppm
```

| Tape | Field | Visible result | PPM SHA-256 prefix | Streams / decoded bytes (hex) |
| --- | ---: | --- | --- | --- |
| [Ocean](../../tests/snes/sdd1/ocean.sgc) | 5,840 | Crew on the ship’s bridge | `9bea4f3343a2ce39` | `9c2 / 21e0f2` |
| Arcade with final input removed | 3,398 | Ryu and Birdie apart | `a50873e698de5545` | `15e / b3112` |
| [Arcade](../../tests/snes/sdd1/arcade.sgc) | 3,398 | Ryu next to Birdie | `ac1fe8d4621728a8` | `161 / b42d2` |
| Arcade with final input removed | 3,436 | No attack bonus | `c6b1d201130b41a9` | `16a / b8572` |
| Arcade | 3,436 | FIRST ATTACK, 1,500 points | `a13a3667b1f979c2` | `181 / bfe32` |

The arcade branch starts after 3,360 fields. Both 3,398-field runs had PCM digest `a1977d0475d7f8f8`. At 3,436 fields the attack tape gave `766c6ec0113393c7` and the neutral branch gave `3220132bd6019381`. Star Ocean gave `a7c72aab8b4a9186`. The two original tapes passed checkpoint replay with byte-identical PPM output to single passes. The top of the Street Fighter HUD appears clipped. These observations establish specific milestones and leave full graphics, timing, later gameplay and save behavior unverified.

After the library sweep, single headless passes took 7.768 seconds for 3,436 arcade fields and 10.771 seconds for 5,840 Star Ocean fields. Both matched their verified PPMs. This includes sound synthesis and sends the last two fields through the cable. Neither the desktop queue nor display pacing participates.

## Super FX hardware comparison

Use the [diagnostic cartridge](https://github.com/paulb-nl/sfx_speed_test/tree/b9df23f310ca94346f6720ff4729832d4f336ea5) and the [reference captures](https://github.com/paulb-nl/sfx_speed_test/tree/b9df23f310ca94346f6720ff4729832d4f336ea5/reference) from the same revision. The tested SuperFX.sfc has SHA-256 `673c6dd048b74f7d2d38a8f35b26f3705ca03064f98dc792bea7d13734dfea83`.

```sh
mkdir -p build/gsu
git clone https://github.com/paulb-nl/sfx_speed_test.git build/gsu/speed
git -C build/gsu/speed checkout --detach b9df23f310ca94346f6720ff4729832d4f336ea5
omega build --offline --build-dir build/gsu-timing tests/snes/gsu/build.omg
build/gsu-timing/omega-program < build/gsu/speed/SuperFX.sfc > build/gsu/timing-results.txt
```

The [runner](../../tests/snes/gsu/main.omg) boots the unmodified cartridge twice. It uses simulated pad presses to change settings and reads hexadecimal digits from the visible tilemap. The [reference table](../../tests/snes/gsu/reference.omg) transcribes the Yoshi's Island board captures. Each count measures S-CPU polls during a loop with 8,192 GSU iterations. A count is much longer than one GSU clock. Output fields are page, tile x, tile y, observed hardware count, emulated count and absolute difference, all hexadecimal. The comparison uses a four-poll diagnostic threshold. Exit 1 reports a discrepancy in either run, and 2 indicates invalid input or an unexpected machine state.

| Pages | Configuration | Readings | Exact at nominal rate | Within four at nominal rate | Largest nominal difference | Largest difference after fit |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 0–1 | MS0 instructions from RAM, 10 and 21 MHz modes | 156 | 2 | 135 | 6 | 1 |
| 2–3 | MS0 instructions from cache, both speeds | 156 | 24 | 156 | 3 | 1 |
| 4–5 | Cached PLOT and RPIX at three depths, plus LJMP | 116 | 28 | 79 | 21 | 2 |
| 6–9 | Six MS1 multiply rows for each clock and cache setting | 24 | 4 | 24 | 4 | 1 |
| Total | | 452 | 58 | 394 | 21 | 2 |

**The nominal run still exits 1.** Its largest discrepancy came from eight plots and a pixel read in 256 colors, $579D against $5788. The slower clock, uncached BRA row gives $17E6 against $17E0. The corresponding [Stunt Race FX capture](https://github.com/paulb-nl/sfx_speed_test/blob/b9df23f310ca94346f6720ff4729832d4f336ea5/reference/sfx_speed_test_StuntRaceFx_10MHz.png) reports $17EE. This spread motivated testing a separate [cartridge oscillator](../../consoles/snes/core/clock/crystal.omg).

For the second run the runner scales 21,477,272 Hz by the ratio of model to hardware for that single BRA row. The inferred value is 21,498,355 Hz. The emulator uses that one value for the full second run. Of the remaining 451 readings, 316 agree exactly and all are within two counts. The inferred rate stays in the runner. Normal playback retains the nominal rate. The fit could absorb other systematic error in the CPU polling loop or refresh model. The measurements also informed the [instruction timings](https://github.com/CathedralOS/Silicon/blob/7d287f032fcc31397730f485e9665bfe1ada4849/processors/gsu/timing.omg), so these comparisons are regression evidence. Independent clock measurements, per-cycle bus traces, MC1 tests and separate arithmetic vectors are still needed.

### Super FX input checks

[The shared tape](../../tests/snes/gsu/start.sgc) pulses Start six times. Replay the same selected member for each run. These commands use the original US Star Fox revision.

```sh
7zz x -so "$HOME/Games/SNES/Star Fox.7z" 'Star Fox (U) (V1.0) [!].smc' > build/gsu/fox.sfc
build/engine/omega-program 1990 --verify tests/snes/gsu/start.sgc < build/gsu/fox.sfc > build/gsu/map.ppm
build/engine/omega-program 5100 --verify tests/snes/gsu/flight.sgc < build/gsu/fox.sfc > build/gsu/flight.ppm
sed '/^55 4100/,$d' tests/snes/gsu/flight.sgc > build/gsu/neutral.sgc
build/engine/omega-program 5100 build/gsu/neutral.sgc < build/gsu/fox.sfc > build/gsu/neutral.ppm
```

The Star Fox image SHA-256 is `3857b5294ea8f7468849437bb2d8271564e8a0ff30774622e9c872bcbd53a84d`. The [flight tape](../../tests/snes/gsu/flight.sgc) reaches Corneria and applies Y with Right, then Y alone and Y with Left. Both paths use identical input through field 4,876. The ship's position at field 5,100 changes when the final three records are omitted.

| Field 5,100 PPM | SHA-256 |
| --- | --- |
| Flight, ordinary run and checkpoint verification | `ad3a135538c74883c5ea101b43a4392a1e5876684e3a76bb6d8517e29bbe5a52` |
| Neutral ending | `7f1deac9c6045221f52108f1ec8f6315372140b363a161ccc8623c4a39030276` |

For each of the nine selected Super FX images, the ordinary 1,990-field run and the checkpoint replay produced identical final PPM files. The table gives SHA-256 prefixes for the uncompressed cartridge and the PPM. Time is elapsed wall time in seconds for the ordinary headless run with other work running on this machine. It includes sound emulation and the final capture. These measurements give a throughput check only. They omit the desktop's continuous video receiver, presentation and speaker queue.

| Cartridge | ROM | Field 1,990 | PPM | Seconds |
| --- | --- | --- | --- | ---: |
| Dirt Racer (E) | `3994e7dc9f86d2dd` | England division, track table and Continue | `81184e206cfd5175` | 12.85 |
| Dirt Trax FX (U) | `c5474de3592e2a99` | One-player menu | `03dfff4d46093295` | 7.50 |
| Doom (U) | `d45e26eb10c323ec` | Corridor and HUD, part of viewport obscured | `dc3e480a9506d9f6` | 6.19 |
| Star Fox 2 (Beta TD) | `6bbbacdf71026a65` | Star map and dialogue | `011c8c758edde7b3` | 9.35 |
| Star Fox (U) V1.0 | `3857b5294ea8f746` | Route map | `8ac78fcd3d6e6d7c` | 6.43 |
| Stunt Race FX (U) | `c04d80b84514202f` | Speed Trax, novice class | `6e4aa035accd06ed` | 6.01 |
| Yoshi's Island (U) M3 V1.0 | `9b4957466798bbdb` | Illustrated introduction | `d52c030a08faf5a4` | 9.21 |
| Vortex (U) | `41b5561de9e49842` | Title menu | `357b389eb77f110a` | 8.98 |
| Winter Gold (E) | `aceb9ac7cfd68e67` | Practice menu | `c80eb9efbf821342` | 12.25 |

These captures establish specific milestones. They leave input response, correctness of each layer and timing relative to a physical console open. The [board notes](../../consoles/snes/core/chips/gsu/README.md) describe two separate failures in the prototype and how the shared ROM and RAM model changed.


## Instruction suites

The [runner](../../tests/snes/processor/main.omg) consumes the original v1 JSON byte layout in the pinned [65816](https://github.com/SingleStepTests/65816/tree/307c63f5673c8c6b861c52f71ddb89212a227480) and [SPC700](https://github.com/SingleStepTests/spc700/tree/67d15f492b2740964abd4efd1229e0ec9c342228) corpora. Keep their original whitespace and field order. For a fresh checkout, allow several GiB for the vectors.

```sh
mkdir -p build
git clone https://github.com/SingleStepTests/65816.git build/65816
git -C build/65816 checkout --detach 307c63f5673c8c6b861c52f71ddb89212a227480
git clone https://github.com/SingleStepTests/spc700.git build/spc700
git -C build/spc700 checkout --detach 67d15f492b2740964abd4efd1229e0ec9c342228
omega build --offline --build-dir build/vectors tests/snes/processor/build.omg
cat build/65816/v1/*.json build/spc700/v1/*.json | build/vectors/omega-program --full
```

The complete run returned `cases 0x00516d50 failed 0x00000000`. That covers 5,080,400 W65C816 cases in native and emulation modes and 256,000 SPC700 cases. The full check enforces counts per opcode and mode. Feeding only the SPC700 00 file gave status 3 for missing coverage. Omit `--full` to diagnose a subset. A changed expected register value also triggered a mismatch.

The runner compares final registers, listed memory and the sequence of active reads, writes and internal cycles, including driven addresses and specified data. It ignores unspecified dummy data and passive address lines. Block moves can execute multiple bytes. The SPC700 STOP and SLEEP traces include extra hold cycles. These vectors do not validate Ricoh peripherals, pin qualification, interrupt edges or the relative phases of devices on a console.

## S-DSP comparison

The [Omega runner](../../tests/snes/dsp/main.omg) loads a separate build of [Shay Green's snes_spc 0.9.0](https://github.com/blarggs-audio-libraries/snes_spc/tree/ec8ee2bbe30451614c1d02a83f7af1c97d497d45) on macOS ARM64. The comparison uses synthetic data. The player, headless application and normal package checks have no dependency on this library.

```sh
mkdir -p build/dsp
git clone https://github.com/blarggs-audio-libraries/snes_spc.git build/dsp/snes_spc
git -C build/dsp/snes_spc checkout --detach ec8ee2bbe30451614c1d02a83f7af1c97d497d45
clang++ -std=c++98 -O2 -dynamiclib -install_name @executable_path/libdspref.dylib -o build/dsp/libdspref.dylib build/dsp/snes_spc/snes_spc/SPC_DSP.cpp build/dsp/snes_spc/snes_spc/dsp.cpp
omega build --offline --build-dir build/dsp/compare tests/snes/dsp/build.omg
cp build/dsp/libdspref.dylib build/dsp/compare/
build/dsp/compare/omega-program
```

Both trials initialize matching RAM and registers, then vary register writes while the processor runs. The first seeds a directory of looping BRR blocks. The second also uses non-looping blocks, mutates RAM and changes the source directory and echo base. Each clock checks the output count, latest pair and all 128 registers. Every 16,384 clocks it compares the full 64 KiB RAM.

| Seed | DSP clocks | Stereo pairs | Nonzero pairs (hex) |
| ---: | ---: | ---: | ---: |
| 12345 | 1,048,576 | 32,768 | 783e |
| 65816 | 1,048,576 | 32,768 | 7aca |

There were no differences in 268,435,456 register reads, 65,536 pairs or 128 full memory comparisons. In a separate build, flipping bit zero of the right sample at clock 2,048 produced status 1 at exactly that clock. The [five DSP tests](../../consoles/snes/core/audio/dsp/tests.omg) also exercise phase-specific writes and arithmetic. The software reference informed the model's timing. This test cannot validate common assumptions, power-on residues, SPC bus alignment or an analog output path.

## Replays and performance

Use the exact image for the example in [README.md](README.md). The tested image has SHA-256 `0838e531fe22c077528febe14cb3ff7c492f1f5fa8de354192bdff7137c27f5b`.

```sh
7zz x -so "$HOME/Games/SNES/Super Mario World.7z" 'Super Mario World (U) [!].smc' > build/test.sfc
shasum -a 256 build/test.sfc
time build/engine/omega-program 900 tests/snes/start.sgc < build/test.sfc > build/a.ppm
time build/engine/omega-program 900 tests/snes/start.sgc < build/test.sfc > build/b.ppm
build/engine/omega-program 900 --verify tests/snes/start.sgc < build/test.sfc > build/verified.ppm
cmp build/a.ppm build/verified.ppm
build/engine/omega-program 900 < build/test.sfc > build/idle.ppm
cmp build/a.ppm build/b.ppm
shasum -a 256 build/a.ppm build/idle.ppm
SDL_AUDIODRIVER=dummy build/player/omega-program --smoke --replay tests/snes/start.sgc build/test.sfc
```

Two runs reached file selection with identical PPM bytes. The input changed the result relative to the idle run.

| Input | SHA-256 of field 900 PPM |
| --- | --- |
| Start tape | `2ccc3d0e4b8f011e9c12a7a870a3bce2500c7d0f26ceba63ed9460ffe4f438a5` |
| Neutral | `1fa8db735c79c772afafa8a51d9e36345ed1874df4fe74ba256e54f47d293942` |

Three consecutive 900-field headless runs took 1.995, 2.356 and 2.341 seconds elapsed. This includes sound synthesis and hashing, with no window pacing and only the last two fields sent through the cable. All three produced identical PPM bytes and a PCM digest of `03a9f387449b41e6` over `074fea` stereo pairs. The idle PCM digest was `6032a85138e27bf0`.

[Replay verification](../../consoles/snes/lab/replay.omg) saves a checkpoint before each batch of up to 64 fields, records observations, restores and compares each field. The observations include master clocks, field count, CPU registers, SPC and SA-1 program counters, GSU program address, status, pipeline byte, stage, retirement count and cache validity, S-DD1 stream and byte counts and armed channels, separate digests of installed cartridge RAM, pad poll count, tape cursor, the raster dimensions and a digest of all active picture words and cumulative audio length and digest. This detects divergence visible to those probes. It can miss differences in unobserved memory or shared errors. A one-bit picture change injected into a separate build on field 68 failed at `00000044 (picture)`. A malformed tape after 65 fields failed at `00000042 (invalid input)`. Both returned status 3 with empty stdout.

Smoke mode ignores keyboard controls and still handles window close. The 180-field desktop smoke test opened a window and accepted every sample into the [SDL2 queue](https://wiki.libsdl.org/SDL2/SDL_QueueAudio) using the dummy device. This ends before Start fires. With an unavailable device the app warned and finished silently. A malformed first record returned status 3 in both applications. Speaker output, live key presses and sustained pacing remain unverified.

### Character row performance

In a 1 ms sampling profile of the Secret of Mana replay, the background lookup accounted for 496 of 1,553 top-of-stack samples. It decoded map attributes and bitplanes for individual pixels. In `891492c`, both screens use [one character row](../../consoles/snes/core/video/raster/README.md#background-rows). The sprite fetcher uses the same decoder. Full brightness passes through the 15-bit color.

These are median user CPU seconds from `/usr/bin/time -p` on macOS ARM64. For each input the headless runs alternated in the order old, new, new, old, old, new. Each read an extracted image on stdin and wrote the final PPM without trace or checkpoint verification. Host load varied. Elapsed time and desktop pacing can differ.

| Image and SHA-256 prefix | Tape | Fields | `dbbad3a` | `891492c` |
| --- | --- | ---: | ---: | ---: |
| Secret of Mana `4c15013131351e69` | [Name entry](../../tests/snes/raster/mana.sgc) | 1,800 | 4.96 | 3.56 |
| Tetris Attack `579bf1a1988d4af0` | [Tutorial](../../tests/snes/raster/tutorial.sgc) | 2,500 | 6.16 | 4.79 |
| Super Metroid `12b77c4bc9c1832c` | [Start](../../tests/snes/start.sgc) | 900 | 1.38 | 1.42 |
| Mode 6 diagnostic `ffe86d99b7da59f7` | None | 600 | 1.92 | 1.31 |
| Battletoads in Battlemaniacs `b0dbd4d7e5689c32` | [Start](../../tests/snes/gsu/start.sgc) | 620 | 1.38 | 0.93 |

Four workloads used 22–33% less CPU time. Super Metroid took 0.04 seconds more. All five final pictures and diagnostic lines matched byte for byte, including master clocks, program counters and PCM digests. The [synthetic comparison](../../tests/snes/raster/README.md#comparing-two-renderers) matched all 13,622,272 pixels. The [Mode 6 measurement](#mode-6-console-comparison) still matched all 32 console edges, and the wide cable ramp matched the prior output.

### Gameplay input

The [island tape](../../tests/snes/island.sgc) goes from power-on to file selection, through the introduction and left on the overworld to Yoshi's Island 1. The final 26 fields hold B, Y and Right. In the control only B is released. At field 2,960 the player is airborne above the first enemy in the original and on the ground beside it in the control.

```sh
sed 's/^26 c100 0000$/26 4100 0000/' tests/snes/island.sgc > build/run.sgc
build/engine/omega-program 2960 --verify tests/snes/island.sgc < build/test.sfc > build/jump.ppm
build/engine/omega-program 2960 build/run.sgc < build/test.sfc > build/run.ppm
shasum -a 256 build/jump.ppm build/run.ppm
```

| Input | PCM digest | SHA-256 of field 2,960 PPM |
| --- | --- | --- |
| Jump | `c9aabf78d67fb945` | `456131d82ab7be5bc639781208cc1500eb6fcd30bea1eb4812694fa7383f83ee` |
| Run | `57ad5bd5a420d50b` | `8e09c77b69a6889e03855c6e8f60907c1b343c20c6be957171a999f54398af57` |

### Recording round trip

```sh
printf 'SGC1 32076\n10 0000 0000\n2 1000 0000\n5 1000 0000\n3 0100 8000\n160 0000 0000\n' > build/source.sgc
SDL_AUDIODRIVER=dummy build/player/omega-program --smoke --record --replay build/source.sgc build/test.sfc > build/copy.sgc
build/engine/omega-program 180 --verify build/source.sgc < build/test.sfc > build/source.ppm 2> build/source.log
build/engine/omega-program 180 --verify build/copy.sgc < build/test.sfc > build/copy.ppm 2> build/copy.log
cmp build/source.ppm build/copy.ppm
cmp build/source.log build/copy.log
```

The recorder combined two adjacent Start records into a seven-field hold, retained the second pad and oscillator rate and yielded identical pictures and diagnostics. Both PCM digests were `30fecc8a3785aaf5`. A second smoke run without a tape recorded 180 neutral fields at 32,000 Hz and replayed successfully. [Recorder tests](../../consoles/snes/lab/tests.omg) exercise rewinding into an unfinished hold, dropping an abandoned branch and returning a valid prefix when capacity runs out. The keyboard takeover path still needs live testing.

### Clock Tower

The Japanese image has SHA-256 `5136488c9e87fcff6cec6fce3660c9e07a0909866a1e40336a4f9a93486b3b98`. At field 1,600, the earlier register-only DSP build showed black with INIDISP at 00. With the DSP running, INIDISP reached 0f and the clock was visible. The [tape](../../tests/snes/tower.sgc) opens the menu, chooses Quick Start and moves the pointer right in the first room. The control removes only the final Right record, leaving the pointer centered.

```sh
7zz x -so "$HOME/Games/SNES/Clock Tower.7z" 'Clock Tower (J).smc' > build/tower.sfc
sed '$d' tests/snes/tower.sgc > build/still.sgc
build/engine/omega-program 2710 --verify tests/snes/tower.sgc < build/tower.sfc > build/move.ppm
build/engine/omega-program 2710 build/still.sgc < build/tower.sfc > build/still.ppm
shasum -a 256 build/move.ppm build/still.ppm
```

| Final input | SHA-256 of field 2,710 PPM |
| --- | --- |
| Right | `ab7ca0ae84a1a76cd3ef83e7fea24db323e080d6949a97dea0872ee1a8877c25` |
| Neutral | `d10445bf0d1069f6277449268175959136d66bed63f42a8f44ca6d92cffb7407` |

Both yielded PCM digest `a689663f3cbae26b` over `16048d` pairs. The verified replay matched a single pass.

### Physical bench

The [Fabrica procedure](../../consoles/snes/hardware/README.md) regenerated the circuit and matched all 714,732 simulated clocks in the two-field bench. The PPM hash matched the documented ramp. Only the digital socket and display path participate in this comparison. The full console runs in Omega.

The [boot mode](../../consoles/snes/hardware/README.md#boot-the-nmi-diagnostic) fetched the standalone NMI cartridge through the generated socket. Its third-field capture through the generated cable matched the green headless PPM. The bench buffers one field between the Omega PPU and the circuit. This test covers digital wiring and integration, with no independent physical measurement.

## Library sweep

### Current results

The [full rerun](../../tests/snes/catalog/SWEEP.md#full-rerun-with-shared-character-rows) at `891492c` found changing nonzero pictures in **1,828 of 1,861** archives after extended runs and ten companion launches. A [targeted ST018 rerun](../../tests/snes/catalog/SWEEP.md#morita-shougi-2-startup-stall) with firmware raises that count to **1,829**. The remaining 21 static pictures include interactive menus. Five broadcasts remained black and six images were rejected. The [catalog milestone checks](../../tests/snes/catalog/README.md#reviewed-milestones) matched 53 reviewed tape positions. The separate [multicart checks](../../tests/snes/multicart/README.md#picture-checks) matched 23 more. The [ST018 checks](../../tests/snes/st018/README.md) and [ST010 and ST011 checks](../../tests/snes/setadsp/README.md) each cover seven positions. The [Cx4 checks](../../tests/snes/cx4/README.md) cover 14 more. All 104 catalog checks passed. Both US Cx4 games already counted as changing during the neutral sweep, so their new gameplay evidence leaves that total unchanged. Complete playability and hardware equivalence remain unverified.

Omitting the last Gamars swap, removing the BS-X pack and stopping Kiwame III at the first-boot warning all returned row 8 and exit 3. A malformed input record returned row 7. A missing member returned row 1. A zero digest failed argument validation. Six neutral rows matched the executable from before the catalog changes byte for byte, covering Gamars Puzzle, Kiwame III, the Japanese Pop'n Twinbee sample, paired Same Game and 3ji no Wide Shou, and the X-Band CPU stop.

After [DSP-3 integration](#sd-gundam-gx) and [DSP-4 integration](#top-gear-3000), targeted reruns of SD Gundam GX and Top Gear 3000 changed both catalog results from 5 to 0 by field 320. The earlier sweep below predates these changes.

With the DSP-1 driver in `877b1e7`, a fresh sweep of all 1,861 archives found 1,673 changing pictures through 320 fields. Of 63 black and 105 static results, 132 changed on a second run through 1,600 fields. Pairing seven Sufami Turbo cartridges and three data packs brought the total to **1,815 of 1,861**. Nine images were rejected, one stopped the CPU, 15 stayed black and 21 showed a single nonzero picture. This measures changes in the video buffer. A changing error screen still counts.

All archive and member names matched the 1,809 run. Six more images changed. Votoms also changed its output, reaching a Start prompt at field 900. It already counted as changing. All other rows matched byte for byte. The following spot checks used no input or save data.

| Newly changing image | Field | Visible milestone | PPM SHA-256 prefix |
| --- | ---: | --- | --- |
| Ace wo Nerae! | 900 | Illustrated tennis title | `6e85fd89ecbf428f` |
| Drift King '94 | 900 | Red car facing the camera | `f308aea5cbd8333c` |
| Drift King 2 | 2,560 | Starting grid in split screen | `f19b5454519c1651` |
| Michael Andretti's Indy Car Challenge | 2,560 | Red Indy car | `8307d4ab7d30e3ba` |
| Super Bases Loaded 2 | 900 | Title and license | `e627c59b0b855f40` |
| Super Mario Kart | 900 | Title with B prompt | `6e6b6fa41a66fe0f` |

### Procedure and historical baseline

The table below preserves the original selections from commit `9a0f94c`. Running the commands now uses the [retail preferences](#retail-and-prerelease-images). To reproduce a particular row, pass the exact member from column 13 as the fourth argument. The third argument is the companion archive or an empty string.

```sh
omega build --offline --build-dir build/catalog tests/snes/catalog/build.omg
find "$HOME/Games/SNES" -type f -name '*.7z' -print0 | xargs -0 -n 1 -P 5 build/catalog/omega-program > build/rows.tsv 2> build/members.log
cut -f1 build/rows.tsv | sort | uniq -c
grep '^[56]' build/rows.tsv | cut -f12 | tr '\n' '\0' | xargs -0 -P 5 -I % build/catalog/omega-program % 1600 > build/extended.tsv 2> build/extended.log
grep " (ST)\.smc$" build/rows.tsv | cut -f12 | tr '\n' '\0' | xargs -0 -P 5 -I % build/catalog/omega-program % 1600 "$HOME/Games/SNES/Sufami Turbo BIOS.7z" > build/mini.tsv 2> build/mini.log
games="$HOME/Games/SNES"
{
  build/catalog/omega-program "$games/Same Game Koma Data.7z" 1600 "$games/Same Game.7z"
  build/catalog/omega-program "$games/Same Game + Tengai Makyou Zero Jikei - Data Pack.7z" 1600 "$games/Same Game.7z"
  build/catalog/omega-program "$games/SD Gundam G Next - Data Pack 2.7z" 1600 "$games/SD Gundam G Next.7z"
} > build/packs.tsv 2> build/packs.log
```

The [probe](../../tests/snes/catalog/probe.omg) picks one image per archive and runs with no input. Every 16 fields it hashes the complete PPU buffer. It tracks changes between successive nonzero hashes. A changing error screen qualifies. A valid title screen may remain static. The library also contains special hardware, BIOS images, non-standalone data packs and modified dumps. Keep the local rows for diagnosis and compare identical archive/member pairs.

Fields are status, map byte, cartridge type, fields elapsed, program bank and PC, controller polls, SPC port writes, PPU writes, nonzero samples, changes, last nonzero hash, archive path and selected member. Numbers are hexadecimal. The exit status signals whether the report was written. Inspect column one for the emulation result. Rows assume filenames without tabs or newlines.

| Status | Observation | First 320 fields | Retest through 1,600 fields |
| --- | --- | ---: | ---: |
| 0 | Changing nonzero samples | 1,664 | 134 |
| 1 | Archive error | 0 | 0 |
| 2 | Image or reset vector rejected | 19 | — |
| 3 | CPU stopped | 1 | 0 |
| 4 | Unexpected field count | 0 | 0 |
| 5 | All sampled frames black | 68 | 20 |
| 6 | A single nonzero picture | 109 | 23 |
| | Total unique archives | 1,861 | 177 |

The longer run restarted only rows 5 and 6. Across both runs 1,798 images changed at least once with their archive alone. The lone CPU stop was X-Band Modem BIOS (U). Seven Sufami Turbo cartridges require the separate BIOS and three data packs require their base game. Replacing those ten rejected rows with their paired runs at 1,600 fields raised the total to **1,808 of 1,861**. All archive and member names matched the previous 1,806 run. Reset vector scoring restored Batman and direct color restored Romance of the Three Kingdoms II. Nine rejections, one stop, 20 black screens and 23 static samples remain.

The count includes the empty adapter prompt and shared base programs. It measures picture changes only. The [pack tapes](#removable-mask-roms) test whether inserted ROMs visibly change play.

With the same selections the earlier counts were 1,748 before SA-1 and console DMA changes, 1,770 afterward, 1,771 with the DSP, 1,773 after correcting the sound port scheduler, 1,783 with final-cycle NMI sampling, 1,791 with Super FX and 1,793 with S-DD1. All sweeps used the nominal clock, bypassing the desktop and tape reader.

Undake 30 (J) moved from changing to static after sound port changes. The final title picture at field 1,600 is byte-identical across the two builds. A Start press after 520 fields reaches a puzzle board with a selection prompt. With neutral input the title stays visible. Both observations below use field 900 and image SHA-256 `58a5aef239bb3ce0346687c8dfb6a3d2032701a0d41267cbb65bdc720e75d2de`.

| Input | SHA-256 of field 900 PPM |
| --- | --- |
| Neutral | `f691a8ba28bafb64b7afd85b2b111c378846bb73018bd9b379afddafb343f1c8` |
| [Start](../../tests/snes/start.sgc) with `--verify` | `13af7f3cfad77a5c34912f9d459bad4891a565a98b8f3732d67b62124e8f97a4` |

Of the 34 cartridges identified as SA-1, 33 had changing samples, including 19 that previously stayed black. The SD F-1 Grand Prix sample needed the longer run. A further mode-23 image with type 36 does not select the accelerator. Frame changes give no general boot or playability verdict.

### Retail and prerelease images

The [archive picker](../../apps/snes/host/archive.omg) now ranks an ordinary retail image ahead of a tagged sample, demo, prototype or beta. This matters even when a sample carries the `[!]` tag. Both the player and [catalog](../../tests/snes/catalog/main.omg) accept explicit member names. The catalog records an archive error for a missing member.

```sh
archive="$HOME/Games/SNES/Pop'n Twinbee.7z"
build/catalog/omega-program "$archive" 320
build/catalog/omega-program "$archive" 1600 "" "Pop'n Twinbee (J) (Sample) [!].smc"
build/player/omega-program --replay tests/snes/catalog/twinbee.sgc "$archive" "Pop'n Twinbee (E).smc"
```

Rechecking the 22 previously selected prereleases changed eight defaults. They were Pop'n Twinbee, Romancing SaGa 3, SD F-1 Grand Prix, Seiken Densetsu 3, Super Dany, Super Gussun Oyoyo, Wicked 18 Golf and Zool. All eight new defaults produced changing pictures by field 320. Pinning the previous eight members reproduced their earlier rows byte for byte.

Before DSP-1 integration, substituting those rows gave **1,809 of 1,861** changing pictures with retail defaults and companion media. The original set gave **1,808**. The difference came from selecting another image in the Pop'n Twinbee archive. The [Japanese sample](#popn-twinbee-sample) now boots when selected explicitly.

For the European release (`979572fe92501a40`), run the raw image through the headless player with `1790 --verify` and either tape. Both reach the first stage. The [Start pulses](../../tests/snes/gsu/start.sgc) leave the craft at the left, with PPM SHA-256 prefix `da816facacbd8d19`. The [movement tape](../../tests/snes/catalog/twinbee.sgc) adds 40 fields of Right and Y, moving the craft to the right with PPM prefix `b8ed08f2dbf47216`.

### Pop'n TwinBee sample

In `603a179` the CPU waited at $80:A4A8 for $01 on $2140. The sound IPL echoed $BF and waited for the first byte of a new block. Tracing field 26 showed that the CPU requested destination $0200 and then sent a termination command without transferring any bytes. The block pointer $9C:8000 selected file offset $C8000 with length zero. In chip order the same pointer selects $E0000, which starts with length $1F2D.

The [photographed cartridge](https://hiddenpalace.org/Pop%27n_TwinBee_%28Putative_Sample%29) has two 512 KiB EPROMs on an [SHVC-2P3B evaluation board](https://www.crazysmart.net.au/kindred/files/pcbs.pdf#page=87). Its program uses 32 KiB banks even though the header contains $21. For the local sample, taking odd 32 KiB blocks first and even blocks second restores the two halves. This places the header at $7FC0 and selects the existing LoROM wiring. The [host loader](../../apps/snes/host/interleave.omg) applies this permutation once to a 1 MiB payload with mode $21 at $FFD5 and CRC32 FDD56EB2. Other layouts need their own evidence.

| Layout | CRC32 | SHA-256 |
| --- | --- | --- |
| Archive member | FDD56EB2 | `f1ff0bc8c501817f6feb97b6bdc304f35817e32513fdafc13868b65e8c7e8a56` |
| Chip order | 843E1F01 | `bec8abca3b695d35320f6a44378095ae67fa5c85238da92d0b7fc2f4c3eb7aa5` |

I compared the loader output byte for byte with a separate block extraction, including a copy with a 512-byte prefix. The loader left the linear image, a one-byte change to the interleaved payload and the Japanese retail image unchanged. The old executable on the linear image and the new executable on the archive payload produced identical headless reports and PPMs at field 3,100. Neither processor nor the port timing changed.

```sh
archive="$HOME/Games/SNES/Pop'n Twinbee.7z"
member="Pop'n Twinbee (J) (Sample) [!].smc"
7zz x -so "$archive" "$member" >build/twinbee.sfc
sed '$d' tests/snes/catalog/twinbee-jp.sgc >build/no-b.sgc
build/engine/omega-program 2250 --verify <build/twinbee.sfc >build/title.ppm
build/engine/omega-program 3100 --verify tests/snes/catalog/twinbee-jp.sgc <build/twinbee.sfc >build/score.ppm
build/engine/omega-program 3100 --verify build/no-b.sgc <build/twinbee.sfc >build/control.ppm
```

| Input | Field | Observed picture | PPM SHA-256 prefix |
| --- | ---: | --- | --- |
| None | 2,250 | Title, SAMPLE and player menu | `9aad9c91971b9229` |
| Start presses | 1,790 | First stage, craft on the left | `1c15f820fbee6fd1` |
| [Stage tape](../../tests/snes/catalog/twinbee-jp.sgc) | 1,790 | Craft moved right | `1d1e4664059f5f07` |
| Stage tape | 3,100 | 3,100 points | `d949d0ff3f512f7d` |
| Final B hold omitted | 3,100 | 600 points | `40812bd26324d3fd` |

All five runs passed checkpoint replay. The [catalog checks](../../tests/snes/catalog/README.md#reviewed-milestones) reproduced the two positions and the higher score. Omitting the final hold failed the score check with row 8 and exit 3. The neutral sample went from status 5 to 0 at both 320 and 1,600 fields. The archive still defaults to the European release, whose 320-field row was unchanged. These checks cover gameplay on the local image. There is no synchronized hardware recording of this tape.

### SA-1 visual checks

These are neutral-input observations on local images. Use `build/engine/omega-program 900 --trace < image.sfc > build/check.ppm` with the indicated field count. The console trace includes a sample halfway through line 112.

| Selection | Field | Observation |
| --- | ---: | --- |
| Super Mario RPG (U) [!] | 900 | Opening forest scene with visible graphical defects |
| Kirby Super Star (U) [!] | 1,800 | Spring Breeze introduction with text, sprites and scenery |
| Kirby's Dream Land 3 (U) | 900 and 1,800 | Opening comic panels after the [shared RAM fix](#sa-1-shared-ram) |
| Itoi Shigesato no Bass Tsuri No.1 (J) | 900 | [Title and menu after mid-frame HDMA](#mid-frame-hdma) |

A 180-field desktop smoke run with Kirby Super Star also returned 0.

## Timing investigation

For the US release of An American Tail, the old model stopped in field 71 at 32,000 Hz. The end of field 70 showed a late NMI after enabling interrupts. The next IRQ dispatch used an uninitialized table index and jumped into WRAM. Changing the APU oscillator to 32,076 Hz let the game advance. Both rates lie within the [observed hardware range](https://snes.nesdev.org/wiki/Timing).

The [sound scheduler](../../consoles/snes/core/audio/smp/driver.omg) previously completed an SPC instruction even when the console observed a port midway through it. This exposed future writes and let future reads see stale input. The [bus adapter](../../consoles/snes/core/audio/smp/slice.omg) now commits only cycles due by the observation time. On resumption it uses the saved read results for the completed prefix and suppresses repeated side effects. The mid-cycle input sample follows the [ares S-SMP memory model](https://github.com/ares-emulator/ares/blob/master/ares/sfc/smp/memory.cpp). Independent hardware measurements are needed for the exact sampling edge and simultaneous writes.

[Four tests](../../consoles/snes/core/audio/smp/tests.omg) split a word transfer between its two writes, change the input pins just before and after the modeled sample, resume after a read-to-clear timer access and run all 256 opcodes one cycle at a time against uninterrupted execution. The opcode test checks one setup per opcode, including registers and selected bus effects.

Before changing console NMI sampling, a control build with correct cycle boundaries but end-of-cycle input sampling still stopped at field 71. Mid-cycle input sampling let the same image reach field 900. This comparison isolates a difference between models. It cannot determine the actual console sampling phase.

```sh
7zz x -so "$HOME/Games/SNES/American Tail, An - Fievel Goes West.7z" 'American Tail, An - Fievel Goes West (U).smc' > build/fievel.sfc
build/engine/omega-program 900 --verify < build/fievel.sfc > build/nominal.ppm
build/engine/omega-program 900 --verify tests/snes/clock.sgc < build/fievel.sfc > build/clock.ppm
cmp build/nominal.ppm build/clock.ppm
```

The image SHA-256 is `6931a3eacb7ab3c2f2fb57ba7d59c6da56fe6c7d60484cebec9332e6caca3ae9`. Both runs reached field 900 with neutral input and 829 pad polls. The PPM SHA-256 was `1dea75d351938b4a8dc87552a16c75d635ca7a41a3182662508f2343e0a654c9` in both cases. The two rates yielded different audio lengths as expected. No game identifier changes timing.

## Open work

- Match observed console traces for startup, DMA alignment, IRQ and NMI sampling, controller timing, CPU math latency, memory access restrictions and open bus. The CPU cores pass isolated instruction suites. The board uses instruction-boundary scheduling.
- Confirm the scanline renderer against hardware. Check Modes 2 through 7 across more titles. Wide color math, overscan transitions, interlace, mid-scanline sprite fetches, exact mosaic phase and mid-scanline writes need work. The window tests cover selected combinations.
- Check S-DSP power-on state, SPC bus phase and oscillator drift against hardware. Measure queue underruns and speaker latency on a real output device.
- Verify Super FX board identification, oscillator rate, cache invalidation and buffer arbitration. Investigate the partially obscured Doom viewport and compare the nine input runs against footage of the same revisions.
- Measure SA-1 ROM grants across console DMA and HDMA setup. Verify DMA priority, I-RAM arbitration, bitmap access, reset, timers and vector sampling against independent hardware traces. Check S-DD1 address decoding and DMA gating on hardware. Check DSP-1 command latency, revision selection and early data transfers. Measure SPC7110 timing and RTC interrupt behavior. Resolve the DSP-3 movement costs and measure command latency. Verify DSP-2 and DSP-4 command timing and collect independent DSP-2 results. Satellaview broadcasts still need implementation. Verify battery capacities and persistence against physical saves.
- Compare the gameplay tapes with console recordings, measure sustained frame pacing and exercise the keyboard takeover path. Classify each release with independent expected milestones and a controller response. Keep BIOS, add-on data, hacks and alternate revisions distinct.
- Compare the digital socket and RGB chain with measured hardware, extend it for PAL, and model the rest of the board. The current bench has no analog, audio or full-console netlist.
