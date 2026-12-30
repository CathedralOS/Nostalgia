# GameCom verification

Tested on macOS arm64 with Omega 0.1.0 (dc282c62) and the [Silicon MOS package](https://github.com/CathedralOS/Silicon/tree/787b50e7252893ad9699682e7f92bd8739ea2541/processors/mos). Tests use the same native engine as the player. ROMs, external simulators, databases, user movies and captures stay outside Git. The [replay fixtures](../../tests/nes/tapes) contain only input rows and cartridge identities.

The Silicon update from fff0da4 to 787b50e reproduced all nine 720-frame replay streams including samples and RAM. Both revisions passed the 147 AccuracyCoin checks and the 39 pinned diagnostics.

## Core and host

```sh
make -f apps/nes/Makefile test
make -f apps/nes/Makefile test-desktop
```

Five processor tests and 101 [board](../../consoles/nes/core/tests/board_tests.omg), [cabinet](../../consoles/nes/core/tests/vs_tests.omg) and [video](../../consoles/nes/core/tests/video_tests.omg) tests passed on Psi and native. [Host tests](../../tests/nes/system.omg) use synthetic cartridges for subframe input, light sensing, PAL, battery metadata, replay, movie parsing, branch edits and restoration. [Timing tests](../../tests/nes/timing.omg) exercise CPU interrupt polling and audio resampling. [Desktop checks](../../apps/nes/studio/tests/check.omg) use SDL's dummy drivers and a disposable game directory. The kernel regeneration check compares every coefficient.

## Hardware diagnostics

```sh
make -f apps/nes/Makefile diagnostics SUITE=/path/to/flat-directory
```

The runner locates the [39 pinned images](../../tests/nes/conformance.sha256) from the [NES diagnostic collection](https://github.com/christopherpow/nes-test-roms) by filename and SHA-256. It fails on missing or changed files. Place AccuracyCoin.nes and all 39 files in the same directory. The early sprite suites report success with 1 at CPU RAM $F8. The five [2005 PPU tests](https://github.com/christopherpow/nes-test-roms/tree/master/blargg_ppu_tests_2005.09.15b) use $F0. The dummy-read test prints its result to the screen, so the runner checks a hash of the complete passing screen against a reference capture. The others use the Blargg signature and status 0 at $6000. All 39 passed in NTSC mode.

| Subsystem | Images | Coverage |
| --- | ---: | --- |
| CPU | 6 | Official and unofficial instructions, instruction timing, interrupt timing and dummy reads and writes |
| Sprite zero | 11 | Basics, coordinates, clipping, edge cases, flips, height, hit ordering and timing |
| Overflow | 5 | Basics, details, timing, obscure counter cases and emulator checks |
| PPU | 9 | Vblank and NMI, register decay, OAM reads and DMA, PPUDATA buffering, nametable and palette access, deterministic startup palette |
| APU and DMA | 3 | Eight APU groups plus both OAM and DMC contention tests |
| MMC3 | 5 | Clocking, counter details, A12, scanline timing and MMC3 behavior |

### AccuracyCoin

Run `build/checks/omega-program accuracycoin /path/to/AccuracyCoin.nes`. The [runner](../../tests/nes/diagnostics.omg) pins the image by digest, presses Start at power-on frame 81 and reads the [result addresses](../../tests/nes/accuracycoin.map) from [AccuracyCoin](https://github.com/100thCoin/AccuracyCoin). The five informational DRAW screens are excluded. The two low bits encode status. Accepted variants count as passes. Missing, skipped and failed checks cause a nonzero exit.

The initial result was 116/147. Changes to the two CPU data buses, DMA register decoding, RDY-sensitive stores, IRQ polling, controller strobing, PPUMASK propagation, rendering-time PPUDATA reads and primary and secondary OAM evaluation raised this to 141/147. Modeling DMC shutdown and canceled reads, independent sprite clocks, secondary OAM reuse on the pre-render line and the ALE/read collision brought it to **147/147**. The cartridge's own results screen also showed 147/147 at frame 5,600.

The PPU starts with cleared secondary OAM. X counters keep advancing through forced blank while pattern bits are held. One byte per sprite in each 64-bit word keeps the lanes independent. A read overlapping the address latch uses the previous data byte as the low address. This models stable feedback, with a deterministic first-sample approximation for electrically unstable loops.

## Composite cable

Run `make -C tests/nes/physical test` to check a synthetic eight-field transmission, mid-line acquisition, and recovery after a missing sample. The [standalone monitor](../../tests/nes/physical/monitor/main.omg) has only the voltage stream as input. A separate 120-field run on the local Super Mario Bros. (JU) PRG 0 image produced 171,535,920 bytes, consistent with 45 short pre-render lines. After acquiring vertical sync it returned 119 pictures. Their 21,935,865 P6 bytes matched the direct decoder, including when reception started 2,581 samples into the stream. These checks cover framing and recovery with a shared color decoder. See [electrical assumptions](../../tests/nes/physical/README.md) for limits on physical accuracy.

## Strict video comparison

Build the [libretro Mesen reference](https://github.com/libretro/Mesen/tree/db07fcfce64cb09e95b4c61bff39d94c457eeddb) separately. These commands reproduce the Apple Silicon setup.

```sh
git clone https://github.com/libretro/Mesen.git build/mesen
git -C build/mesen checkout db07fcfce64cb09e95b4c61bff39d94c457eeddb
make -C build/mesen/Libretro -j4 platform=osx ARCHFLAGS="-arch arm64"
lib="$PWD/build/mesen/Libretro/mesen_libretro.dylib"
make -f apps/nes/Makefile oracle MESEN=build/mesen REFERENCE="$lib"
```

[The comparator](../../tests/nes/oracle/comparison.omg) feeds identical controller masks to both cores from power-on. Start is down on frames 201, 202, 401 and 402. Right is held from frame 452. Each comparison checks all 61,440 raw palette indices and the three emphasis bits per pixel, including borders and boot frames. It accepts no tolerance or frame offsets. Any difference causes a nonzero exit. The output records exact frame counts, changed pixels and first differing offsets. The small [libretro ABI adapter](../../tests/nes/oracle/libretro.c) supplies callbacks. Omega drives the test.

| Unmodified Mesen | Exact frames | Total frames | Differing pixels |
| --- | ---: | ---: | ---: |
| Nine NTSC titles | 6,477 | 6,480 | 197 |
| Seven MMC5 titles | 5,040 | 5,040 | 0 |
| Eight PAL titles | 5,730 | 5,760 | 256 |

At both `94dee6b` and `bc805b2` the combined result was 17,247 of 17,280 frames exact, with 453 differing pixels. The MMC5 run repeats Castlevania III from the main set. These are bounded comparisons against another emulator. They cannot establish hardware identity or whole-game playability.

Append `--details` to the comparison command to print a [per-frame breakdown](../../tests/nes/oracle/difference.omg) of the first changed x/y coordinate, raw 9-bit values, and nearby PPUMASK writes or PPUDATA reads. These are GameCom bus observations. No timing is inferred from the reference image.

With `--details` the adapter also samples 2 KiB of internal CPU RAM after each pair of frames. It prints the first differing byte when the snapshots diverge, when video disagrees, and reports when memory matches again. The count includes stack and sprite staging data. The frame boundaries can straddle an instruction. For example, all 9,546 shared instruction records on TwinBee 3 frame 8 had matching CPU cycle, PC and accumulator, but the reference started one more instruction and RAM at $0023 differed. Treat these as timing clues. Only the raw video comparison determines the pixel verdict.

For an input movie, run `build/oracle/omega-program "$lib" "/absolute/path/to/game.nes" run.fm2`. The two Super Mario Bros. PRG 0 input files below were loaded from their exact Git revisions. Neither of these source tapes is distributed. Both tapes reproduced identical GameCom run hashes after conversion to GCM.

| Input | Independent comparison | GameCom replay SHA-256 |
| --- | --- | --- |
| [TASBot MediaMagnet](https://github.com/dwangoac/TASBot-Projects/blob/db025205a33b0bdc94e66bc0e466e9a3ba44e956/games/nesclassic/SMB_1-MediaMagnet.fm2) | 493/493 exact | `2d2e015e2938ad8c68a50a46b5759fa7f616679bb8e9ef5725e86049c7065b86` |
| [ratnes mario-3416](https://github.com/mikolalysenko/ratnes/blob/db5fab2c45ef8a836085990a1bcc78024731528f/runs/mario-3416.fm2) | 528/6057 exact with the default controller filter | `502e3daa7831558b0a2c4a79386daa0bc95aa0fcc4fc8aae803d5c77c9ed54d9` |

The first movie has no controller in the second jack. Converting FM2 to GCM 6 and back preserves the empty field and port1 setting. The resulting FM2 matched on all 493 frames with port 2 explicitly disconnected on the reference core.

The second movie presses opposing directions simultaneously. [Mesen's controller](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Core/StandardController.h#L54) clears both by default. The first difference was frame 353. In a second build of the same revision with only `_console->GetSettings()->SetFlags(EmulationFlags::AllowInvalidInput);` added after AutoConfigureInput in Libretro/libretro.cpp, all 6,057 frames matched exactly. GameCom passed the recorded electrical levels through in both runs.

### Controller selection in the reference

The [adapter](../../tests/nes/oracle/libretro.c) explicitly assigns standard pads or disconnected ports for home-console comparisons and selects four pads for a Four Score movie. The reference's [libretro implementation](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Libretro/libretro.cpp) treats the generic joypad identifier as automatic configuration. This can cause a cartridge's device metadata to change the controller being compared. The scripted runs use standard pads even for titles which support additional equipment. They do not test gun, mouse or keyboard behavior.

On Lode Runner (US), the fourth serial read of $4016 after the Start press on frame 201 returned $41 in GameCom and $40 in the automatically configured reference. Explicit pads changed the comparison from 199 to 535 exact frames of 720. The 24-title suite retained identical pixel results. Laser Invasion's different RAM snapshots dropped from 15 to 9. The 493-frame single-pad and reset movies both matched throughout. Four Score still matched 715 of 720 frames and all three Vs. tapes retained their original counts.

### Strict Retail sweep

```sh
make -f apps/nes/Makefile retail-oracle REFERENCE="$lib"
make -f apps/nes/Makefile retail-oracle REFERENCE="$lib" RETAIL_FRAMES=720 RETAIL_FIRST=20 RETAIL_COUNT=5
```

The [sweep](../../tests/nes/oracle/retail.omg) requires `build/MesenDB.txt`. It uses the desktop Retail order and automatic timing, independent cold starts, no battery files and the scripted controls above. For 180 frames that means no button presses. The second command runs just indices 20 through 24. Count zero continues through the end. The completed table replaces `build/retail-oracle.tsv` via a checked write and rename. Keep a copy before changing ranges. A difference, jam or incomplete comparison still returns a failure and appears in the report. A failed write leaves the previous file in place. For parallel ranges give each invocation its own path with `--retail FRAMES FIRST COUNT --report PATH`. Omit the report option to stream to standard output.

At core `213912e` the first 180 frames matched unmodified Mesen for 722 of the 995 local entries. Of 272 differing entries, 167 differed on a single frame. Stadium Events jammed after five completed comparisons. In total 176,272 of 178,925 compared frames matched, with 6,952,031 different pixels. These are observations about two emulators. The goal is agreement with the hardware.

With `RETAIL_FRAMES=720` the script presses Start on frames 201–202 and 401–402, then holds Right from frame 452. The same 995 entries produced 715,685 complete frames in each pass. Stadium Events stopped after five in each.

| GameCom and comparison setup | Entire runs exact | Runs with video differences | Exact frames | Differing pixels |
| --- | ---: | ---: | ---: | ---: |
| `9676eca` initial sweep | 576 | 418 | 687,295 | 118,943,939 |
| `f2370ce` held OAM row and explicit controllers | 575 | 419 | 687,600 | 88,236,304 |
| `cff2e06` Camerica, MMC1 and empty RAM sockets | 579 | 415 | 688,438 | 71,757,612 |
| `d14191b` early PPUSCROLL write | 576 | 418 | 687,249 | 71,779,694 |
| `5d17d73` rendering port, OFETCH and PAL refresh | 574 | 420 | 687,264 | 71,523,369 |
| `2d7fc98` attribute and scroll latches during PPUDATA | 574 | 420 | 687,142 | 71,525,497 |
| `41874c5` OAM strobe, emphasis and MMC1 pins | 574 | 420 | 687,084 | 71,525,807 |
| `46f5039` live pre-render row decoder | 573 | 421 | 687,105 | 71,525,433 |
| `5c875f0` interrupted evaluation and split counter | 574 | 420 | 687,108 | 71,524,203 |

The last four runs each used 52 slices. All 995 indices, cartridge checksums, mappers, regions, paths and frame counts matched. Seven rows changed in the sixth run, detailed in [changed fields](#changed-fields-after-the-rendering-port-correction). In the seventh run 32 entries had fewer differing pixels and seven had more. The strict reference totals include differences on which the gate replay agrees with GameCom. No comparison skips the first pixel or discards emphasis bits.

Four entries changed in the eighth run. The two Dizzy dumps had 261 and 288 fewer differing pixels. Maxi 15 had 47 more. Goal! was previously exact and now differs at 128 pixels on frame 422. Stock PPUSim differs on the eight bytes at $40. The [isolated bitline experiment](#isolated-bitline-experiment) matches the full frame, including OAM. This sweep precedes the evaluation counter changes at `ad96137`.

Only two rows changed in the ninth run. Paperboy went from 288 differing pixels on frame 405 to all 720 frames exact. Baseball went from 1,038 differing pixels on four frames to 96 on two. The remaining 46 pixels on frame 3 and 50 on frame 202 occur during palette writes. All 720 RAM snapshots matched. Stock PPUSim agrees with GameCom on both complete frames (`make -f apps/nes/Makefile evaluation-fields`). See the [interrupted evaluation replays](#interrupted-evaluation-replays) for the three frames that changed.

Between the first two passes, fifteen entries changed. Lode Runner accounts for 30,706,707 fewer differing pixels after the controller correction. RC Pro-Am 2 became exact. Arch Rivals and Quattro Arcade each gained one differing frame. See the [sprite memory checks](#sprite-memory-across-rendering-gaps) for those two cases. The third pass changed ten entries. Stunt Kids, Sky Kid, Rainbow Islands (Europe) and Super Spy Hunter became exact. The Tengen Indiana Jones release still disagrees on two frames with 207 pixels instead of 205. All other changes reduced the pixel counts. The third pass resumed after 75 complete entries per shard following a truncated output file. All 995 indices, paths, CRCs, regions and mapper numbers were checked against the preceding run.

The fifth pass used 52 slices. All 995 identities and frame counts agree with the fourth pass. Fifteen entries changed. Both Digger releases now match throughout. Four PAL runs gained differences, detailed under [PAL refresh](#sprite-dma-and-pal-refresh). Five entries had fewer differing pixels and ten had more.

The fourth pass used 40 checked slices of up to 25 entries. All indices, CRCs, mappers, regions and paths match the third pass. Eighteen entries changed, adding 1,189 differing frames and 22,082 differing pixels overall. Three formerly exact runs now differ (Kid Kool, Arkanoid and Toxic Crusaders). The two largest increases came from Little Ninja Brothers (+9,379) and The Adventures of Bayou Billy (+7,236). See the [gate comparison](#early-ppuscroll-write) for the tested bus timing assumption.

- 1943 frame 4 differed by 58 pixels starting at (23,94) during a palette write. All 61,440 samples matched unmodified PPUSim with one lead field and delay 1.
- Gun Nac frame 7 first diverged after the taken branch at $E56D. GameCom executed the target at $E56A before entering the NMI handler. The unmodified comparison matched 578 of 720 frames. An isolated [branch polling](#independent-cpu-checks) experiment in the reference made all 720 match.
- Rolling Thunder frame 40 also diverged on a taken branch at $FA08. The same experiment made all 720 RAM snapshots match and improved video from 154 to 486 exact frames. That leaves 14,507 different pixels.

### Reset and power in movies

The [startup sequence](../../consoles/nes/core/startup.omg) and [console](../../consoles/nes/core/console.omg) distinguish a front-loader reset from a fresh power-on. [Host checks](../../tests/nes/system.omg) cover stack reads without writes, a seven-cycle reset sequence, retained RAM, DMC output, cartridge battery memory, movie editing and seeks crossing commands on frames 31 and 61. The model uses [CPU reset measurements](https://www.nesdev.org/wiki/CPU_power_up_state) and [PPU reset measurements](https://www.nesdev.org/wiki/PPU_power_up_state). A frame command models a reset pulse with deterministic release timing. Reset-sensitive multicarts, RAM decay and arbitrary button hold durations remain unverified.

In a copy of the 493-input MediaMagnet tape I changed the command on frame 141 to 1 and on frame 331 to 2. FM2 and the converted GCM 7 produced SHA-256 `1657ee10aa8385f43423b19c79abc628355989b66c420fcdb7d3680577c55783`. The exported FM2 matched 493/493 reference pictures. [FM2](https://fceux.com/web/help/fm2.html) applies commands at frame start. This [Mesen revision](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Core/Console.cpp) processes queued reset requests after the next frame. Calling retro_reset at the target frame gave 477/493 exact. The adapter queues the request before the preceding run so the chips reset at the specified boundary. Power uses synchronous cartridge reload. No compared picture or controller input is shifted or skipped.

### Vs. UniSystem comparison

With the same libretro build and `build/MesenDB.txt`, run `make -f apps/nes/Makefile vs-oracle MESEN=build/mesen REFERENCE="$lib"`. The [adapter](../../tests/nes/oracle/libretro.c) routes coin edges through the front-end's L2 and R2 inputs. This Mesen revision turns each edge into a four-frame pulse. The comparator rejects other pulse widths, service, nonzero switch settings, subframe events and gun inputs. Studio accepts those inputs in GCM 8.

| Input | Exact frames | Total frames | Differing pixels |
| --- | ---: | ---: | ---: |
| [Vs. Super Mario Bros.](../../tests/nes/tapes/coin.gcm) | 600 | 600 | 0 |
| [Vs. Platoon](../../tests/nes/tapes/platoon.gcm) | 1,561 | 1,561 | 0 |
| [Vs. Gradius](../../tests/nes/tapes/gradius.gcm) | 1,559 | 1,561 | 92 |

The target exits unsuccessfully for Gradius. At frame 404 the first difference is at (234, 29) during a write of $00 to $3F00. At frame 601 it is at (235, 235) during a write of $2F to $3F00. The two fields differ at 56 and 36 positions respectively. The [trace reporter](../../tests/nes/oracle/difference.omg) shows the latest PPUADDR and PPUDATA writes alongside PPUMASK writes and PPUDATA reads. Raw reference output precedes the RGB decoder.

### Open discrepancies

- **Super Mario Bros. 2, PAL** differed on frame 5 at 70 positions. The palette timing change also introduced 63 differences on frame 11 of **Super Mario Bros. 3, NTSC**. Both fields agree completely with the pin replay below.
- **Super Mario Bros. 3, NTSC** also differed on frame 202 by 131 pixels during palette updates. Instruction traces first diverged at a same-page taken branch interrupted by NMI on frame 24. GameCom defers the interrupt by one instruction for an edge during the displacement fetch. The independent transistor probe below supports that behavior. Before the palette timing change, a separate experimental Mesen build changing only the NMI poll for these branches matched all 720 NTSC frames. That experiment is excluded from the table.
- **Super Mario Bros. 3, PAL** differed on 29 frames. Frame 202 differs at 64 pixels. The earlier two pixels on frame 9 now agree after separating background visibility from fetch timing. The remaining 28 frames differ at the left edge of scanline 194, 11 by eight pixels and 17 by two. The latter 17 appeared after correcting the rendering-time PPUDATA strobe. Each follows a read on line 193, dot 321, with v=$0B00. The comparison went from 707/720 frames before the strobe correction to 690/720, then 691/720 after the background gate correction. See the gate comparison below for why we changed it. Hardware capture is still needed to establish the correct values.
- **Metroid, NTSC** differed at x=139, 142 and 143 on scanline 4 of frame 412. Background rendering resumes partway through a tile. The reference retains a raw nametable byte as a pattern address during the transition. GameCom uses the tile latch and individual address lines. The mask restart probe below checks the latch sequence at the same dot and scroll address with synthetic memory. The three pixels still differ after correcting fetch startup and attribute loading. The longer pin replay below agrees with all 256 colors on this line, including those three positions. The CPU timing and initial memory snapshot still come from GameCom.
- Other spot checks also showed discrepancies, including transitions in Deathbots, Shinobi, Super Spike V'Ball / Nintendo World Cup and the European 3-in-1 cartridge. The strict suites above are not a catalog-wide accuracy percentage.

### Cartridge headers

Studio and the session loader use [the same inspection path](../../apps/nes/host/cartridge/wiring.omg). The [header tests](../../consoles/nes/core/tests/board_tests.omg) check [NES 2.0](https://www.nesdev.org/wiki/NES_2.0) exponent sizes, missing sockets returning open bus, 12-bit mapper IDs, CNROM variants, MMC6 memory, oversized exponents and console type rejection. A synthetic UxROM image with PAL and Four Score metadata overrides a legacy database record for the same PRG and also boots in forced NTSC. Four local images with a literal Ni0330 trailer in bytes 10–15 mimic the extended format marker. Recognizing this legacy trailer allows all four to run 720 frames on mapper 1 without changing their files. This is a compatibility observation for those dumps.

### Discrete board writes

[Board identification](../../apps/nes/host/cartridge/wiring.omg) uses the [submapper conflict setting](https://www.nesdev.org/wiki/Submapper) for UxROM, CNROM and AxROM and respects explicit database overrides. When the ROM remains enabled, the write samples the **previous** bank before changing any mapping. The [host test](../../tests/nes/system.omg) executes the same LDA and STA sequence twice. The CPU writes $03 while ROM contains $01 at $8008. With ROM enabled the latch and selected bank are 1, otherwise both are 3. The CPU retains $03. The two starts produce distinct movie identities even though the file and PRG checksum are identical. This is a digital AND model. It does not measure analog bus voltages.

### Empty work RAM sockets

[Board identification](../../apps/nes/host/cartridge/wiring.omg) distinguishes missing size information from explicit zero work and save RAM. The [host check](../../tests/nes/system.omg) boots a synthetic UxROM image through the same loader twice with only work RAM capacity changed. It writes 42 to $6000 and 88 to internal memory. A read from $6000 returns 42 with RAM and 88 with an empty socket. The latter leaves the backing array unchanged. Separate checks cover missing fields, battery conflicts, trainers and distinct recording identities.

### Sunsoft FME-7

The [command 8 window](https://www.nesdev.org/wiki/INES_Mapper_069) at $6000 can drive ROM even on a board with no RAM. [Native and Psi tests](../../consoles/nes/core/tests/sunsoft_tests.omg) cover an empty socket, the 6264 enable input, mirrored 2 KiB RAM and a 32 KiB chip with two additional address lines. The latter two lack the 6264 positive enable pin. The bank outputs still change while RAM is selected. Unspecified legacy wiring defaults to one 8 KiB chip.

Batman – Return of the Joker (03EC46AF, 8 KiB RAM) and Mr. Gimmick (A713DD30, empty socket, PAL) retained their 1,200-frame Studio digests with the board database. The explicit layout is included in new tape identities.

### Sunsoft 5B sound

[The PSG](../../consoles/nes/core/audio/sunsoft_audio.omg) runs on the CPU clock. [The register descriptions](https://www.nesdev.org/wiki/Sunsoft_5B_audio) and [noise measurements](https://forums.nesdev.org/viewtopic.php?p=236745) inform the tone, 17-bit noise and envelope counters. [Core tests](../../consoles/nes/core/tests/sunsoft_tests.omg) exercise all 16 shapes, phase changes during muted output, the address port's high nibble, and period changes. [The checkpoint test](../../tests/nes/psg.omg) saves at clock 1,961, advances 18,000 clocks, clears the PCM buffer and alters the envelope. After restoring it requires all 483 samples to match.

Both local mapper 69 images have FME-7 records. They retain the previous digests. FME-7 and 5A records disconnect the PSG. Unidentified mapper 69 images expose the 5B ports, since the basic header does not distinguish these chips. The current logarithmic curve uses 1.5 dB steps and [an estimated peak of +8 dB](https://forums.nesdev.org/viewtopic.php?p=225173) per channel relative to an APU pulse. There is no model of the cartridge amplifier's compression or measurement of analog output on a physical board.

### MMC1 serial writes and nametable selection

[MMC1 pin 16](https://www.nesdev.org/wiki/MMC1_pinout) selects CIRAM A10. The [serial port](../../consoles/nes/core/cartridge/mappers/mmc/mmc1.omg) starts with a deterministic control value of $0C. Its low two bits drive mirroring even with a contradictory legacy four-screen flag. [Consecutive writes](https://www.nesdev.org/wiki/INES_Mapper_001) inhibit serial data while leaving the reset input live. The [CPU test](../../consoles/nes/core/tests/mmc1_tests.omg) runs RRA absolute,X twice. With carry clear the $02 write shifts once and the following $01 is ignored. With carry set the second write is $81 and clears the shift register.

On [SEROM, SHROM and SH1ROM](https://www.nesdev.org/wiki/Submapper), CPU A14 connects directly to the 32 KiB PRG ROM. Selecting NES 2.0 mapper 1, submapper 5 keeps PRG fixed across serial transfers while CHR and CIRAM change normally. A 32 KiB size alone cannot distinguish a switchable board. The database correction requires matching chip sizes, a submapper declaration and an empty RAM socket. This changes the effective board identity for affected movies. Preserve the original database and emulator revision for older recordings.

The [MMC1A fixed-bank experiment](https://forums.nesdev.org/viewtopic.php?t=23619) describes the alternate function of bit 4 at $E000. Mapper 155 leaves RAM enabled and can drive PRG A17 from bit 3 even in a fixed window. The [native and Psi tests](../../consoles/nes/core/tests/mmc1_tests.omg) put distinct values on the two address lines and compare WRAM writes against mapper 1. The local collection has no mapper 155 entry, so coverage here is synthetic.

On [SUROM, SOROM and SXROM](https://www.nesdev.org/wiki/INES_Mapper_001), the upper CHR outputs can feed PRG A18, RAM chip select or RAM address lines. The [MMC1 tests](../../consoles/nes/core/tests/mmc1_tests.omg) switch into 4 KiB mode with PPU A12 already high, change the signal without another serial write, and return to 8 KiB mode. The [host test](../../tests/nes/battery.omg) covers SOROM with one 8 KiB volatile chip and one 8 KiB battery-backed chip (NES 2.0 byte 10 = $77). Only the backed chip survives a tape power event, save and reload.

Run `make -f apps/nes/Makefile sxrom-fields` to compare seven fields from five SUROM and SOROM games. The 1,200-frame Studio digests for all five stayed unchanged. Genghis Khan disagreed with Mesen on 9,036 samples across 102 fields in the 720-frame run. On frames 250, 254 and 451 all samples agreed with PPUSim given GameCom's CPU bus activity. That leaves the source of the bus activity, including the CPU RAM differences, unresolved.

For the local Demon Sword image (57c12280), the legacy header begins with flags $18 and a DiskDude trailer. Correcting the nametable wiring reduced the 720-frame mismatch from over six million pixels to 5,907. Run `make -f apps/nes/Makefile mmc1-fields` after the gate setup. On frames 214, 268 and 378 all 184,320 nine-bit samples matched unmodified PPUSim. The [driver](../../tests/nes/ppu/ports.omg) derives write intervals from M2 timing, replays serial writes and checks the shift register and all four completed registers at every field boundary.

### NES-EVENT

Run `make -f apps/nes/Makefile event-replay event-fields` with `EVENT_ROM` pointing at the 1990 competition cartridge (CRC32 0B0E128F) and `EVENT_DB` at the board database. The [1,800-frame tape](../../tests/nes/tapes/event.gcm) presses Start on **controller two** on frame 181 and moves right with controller one from frame 901. It reached World 1-1. Of 1,800 video frames, 1,798 agreed with Mesen. The remaining 267 raw samples differed around palette updates on frames 16 and 184. The one CPU RAM difference was at $0230 on frame 802 and cleared the following frame. PPUSim matched all 61,440 pixels on each of frames 16, 184, 802 and 1,800, with a one-field lead and MMC1 serial writes replayed from the bus.

The [board decoder](../../consoles/nes/core/cartridge/mappers/mmc/nes_event.omg) follows [Kevin Horton's circuit notes](http://kevtris.org/mappers/nes_custom/NES_EVENT.html) and the [A12 and PRG A14 connections](https://www.nesdev.org/wiki/NES-EVENT). The lower EPROM's high bank lines stay locked until the first timer reset edge. The IRQ gate tests counter bit 29 and the selected bits in 25 through 28 on every M2. [Synthetic tests](../../consoles/nes/core/tests/nes_event_tests.omg) start near each switch setting's first assertion, check IRQ deassertion as the counter continues, and exercise timer reset and wraparound. The default has all switches open. No physical counter trace or lockout chip reset has been verified.

### Bandai FCG

[Mapper 16](https://www.nesdev.org/wiki/INES_Mapper_016) has two register decoders. FCG-1/2 writes below $8000 change the live IRQ counter. LZ93D50 writes above it change a reload latch. Submapper 0 permits either range. [Mapper 159](https://www.nesdev.org/wiki/INES_Mapper_159) uses the latter with a 128-byte [X24C01](https://doc.xdevs.com/doc/xDevs.com/K1801/X24C01SM-3.5.pdf). The [bus tests](../../consoles/nes/core/tests/bandai_tests.omg) also cover the 256-byte [24C02](https://www.microchip.com/en-us/product/24LC02B), separate address phase, repeated START, acknowledgement, sequential reads and page wrap. The EEPROM starts erased. Page data becomes durable at STOP and the chip refuses new requests for an estimated 5,369 CPU cycles. This approximates a 3 ms program time. It does not model incomplete programming at power loss. [Rewind](../../tests/nes/rewind.omg) tests a checkpoint partway through a byte and power cycling with a programmed cell.

`make -f apps/nes/Makefile bandai-replay` checks the [input movie](../../tests/nes/tapes/bandai.gcm) and its byte-identical re-export. Dragon Ball Z, Kyoushuu! Saiya Jin (English 1.1, CRC 27B9CBAB) reaches dialogue at frame 1,800. The older iNES header says 16. The database specifies 159. Mesen initializes the device with $00, giving a CPU RAM discrepancy at $004D from frame 3. Supplying a zero-filled 128-byte GameCom seed along with a movie bound to that seed resolved every RAM difference. The video result stayed at 1,767 exact frames and 74 differing pixels. The [oracle](../../tests/nes/oracle/main.omg) accepts `ROM MOVIE --db --details --seed FILE` for this comparison. The seed is applied only to GameCom.

All 74 disputed pixels agree with unmodified PPUSim. `make -f apps/nes/Makefile bandai-fields` still fails on each of the 33 fields at (0,0), where the chip model returns $0F and GameCom returns $13. No other pixels or memory contents differ. The [separate settling experiment](#first-dot-on-scanline-zero) matches all 2,027,520 samples with `make -f apps/nes/Makefile bandai-settling`. Neither run independently verifies the mapper IRQ signal or its effect on the CPU.

The library scan accepts 3,304 of 3,537 images. The six additional files include conversions. Five poll a controller within 720 frames. A trainer on Dai Maou Fukkattu redirects interrupt vectors to $7000 and $701D. The 512-byte trainer window is writable independently of the register decoder. The Shen Long no Nazo conversion still fails to poll. Its trainer writes $4800 and $4810 outside either chip's documented ports. The translation with CRC CEC78D89 lacks the database correction and has no EEPROM declaration. Only 11 of its first 720 frames match Mesen.

### Front Fareast Magic Card

The [mapper 6 play-mode implementation](../../consoles/nes/core/cartridge/mappers/ffe/magic_card.omg) accepts power-of-two PRG sizes from 32 to 256 KiB and up to 32 KiB CHR. Legacy iNES selects [banking mode 1](https://www.nesdev.org/wiki/INES_Mapper_006). A database row or NES 2.0 header can select a different latch. The [register tests](../../consoles/nes/core/tests/magic_tests.omg) check switching across the 8 KiB boundary in CHR RAM, latch selection, register banking, mirroring, write protection, IRQ acknowledgement and unfiltered PA12 edges. The loader treats Magic Card RAM as volatile. Honoring the battery flag of the donor game instead had suppressed the database banking mode and locked four local conversions.

A trained image starts with an original 21-byte handoff in scratch RAM. The CPU inhibits APU frame IRQs, waits for two vblank flags, calls $7003 and jumps through the current reset vector. This represents a copier that has already loaded the image. It approximates the duration and CPU state at BIOS handoff. A reset pulse skips the trainer. Without the wait, Air Fortress missed its NMI enable before the PPU reset clamp released. Without IRQ inhibition, Abadox executed CLI with a pending frame IRQ and repeatedly entered its interrupt handler.

Run `make -f apps/nes/Makefile magic-replay` to check the 720-frame [Air Fortress tape](../../tests/nes/tapes/magic.gcm) and byte-identical export. `make -f apps/nes/Makefile magic-fields` checks all pixels, sprite memory, CHR and nametables on frames 180, 202 and 720 with one lead field each. All three passed. With mapper 6 enabled the database-backed inventory accepted 3,272 of 3,537 files. Of 124 mapper 6 files, 120 fit this decoder. Two have 160 KiB PRG and two declare larger CHR. Running each of those 120 accepted images for 720 idle frames on the local arm64 machine produced 216–514 fps without a CPU jam. Bloody Warriors had a single color in the last frame. Final Fantasy 2 never polled a controller. These are observations of the local conversions, insufficient to establish correct gameplay.

The [Super Magic Card](https://www.nesdev.org/wiki/Super_Magic_Card) GUI, disk interface, and loading into writable PRG are outside this play-mode model. The [cold handoff](../../consoles/nes/core/cartridge/mappers/ffe/magic_boot.omg) copies preloaded pattern data into writable memory on power-up. Soft reset preserves that memory. File length is independent of the write-enable pin.

[Mapper 17](https://www.nesdev.org/wiki/INES_Mapper_017) boots with the last four 8 KiB program banks and $4500 set to $47. The CPU jumps to the trainer's first byte at $7000, $5D00, $5E00 or $5F00 according to submapper. The tests include a trainer spanning scratch and work RAM, reads that switch the MMC4-style pattern latches after the data is sampled, and aliases between nametables and pattern pages at the top of the 256 KiB RAM. Initial CHR pages 0–7 are an assumption. The 4M decoder retains its PRG registers on upper-ROM writes. Changing them on an INC at $FF82 switched out the executing code in Famicom Jump 2. Its later startup is still unresolved.

The loader accepted 3,298 of 3,537 entries with this change. Of the 26 accepted mapper 17 images, 20 reached 720 idle frames without a jam. Fourteen polled a controller and thirteen had more than one color at the last frame. Six jammed, including Battle Fleet and two Wing of Madoola files. The Battle Fleet trainer jumps into a PLA/RTS sequence without a matching subroutine call. The Satomi Hakkenden file has a header/database size conflict and was excluded. No per-title entry point overrides are used.

Run `make -f apps/nes/Makefile super-replay super-fields` with the local Doki! Doki! Yuuenchi conversion. The [720-frame input tape](../../tests/nes/tapes/super.gcm) round-trips exactly. Frames 180, 202 and 452 agree with the unmodified gate model on every sample, memory and final mapper state. The additional check `make -f apps/nes/Makefile super-fields SUPER_FRAMES=720` fails on the origin pixel, which matches with the [decoder experiment](#first-dot-on-scanline-zero).

### Namco 129 and 163

[Mapper 19](../../consoles/nes/core/cartridge/mappers/namco/namco163.omg) decodes the [N163 register windows](https://www.nesdev.org/wiki/INES_Mapper_019). Writes to $E800 change the two pattern table enables immediately. Banks $E0–$FF can address the same two CIRAM pages through pattern and nametable addresses. The [tests](../../consoles/nes/core/tests/namco_tests.omg) exercise aliasing, read-only pages, the 15-bit saturating counter, interrupt acknowledgement, all four write protection bits and the $4800 pointer wrap. The [battery test](../../tests/nes/battery.omg) checks both 128-byte and 8,320-byte file layouts, power retention, replay hashing and loading an explicit seed. A bare iNES header leaves the external 8 KiB installed. NES 2.0 and explicit database fields can remove it.

The [DAC](../../consoles/nes/core/audio/namco_audio.omg) updates one channel every 15 CPU clocks, starting at $78 and working down through the enabled channels. Each update writes the phase back into chip RAM. The waveform sample drives the output until the next update. [Submapper gain](https://www.nesdev.org/wiki/Namco_163_audio) uses the middle of each published range, with submapper 4 as the default estimate. The divider starts at zero. Intra-slot RAM contention, the special $F000 debug output, random startup state and analog output have no physical validation here. Sound tests use synthetic register values.

With mapper 19 the inventory accepts 3,152 of 3,537 images. There are 337 unsupported layouts, 44 length failures, three board size conflicts and one unreadable file. Nine local mapper 19 files ran for 720 frames at 251–771 fps with no input. Two Kaiketsu Yanchamaru 3 hacks never polled the controllers and ended at PC $C67B. Those runs do not establish playability.

The Splatter House 1.0 translation matches Mesen on 720/720 video frames with three different CPU RAM snapshots. `make -f apps/nes/Makefile n163-replay` checks the [1,800-frame movie](../../tests/nes/tapes/n163.gcm) and byte-for-byte export. `make -f apps/nes/Makefile n163-oracle REFERENCE=/absolute/path/to/library` fails on the same 24 pixels as the 2.0 translation below, with five unequal RAM snapshots. `make -f apps/nes/Makefile n163-fields` matched all 1,474,560 pixels on the disputed fields with one lead field each and no final memory deltas. The matching video does not identify the physical board. [Splatter House initializes the N163 registers even on a 340](https://www.nesdev.org/wiki/INES_Mapper_210).

### Namcot 175 and 340

[Mapper 210](../../consoles/nes/core/cartridge/mappers/namco/namco210.omg) starts with the last 8 KiB fixed and zeroes in programmable banks. Initial latch values are an assumption. [Register tests](../../consoles/nes/core/tests/namco_tests.omg) cover the 175 RAM gate and 2 KiB aliasing, 340 mirroring, PRG and CHR widths, and writes to absent registers. The 175 has synthetic coverage only. For the 340, [NESdev](https://www.nesdev.org/wiki/INES_Mapper_210) lists $E000 modes 2 and 3 as upper single screen and horizontal. The pinned Mesen implementation reverses those two. GameCom follows the documented order pending hardware measurements.

Both local Splatter House translations declare mapper 19. With the board database, D0C50F17 (2.0) selects 210 submapper 2. The other CRC, 4F2F88F1 (1.0), retains its header. The inventory at this step accepts 3,143 of 3,537 layouts, with 346 unsupported, 44 length failures, three board size conflicts and one unreadable file.

The standard 720-frame run of D0C50F17 matched Mesen on every pixel. Three CPU RAM snapshots differed. With one lead field, PPUSim matched frames 202, 402 and 720, including 20, 19 and 33 mapper writes. Run `make -f apps/nes/Makefile namco-replay` for the longer [gameplay tape](../../tests/nes/tapes/namco.gcm) and byte comparison. Override `NAMCO_ROM` and `NAMCO_DB` as needed. With the pinned reference, `make -f apps/nes/Makefile namco-oracle REFERENCE=/absolute/path/to/library` reports five different RAM snapshots and 24 different pixels across 1,800 frames and exits nonzero. Each disputed field has one difference on scanline 95, starting on frame 1,675.

Run `make -f apps/nes/Makefile namco-fields` to replay all 24 disputed fields against unmodified PPUSim, each with one lead field. All 1,474,560 pixels matched GameCom. Both fields in each run agreed on strobes and final memory. This reuses the CPU bus schedule and cartridge logic, so the source of the Mesen disagreement remains open.

### Irem G-101

[Mapper 32](../../consoles/nes/core/cartridge/mappers/g101.omg) has two programmable 8 KiB PRG windows and eight 1 KiB CHR windows. [G-101 register decoding](https://www.nesdev.org/wiki/INES_Mapper_032) allows mode changes without rewriting the first bank. [Major League](https://www.nesdev.org/wiki/Irem_G-101_pinout) ties CIRAM A10 high. The [submapper 1](https://www.nesdev.org/wiki/Submapper) case has synthetic coverage only.

Before the PPUSCROLL timing change, Kaiketsu Yanchamaru 2, translation 1.01 (b1a416ce), matched 613 of 720 frames with unmodified Mesen. The separate CPU timing experiment matched all frames and all boundary RAM snapshots. With the original constant-data pin driver, unmodified PPUSim differed on 70 pixels in frame 212 and nine in frame 213. At frame 720 it agreed on all 61,440. The gate replay used one lead field and delay 1. Frame 213 differences are all two X coordinates before the recorded dot of a first PPUSCROLL write.

#### Early PPUSCROLL write

On an NTSC 2C02 the [first $2005 write](https://www.nesdev.org/wiki/PPU_glitches) briefly exposes the previous CPU bus value. The [clock driver](../../consoles/nes/core/clocking.omg) allows the strobe to open one dot before the data settles. The mux can select a transient fine X and the dot 257 horizontal reload can sample the transient coarse X. The [instruction tests](../../consoles/nes/core/tests/video_tests.omg) execute STA $2305. The high operand $23 drives fine X 3 and coarse X 4, then $19 drives fine X 1 and coarse X 3. Three instruction alignments bracket dot 257.

Run `make -f apps/nes/Makefile scroll-fields`. The [pin replay](../../tests/nes/ppu/ports.omg) presents the preceding bus byte for eight half master clocks on $2005 writes. This is a phase assumption shared with the core. PPUSim implements the register latches and video pipeline independently. With that stimulus and the old core, fields 212 and 213 differed by 88 and seven pixels respectively. Both now agree at every sample. The default Mesen comparison fell to 595/720 exact frames and the separate CPU timing experiment to 601/720 with all RAM snapshots identical. The timing experiment still differs on exactly 88 and seven pixels on those two fields. A physical capture would test the assumed data transition. PAL and RGB timing are unchanged.

Run `make -f apps/nes/Makefile retail-scroll-fields` for five NTSC entries that changed in the 720-frame sweep. The first changed fields tested in Kid Kool (40), Arkanoid (213), Toxic Crusaders (406), Little Ninja Brothers (253) and The Adventures of Bayou Billy (15) matched all 307,200 gate samples with one lead field each. The two mapper 4 captures include 265 and eight writes respectively. A separate 3-D Battles of World Runner capture at 215 agreed at the disputed scroll pixels and failed at (0, 0).

### Camerica BF9093 and BF9097

[Board pinouts](https://www.nesdev.org/wiki/Camerica_BF909x_pinout) distinguish hardwired BF9093 mirroring from the BF9097 output that drives CIRAM A10. Both select a 16 KiB PRG bank at $C000–$FFFF and have no PRG RAM. The [mapper tests](../../consoles/nes/core/tests/board_tests.omg) write to both ends of the lower register range and check independent PRG and nametable addresses. Use the board database for legacy Fire Hawk images. Without a database match, [mapper 71](https://www.nesdev.org/wiki/INES_Mapper_071) defaults to fixed mirroring. NES 2.0 submapper 1 selects BF9097 directly. This changes the movie identity for database-resolved mapper 71 cartridges.

On the 720-frame script, Ultimate Stuntman first differed at (0,46) on frame 47 before the fix. After the fix 719 frames match unmodified Mesen. Six pixels differ on frame 337. The Fantastic Adventures of Dizzy (38fbcc85) first differs on frame 280 instead of frame 11, with 440 exact frames. The separate CPU timing experiment raises that to 641. Fire Hawk differs by eight pixels on frame 397.

Run `make -f apps/nes/Makefile camerica-fields` with the database installed. All 307,200 samples on those five fields agree with unmodified PPUSim, including the residual six and eight pixels. Four lead fields include the starting PPUADDR writes for CHR RAM transfers in Ultimate Stuntman 47 and Dizzy 11 and 280. With only one lead, the first transfer continues from an unknown address. The gate test replays CPU writes through the shared mapper code and cannot establish the wiring independently.

### Additional board checks

With the board database enabled, 720 frames each of StarTropics, StarTropics II, Romance of the Three Kingdoms II and Tecmo Super Bowl matched unmodified Mesen, as did the seven MMC5 tests. Genghis Khan matched 618/720. On frame 29 a taken branch at $C489 postponed interrupt entry in GameCom. In a separate experiment the modified reference with early branch polling matched 720/720. This does not change the unmodified comparison. The new [RAM wiring tests](../../tests/nes/system.omg) exercise MMC6 mirroring, half-bank permissions and 1/16/32 KiB round trips. Chip selection is based on [MMC5](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Core/MMC5.h), [MMC1](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Core/MMC1.h) and [MMC6](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Core/MMC3.h) board layouts.

### MMC2 and MMC4 pattern latches

```sh
make -f apps/nes/Makefile latch-replay
make -f apps/nes/Makefile latch-oracle
```

Each target uses [Punch-Out!!](../../tests/nes/tapes/punch.gcm) (US payload CRC32 be939fce) and [Fire Emblem Gaiden](../../tests/nes/tapes/gaiden.gcm) (translation 467fe41e). Override `PUNCH_ROM` and `GAIDEN_ROM` for different paths to the same images. Both tapes round-tripped byte for byte. Both matched unmodified Mesen for 1,800/1,800 frames, through the ring entrance and village scene respectively. The replay checks include audio. The independent comparison covers only video.

The local Punch-Out!! file sets the four-screen bit and contains a DiskDude! trailer. Letting that bit override the cartridge's CIRAM A10 output caused 680,205 different pixels in the first 720 frames, starting at (160,24) on frame 630. Routing A10 through the mapper on both board families gave zero differences. Neither the image nor the rendered output needs a correction.

The [board tests](../../consoles/nes/core/tests/board_tests.omg) distinguish the lower-table row decoding of [MMC2](https://www.nesdev.org/wiki/MMC2) and [MMC4](https://www.nesdev.org/wiki/MMC4). They also check the data returned on the triggering read, independent latches, fixed and switchable PRG banks, mirroring, and the MMC2 empty PRG RAM socket. The initial FE selections follow [Mesen's initialization](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Core/MMC2.h). Their physical power-on values remain unverified.

### Konami VRC2 and VRC4

Run `build/oracle/omega-program "$REFERENCE" "$ROM" --db --details` for a single image with GameCom's `build/MesenDB.txt` enabled. Omit `--db` to exercise its header alone. The reference reads the original image. Both programs may make different assumptions about ambiguous legacy headers.

[Register tests](../../consoles/nes/core/tests/vrc_tests.omg) exercise [address pin pairs and CHR wiring](https://www.nesdev.org/wiki/VRC2_and_VRC4), the serial pin, PRG swap, work RAM selection and the [CPU-clocked interrupt divider](https://www.nesdev.org/wiki/VRC_IRQ). Tests cover 114, 114 and 113 CPU cycles between successive prescaler pulses, direct counting, reload and acknowledge. Explicit NES 2.0 and database submappers select one pin pair. Legacy mapper 23 with no declared RAM combines pin pairs and allows the [VRC2b serial bit](https://www.nesdev.org/wiki/NES_2.0_submappers). This compatibility assumption does not identify the physical board.

In the local Gryzor alternate 90a25fe3, CPU traces first diverged at $F871 in frame 3. After a write of 1 the serial output should drive D0 while the high bits retain the bus value. Reading $60 instead of $61 eventually caused a CPU jam. With D0 wired, the full instruction trace of frame 3 matched an explicit mapper 23 submapper 3 run.

At `7f07342` with metadata enabled the two Wai Wai World translations, Getsufuu Maden, Boku Dracula Kun and three Gryzor images matched unmodified Mesen at 720/720 frames each. TwinBee 3 (bdf1307c) matched 670/720 with 11,642 differing pixels starting at (59,192) on frame 342. These results cover local translations only.

On frame 685 the second PPUADDR write at dot 327 on line 194 gives $2AA1 during ALE at dot 329 and $24A1 during /RD at dot 330 in PPUSim. The external latch holds only the low byte. Sampling the high lines at read time in [the fetch logic](../../consoles/nes/core/video/background.omg) resolves the eight mismatches at (8..15,195). With this change at `bc805b2`, unmodified Mesen matches 645/720 with 11,858 differing pixels, and the separate JSR experiment matches 691/720 with 232 differing pixels. The first difference in that experiment is at (8,195) on frame 409.

Run `make -f apps/nes/Makefile vrc-fields` after the gate setup below. Override `VRC_ROM` with an absolute path. The strict check replays frames 342, 409, 685 and 720 against unmodified PPUSim. The probe consumed 32, 48, 48 and 44 mapper writes respectively. One pixel differed at (0,0) in each frame. The strict target exits nonzero. The separate `make -f apps/nes/Makefile vrc-settling` experiment below agreed at all 245,760 positions. The assumed M2 edge and one half master clock memory delay are model parameters. These comparisons reuse the CPU's write schedule and cannot establish whether the CPU executed the right instructions.

### Konami VRC6

[Konami's board wiring](https://www.nesdev.org/wiki/INES_Mapper_026) selects two CPU pin orders. Mapper 26 swaps A0 and A1 for banking, IRQ and [audio](https://www.nesdev.org/wiki/VRC6_audio). The [register tests](../../consoles/nes/core/tests/vrc6_tests.omg) exercise both layouts, CHR pairing, ROM and CIRAM nametables, the RAM gate, divider scaling, halt, pulse phase, ramp overflow and reset. Audio gain is an estimate. Analog mixing and the power-on phase have no hardware capture here. Mapper 26 has synthetic coverage only.

Use the local Akumajou Densetsu translation with payload CRC32 `3cd832f8`. Set `VRC6_ROM` to override the default path.

```sh
make -f apps/nes/Makefile vrc6-replay
make -f apps/nes/Makefile vrc6-oracle REFERENCE="$lib"
make -f apps/nes/Makefile vrc6-fields
```

The scripted 720-frame run matched unmodified Mesen on every video frame. RAM differed at 71 boundaries. The [2,312-frame tape](../../tests/nes/tapes/vrc6.gcm) enters a name, starts stage 1 and moves, jumps and attacks. It round-tripped byte for byte. The strict comparison fails on 48 pixels across four frames, with 1,434 different RAM snapshots. Changing only the reference JSR sequence reduced that to 656 different RAM snapshots but added 31 different pixels at frame 2,252. This does not explain the four original disagreements.

| Frame | Different pixels vs Mesen | Mapper writes | Different pixels vs PPUSim |
| ---: | ---: | ---: | ---: |
| 777 | 6 | 43 | 0 |
| 2,253 | 26 | 18 | 0 |
| 2,254 | 8 | 18 | 0 |
| 2,256 | 8 | 27 | 0 |

Unmodified PPUSim used one lead field and a one-half-cycle bus delay. The comparison checks all 61,440 pixels on each field. It uses GameCom CPU strobes and a second instance of its board decoder, so it cannot independently establish IRQ timing, CPU timing or the VRC6 wiring.

### First dot on scanline zero

[AccuracyCoin](https://github.com/100thCoin/AccuracyCoin/blob/main/AccuracyCoin.asm#L16060) deliberately leaves a sprite in secondary OAM. Its isolated pixel must collide with the background at X=$80 on one frame and X=$00 on the other on RP2C02. Suppressing both layers at (0,0) caused the diagnostic to fail (146/147), so GameCom retains the collision. The [core test](../../consoles/nes/core/tests/video_tests.omg) starts with the fetched sprite, steps through both lengths of the pre-render line and checks the counters, pixel and hit flag.

After the setup below, `make -f apps/nes/Makefile ppu-visibility` drives a solid background and records both field parities on RP2C02G, RP2C07 and RP2C04-0003. On line zero, [PPUSim's decoder](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/ppu.cpp#L130) runs before [VB updates](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/fsm.cpp#L186). The [clip gates](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/regs.cpp#L268) suppress both layers for an extra dot. The [probe](../../tests/nes/ppu/visibility.omg) sees background $0FFFFFFF on line zero versus $FFFFFFFF on line one.

`make -f apps/nes/Makefile ppu-settling` repeats the control, then builds an [isolated experiment](../../tests/nes/ppu/settle.patch) inside the build directory. It re-evaluates the horizontal decoder with the new VB value and lets that signal reach the transparent nVIS latch during the same phase. This changes the first background output to $FFFFFFFF. PAL still blanks the first line at the output. The default probe and the emulator do not link this experiment. A physical capture is still needed.

With the [VisualNes checkout](#ppu-transistor-check), `make -f apps/nes/Makefile transistor-visibility` checks the NTSC transistor network separately. The [external bus](../../tests/nes/transistors/bridge.cpp) drives $FF while /RD is asserted, so every fetched background pattern is opaque. The [driver](../../tests/nes/transistors/visibility.omg) enables left-edge background output and samples the horizontal visibility decoder, first latch, background opacity and four color bits. It checks horizontal counts 0 through 299 on each of lines 0, 1 and 2, after both 341-dot and 340-dot pre-render lines.

On lines 0 and 1 the visibility decoder and latch are high at counts 0–255. The opaque color $F appears at counts 2–257, spanning 256 consecutive dots. Clearing the left-edge enable in the preceding horizontal blank activates the clip gate and delays the first opaque output on line 2 to count 10. The first visible position on line zero therefore behaves like line one in this model. The test stops at the digital color signals before palette lookup. It provides no evidence about PAL or the voltage on a real composite output.

### Sprite-zero evaluation

At `bc805b2`, AccuracyCoin's [hybrid address test](https://github.com/100thCoin/AccuracyCoin/blob/main/AccuracyCoin.asm#L13978) finds its mixed $2F19 fetch on frame 3,976. The earlier code needed the second alignment and finished on frame 4,002. That timing change exposed a false sprite-zero hit during [the intentional miss](https://github.com/100thCoin/AccuracyCoin/blob/main/AccuracyCoin.asm#L18899) on frame 3,993. Secondary OAM started with $00 FF FF FF. The stale tag left by a previous successful comparison incorrectly qualified the first sprite lane. Keeping [evaluation](../../consoles/nes/core/video/oam.omg) separate from [sprite data](../../consoles/nes/core/video/sprite.omg) restores 147/147 on the earlier path and 39/39 pinned diagnostics.

Run `make -f apps/nes/Makefile ppu-evaluation` after the setup below. The [probe](../../tests/nes/ppu/evaluation.omg) blanks after a successful comparison and resumes on the pre-render line at H=30 or H=90. It samples SEV, OBJ_READ and n_SPR0_EV at H=65 and H=270 on lines 7, 261, 0 and 8. The [two latches](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/obj_eval.cpp#L124) retain the previous candidate only when rendering misses SEV. Both runs clear the hit enable at object fetch when only the second sprite is in range on line 8. The [core test](../../consoles/nes/core/tests/video_tests.omg) also exercises nonzero OAMADDR.

### PPU gate comparison

```sh
git clone https://github.com/emu-russia/breaknes.git build/breaknes
git -C build/breaknes checkout 215ab82e5ebaeab59312bbe8b38f03ea5429ce39
make -f apps/nes/Makefile ppu-probe
```

The [Omega probe](../../tests/nes/ppu/main.omg) drives [BreakNES PPUSim](https://github.com/emu-russia/breaknes/tree/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim) through a [C++ binding](../../tests/nes/ppu/bridge.cpp). It resets the PPU, forces rendering, clocks through the first vertical blank and asserts a $2007 read at each dot from 317 through 324 on line 2. It exercises one NTSC alignment and all five PAL phases with [M2 widths](https://www.nesdev.org/wiki/CPU_pin_out_and_signal_description) of 15 and 19 half master clocks. Alignment assumes the rising edge is half a master clock before the modeled CPU read.

The synthetic bus holds tile number $50, repeats $52 across the attribute page and echoes the low address byte on CHR reads. This produces stable feedback when ALE and /RD overlap. Each case compares the scroll step dot, low and high pattern bytes, read buffer, coarse X and fine Y. At dot 321 the PAL chip steps at 325 for phases 0 and 1 and at 326 otherwise. On dot 328 the fetch and read share one counter enable. See the [VRAM strobe](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/vram_ctrl.cpp) and [counter circuitry](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/tilecnt.cpp).

GameCom at `b626dc1` stepped early in all 48 cases. The revised implementation passed 48/48. This checks a digital model under a selected alignment. It cannot establish board-specific propagation delays, unstable bus feedback, or a cartridge’s actual pixels.

### RGB cabinet gates

`make -f apps/nes/Makefile vs-rgb` passes all 512 combinations of the 64 color codes and eight emphasis selections through [PPUSim's RP2C04-0003 matrix and DAC](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/video_out.cpp). The [comparison](../../tests/nes/ppu/rgb.omg) uses the simulator's 35-unit scale per DAC step. All 512 match the GameCom tap numbers. This verifies the digital selections on one revision. Actual display voltages remain unmeasured.

`make -f apps/nes/Makefile vs-fields` compares every raw sample in three frames. The cabinet input is neutral throughout the probe. All 184,320 samples matched and external RAM agreed at each checked boundary.

| Cartridge | Frame | Lead fields | Target port strobes | Gate model |
| --- | ---: | ---: | ---: | --- |
| Vs. Soccer | 180 | 1 | 280 | RP2C04-0003 |
| Vs. Gradius | 404 | 4 | 744 | RP2C04-0003 timing proxy |
| Vs. Gradius | 601 | 0 | 757 | RP2C04-0003 timing proxy |

Gradius specifies RP2C04-0001. PPUSim implements -0003. This comparison tests the palette-write timing hypothesis before color decoding. It cannot establish that the two chip revisions behave identically. Starting at frame 404 alone misses the address setup for the long PPUDATA sequence. That run yielded 53,780 differences and 744 external writes. Starting at frame 400 restores the preceding bus activity and gives 488 external writes in frame 404. The other 256 go to palette space. No changes were made to game pixels or write delays to force agreement with Mesen.

### Overlapping reads and writes

The [DMA probe](../../tests/nes/ppu/dma.omg) drives one through four consecutive NTSC reads of $2007, leaves one cycle for a DMC fetch, then reads again. It checks the CPU data pins and every TSTEP edge. With three reads starting at dot 120, the bytes are 1, 2, 2 and 3 including the resumed instruction. The first pair shares an increment at dot 123. The later pulses occur at 130 and 136. A separate trial drives a dummy read at 120 followed by a write at 123. The read and write step independently at 124 and 127. The external write stores $5A at $2C03 and the subsequent read returns 2. The [register model](../../consoles/nes/core/video/registers.omg) keeps distinct read and write delays. This also passes [AccuracyCoin's DMA checks](https://github.com/100thCoin/AccuracyCoin/blob/main/AccuracyCoin.asm) and [indexed-store test 35](https://github.com/christopherpow/nes-test-roms/blob/master/ppu_read_buffer/readme.txt).

### External writes and palette output

[The write probe](../../tests/nes/ppu/store.omg) drives $2006 twice and writes $5A to $2007 at dot 124. [PPUSim's VRAM controller](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/vram_ctrl.cpp) asserts /WR at 127 and advances the counter at 128. PAL phase 2 shifts both events one dot later. All six trials check the address, byte, strobe and the dot when GameCom commits the byte and changes v. The second half of each line addresses palette RAM during forced blank. Each of six alignments checks three 16-pixel windows around a second $2006 write, a $2007 write and a $2007 read. It checks the address increments and the absence of an external write to palette RAM. Color selection sees the direct palette path two dots later than the background tap. The new data reaches the selected cell one dot before the address step. The measurements cover forced blank.

Run `make -f apps/nes/Makefile ppu-render-port` for the [active rendering experiment](../../tests/nes/ppu/render_port.omg). The probe writes $3F00 through PPUADDR and drives $5A at PPUDATA on each of eight consecutive fetch phases in separate trials. Nametables start at $33. Pattern memory returns the low address byte plus $35 modulo 256 until written. For both 2C02 and 2C07 at the tested alignment, /WR ends four dots after W7. When it ends on an address dot, ALE captures $5A on AD0..7 while the fetch sequencer supplies PA8..13. When it ends on a data dot, /RD is asserted and the bridge sees the memory response. Each of the 16 trials checks the write interval, address, stored byte, counter step and 16 consecutive four-bit background outputs. A second write moves TSTEP across dot 257. The next garbage nametable address exposes whether the [counter input](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/tilecnt.cpp#L165-L195) selected the step or the reload. The [palette gate](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/vram_ctrl.cpp#L69-L105) requires blanking. A scroll counter in the palette range cannot select the internal palette during rendering. The overlap result depends on how the external memory drives the pins. Actual cartridge electrical contention is unmeasured.

This fixes the visible backdrop change on Digger ($1CEE0C21) and Digger T. Rock ($96CFB4D8). Both start a 2,048-write transfer during active rendering on frame 4. NTSC first diverged at (136,136) and PAL at (227,124). The unmodified reference now matches all 720 frames for each cartridge, down from 149,368 and 152,349 differing pixels respectively. PAL still differs at CPU RAM $0376 on frame 319 and reconverges the next frame. With one lead field, PPUSim matches frame 4 video, nametables and CHR in both regions. Primary OAM originally differed at 11 and 19 bytes respectively. The sprite port checks below cover that second discrepancy.

### Full-field replay

The [picture gate probe](../../tests/nes/ppu/aperture.omg) seeds a nonzero uniform backdrop and checks all 61,440 positions in both regions against [PPUSim's video generator](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/video_out.cpp). NTSC passes every dot. The RP2C07 outputs 60,228 picture dots, blanking row zero and the two columns at each end of the remaining rows. GameCom applies this [gate](../../consoles/nes/core/video/scanout.omg) to Studio, RGB capture and the light gun. Raw TAS and reference comparisons retain every internal pixel.

Use `LINE=all` to check a whole frame or `LINE=0` through `239` for a single row. `LEAD` clocks previous fields through the simulated PPU before sampling. `make -f apps/nes/Makefile ppu-fields` reruns the seven complete fields below with the original cartridges. All 430,080 positions matched, along with port counts and external memory at every checked boundary.

| Cartridge | Frame | Lead | Delay | Compared positions |
| --- | --- | ---: | ---: | ---: |
| Super Mario Bros. 3 NTSC PRG 0 | 11, 202 | 0 | 1 | 122,880 |
| Super Mario Bros. 3 PAL | 9, 24, 202 | 0 | 6 | 184,320 |
| Super Mario Bros. 2 PAL | 5 | 2 | 6 | 61,440 |
| Metroid NTSC | 412 | 10 | 1 | 61,440 |

The [cartridge driver](../../tests/nes/ppu/game.omg) boots the supplied ROM using the same button sequence as the reference comparison. It seeds the chip's palette and both primary and secondary sprite RAM once, disables OAM decay and supplies GameCom's CPU register strobes. The [pin driver](../../tests/nes/ppu/line.omg) captures the nine output bits after sprite priority, palette selection and emphasis. The timing offset is calibrated by the solid-line probe. External memory starts from one snapshot. Only the simulated PPU's pins and /WR can change it during replay. For mappers 4, 118, 119 and 206, CNROM, AxROM, GxROM, VRC1, VRC2, VRC4, VRC6, Sunsoft-3, Irem G-101, Namco 129/163, Namcot 175/340, Camerica 71, RAMBO-1, MMC1, MMC2 and MMC4 the [CPU bus trace](../../consoles/nes/core/bus_trace.omg) includes mapper writes. The probe replays them at the modeled falling edge of M2 against a separate cartridge state and checks its final CHR banks and mirroring. On MMC2 and MMC4, the end of /RD on pattern data clocks the latch after the triggering read. The probe also checks both final latch selections. The cartridge decoding code is shared. Other boards still require a stable map during a field. A missing register or address initialization before the snapshot can affect the result. On the PAL frame 5 case, starting with no lead gave 450 nametable differences despite matching colors. Replaying two earlier fields recovered the missing write and eliminated every memory difference. These are conditional checks of PPU behavior, not independent whole-machine validation.

At `9a3f3ab`, repeating the same 342 first-disputed frames selected from the CPU-timing comparison increased strict passes from 189 to 217. All 189 previous passes held. With one lead field, 328 captures reached all 61,440 positions, 221 had exact video and 14 stopped early. The completed samples contained 1,304 different pixels. The run includes changes to both the emulated PPU and the capture driver.

At `ada05be` the [transfer check](#resuming-a-transfer-in-progress) extended the lead in 16 runs. The same sweep retained every previous pass and reached 221 strict passes. Of the 336 completed captures, 226 had exact video. The remaining six stopped in the lead field. The total of 1,341 different pixels includes the eight newly completed fields.

#### Resuming a transfer in progress

Run `make -f apps/nes/Makefile upload-fields`. A forced-blank capture can start in the middle of a multi-frame upload. During the last warm-up line the [pin driver](../../tests/nes/ppu/chip.omg) writes the current 14-bit external address through PPUADDR while blanked. It then sets the nametable bits, both scroll components, fine X and the write toggle through PPUCTRL and PPUSCROLL. These writes precede the trace. They do not run on cold captures or subsequent fields. The high internal fine-Y bit is outside the CPU address port's range.

Super Sports Challenge (Europe) frame 499 and Ganbare Goemon (English FFE conversion) frame 180 match all 122,880 positions with one lead field each. Before restoring the address, replay stopped in those lead fields with 262 different nametable bytes and 2,509 different CHR bytes respectively.

Run `make -f apps/nes/Makefile pending-fields` for transfers that straddle an instruction boundary. When PPUADDR or a PPUDATA read or write remains in flight, the [capture driver](../../tests/nes/ppu/game.omg) restores the last idle checkpoint and includes the initiating strobe. It reports the earlier start. Every extra field must pass the same memory and strobe checks. This changes only the test harness.

Both US Indiana Jones and the Temple of Doom releases issue a write at line 240 dot 0. Starting the simulation at frame 4 used to lose one /WR edge, leaving a missing byte at $03BF. Starting at frame 3 recovers all 1,231 writes on frame 4. Both releases now match through frame 5. Amagon (206) and Mega Man (Europe, 332) likewise recovered one write each, removing 944 and 794 CHR discrepancies. All four match across 245,760 sampled positions. Legendary Wings (8), M.U.S.C.L.E. (5), Ring King (6) and Trojan (13) reached full capture with matching nametable and CHR contents but still differed on sprites or video.

#### Capture from reset

`make -f apps/nes/Makefile first-fields` checks the startup signals and three local cartridge cases. For any compatible cartridge use `make -f apps/nes/Makefile ppu-line ROM="/path/to/file.nes" FRAME=1 LINE=all LEAD=0 DB=build/MesenDB.txt`. A lead count of frame number minus one now begins at reset, including the partial first field from line 0 to line 240. The [chip driver](../../tests/nes/ppu/chip.omg) seeds palette and sprite memory once. For PAL, the [port scheduler](../../tests/nes/ppu/ports.omg) uses a line-zero origin on the first field. A reset or power command inside the sampled interval remains unsupported.

The [first-line test](../../tests/nes/ppu/first_line.omg) uses a uniform $09 backdrop and no CPU writes. It samples the sync, back porch, register clear and picture gates at H128 on lines 0 and 1. The first two hex digits of each result count falling /WR and TSTEP edges. After the sentinel 1, each four-digit word gives the four gates in its high nibble and the raw video value below.

| Reset released at half master clock | RP2C02G | RP2C07 |
| --- | --- | --- |
| 100, first pulse only | 11120092009 | 00100090009 |
| 66,000, second pulse during picture | 00170002009 | 00120092009 |
| 682,000 NTSC or 850,000 PAL, second pulse during vertical blank | 0013000b000 | 00130002009 |

A second reset during the picture can leave the NTSC back porch asserted midway through the first line. NTSC captures use one reset pulse. In the PAL model the initial RESCL prevents the first pulse from asserting RC. A second pulse in vertical blank sets RC while the picture is off. These are simulator initialization choices. Actual power-up phase and state need physical measurement.

All nine retail games whose first difference in the CPU timing experiment occurred on frame one matched PPUSim on all 552,960 samples and memory checks. Five of the six frame-two cases also passed from reset. Commando matched all video but differed on 31 CHR bytes. With no CPU register writes the NTSC model already produces a /WR and a TSTEP pulse. The first $2007 write on Commando frame two consequently reaches $0001 in the gate run and $0000 in GameCom. Run `make -f apps/nes/Makefile ppu-line ROM="$HOME/Games/NES/USA/Commando (U).nes" FRAME=2 LINE=all LEAD=1 DB=build/MesenDB.txt` for this failure. Memory discrepancies now print the first differing byte and up to 32 /WR addresses with the sampled data byte.

#### Graphics bank changes

Run `make -f apps/nes/Makefile divider-fields` for two Fantasy Zone captures that include mapper writes or status reads at dot 1 of scanline zero. The harness warms the NTSC divider to the trace's parity and checks that the gate model actually omitted the expected dot. The previous 341-dot projection lost a strobe when dot 340 was absent. Frame 312 agrees on all samples. Frame 673 also contains a second DMA during rendering. OFETCH on dot 320 advances the main sprite address after the last forced clear, leaving $04 for the next transfer. Correcting that order removed the difference at primary byte $0C. With both one and two lead-in fields all 61,440 samples, sprite arrays and memory agree.

`make -f apps/nes/Makefile banked-fields` checks [bank selection](../../tests/nes/ppu/mapping.omg) using the board database. It tests Pinbot (TQROM) at frames 4 and 202, Pro Sport Hockey (TLSROM) at 720 and Fantasy Zone (DxROM) at 21. All 245,760 samples and the bank registers agreed. The first Pinbot trial includes two preceding fields, keeps CHR bit 6 until chip selection and checks RAM after each field. The other trials use one lead field. The comparison does not independently test the IRQ line or outer registers below $8000 on mappers 37 and 47.

Pro Sport Hockey's strict comparison first differed on frame 226, with 4,905,447 different pixels over the run. The separate [CPU timing experiment](#isolated-cpu-timing-experiment) agreed on all 720 frames and all 720 RAM snapshots. The gate replay checks the output of the captured CPU writes. It cannot decide which CPU trace would occur on hardware.

#### Recorded inputs on the PPU bus

Use `MOVIE` for a GCM or FM2 file and `DB` for board metadata. The probe uses Studio's movie loader and device inputs. An incompatible tape or a frame past its end exits with code 2. A reset during the gate capture including lead fields is rejected because the pin driver does not yet replay resets. For example, run the following from the repository root.

```sh
make -f apps/nes/Makefile ppu-line ROM="$HOME/Games/NES/USA/Punch-Out!! (U).nes" FRAME=1379 LINE=all LEAD=1 MOVIE=tests/nes/tapes/punch.gcm
make -f apps/nes/Makefile movie-fields
```

All 61,440 raw samples matched in each control below with one lead field. The arcade comparisons use RP2C04-0003 timing as a proxy for a different RGB revision. Holding the final bank map throughout the field produced 20,439 mismatches in Vs. Platoon before the probe replayed the CPU's bank writes.

| Movie | Frame | Mapper writes | Port and mapper strobes |
| --- | ---: | ---: | ---: |
| Punch-Out!! | 1,379 | 10 | 17 |
| Fire Emblem Gaiden | 610 | 4 | 266 |
| Vs. Platoon | 1,561 | 7 | 1,188 |
| Vs. Gradius | 1,561 | 8 | 1,380 |

`make -f apps/nes/Makefile latch-fields` tests Punch-Out!! frame 1,381 and Gaiden frame 611. Each differs from unmodified PPUSim solely at (0,0). The target fails strictly. `make -f apps/nes/Makefile latch-settling` uses the [separate decoder experiment](#first-dot-on-scanline-zero) and matched both entire fields. Seeding secondary OAM also resolved the two sprite differences at x=3 and 4, y=0 on Mega Man 2 frame 539. One disagreement at (0,0) remains there with unmodified PPUSim.

#### Scanline probes

```sh
make -f apps/nes/Makefile ppu-line ROM="$HOME/Games/NES/USA/Metroid (U).nes" FRAME=412 LINE=4 LEAD=10
```

The Metroid line replay applied all 10,002 CPU port accesses and observed 7,774 external writes. Before the timing fix, GameCom was one CHR byte ahead at the end of frame 405 after a write on line 240, dot 2. The corrected run matched external memory at each boundary and all 256 color values on line 4.

### Background gating and PAL bus timing

The [solid-line probe](../../tests/nes/ppu/clip.omg) turns the background off on dot 75 and back on at dot 115. It repeats with sprites enabled during the gap. The [clip signal](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/regs.cpp) can hide or reveal the running shifter before the fetch engine changes state. The 12 comparisons check both transitions under six alignments. All passed. In the PAL game below, both the gate probe and Mesen now agree with GameCom on pixels 74 and 75 of frame 9, line 9.

```sh
make -f apps/nes/Makefile ppu-line ROM="$HOME/Games/NES/Europe/Super Mario Bros 3 (E).nes" FRAME=9 LINE=9 DELAY=6
make -f apps/nes/Makefile ppu-line ROM="$HOME/Games/NES/Europe/Super Mario Bros 3 (E).nes" FRAME=24 LINE=194 DELAY=6
```

The [port driver](../../tests/nes/ppu/ports.omg) reconstructs M2 from the PAL divider and rejects impossible phases. The frame 9 trial dispatched 630 strobes, captured 341 external writes and matched all 256 colors. `DELAY` is the minimum number of half master clocks an external address must remain stable before memory drives new data. It defaults to one. On frame 24, ALE and /RD overlap for five half clocks. The ROM byte can feed back into the still-transparent address latch. Sweeping delays 1 through 10 gave 6, 4, 6, 6, 0, 0, 0, 0, 0 and 0 pixel differences respectively. At delay 6, all 28 disputed line-194 cases agreed on the 256 colors, the port counts and the memory contents. Each trial starts at the preceding frame boundary. This parameter affects only the probe. The actual cartridge delay remains unmeasured. Resolving the feedback loop requires hardware evidence.

### PPU reset latch

The [startup probe](../../tests/nes/ppu/startup.omg) pulses reset on an initialized clock divider and monitors the [PPUSim register reset latch](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/regs.cpp). Both simulations release it at pre-render dot 1 (line 261 NTSC, 311 PAL). GameCom blocks writes to $2000, $2001, $2005 and $2006 until this edge. Writes still drive the I/O latch. The board test checks both sides of the edge and verifies that OAM and PPUDATA remain writable. This checks timing against a circuit simulation. Physical power and reset alignment can vary.

### Discrete cartridge registers

Run `make -f apps/nes/Makefile discrete-fields` with the board database. Gotcha! frame 523 (CNROM), Dragon Power 481 (GxROM) and Battletoads Double Dragon 202 and 720 (AxROM) agreed on all 245,760 samples, RAM contents and final register values. The sampled fields included 1, 7, 9 and 4 mapper writes respectively. Each trial also replays one preceding field.

Run `make -f apps/nes/Makefile outer-fields` to check Deathbots frame 238, Caltron 6-in-1 frame 203, The Adventures of Captain Comic frame 4 and Double Strike V1.0 frame 2. All four match unmodified PPUSim across 245,760 positions, memory and mapping state. The sampled fields contain 4, 7, 3 and 1 writes respectively. Deathbots includes two $4100 writes. The Caltron outer latch receives the CPU address as well as the data.

The first disputed fields of 38 retail entries on the added boards gave 26 strict passes with one lead field. Eleven more reached all pixels with 91 differences in total. Super Sports Challenge stopped during the lead field with a nametable mismatch. Metal Fighter frame 402 dropped from 20,715 differences to one at the origin when the mapper 11 writes were replayed. The [isolated decoder experiment](#first-dot-on-scanline-zero) matched that last pixel too.

To inspect writes at $8000–$FFFF and decoded low mapper ports, send `08 06 00 00` to the headless engine, advance a frame and request the trace as for DMA. Each eight-byte record holds scanline and dot (two bytes each, little-endian), code 16, the resolved data byte and the little-endian CPU address. In the [CNROM test](../../consoles/nes/core/tests/board_tests.omg), writing $03 while ROM drives $02 produces bank 2 and trace byte $02. The CPU internal bus retains $03. Disconnecting the ROM output produces bank 3.

Other captures still fail. On Gotcha! frame 203, PPUSim disagrees at x=7, y=186 after rendering resumes at the previous line's end. Frame 530 with two lead fields differs at x=0, y=0. With only one lead field, the capture starts during a sequence of PPUDATA writes and fails the nametable check first. Frame 6 with one lead field and Star Soldier frame 10 with four lead fields show 20 and 18 differences respectively on first enabling rendering, including background index $D as in the cold-start test below.

### Color emphasis

[PPUMASK bits 5 and 6](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/regs.cpp#L246-L252) drive latches that hold while the CPU asserts W1. Bit 7 drives the blue control directly. [Scanout](../../consoles/nes/core/video/scanout.omg) samples these lines separately from tile and sprite selection. The PAL display exchanges red and green. The [clip probe](../../tests/nes/ppu/clip.omg) compares both edges of each control at one NTSC and five PAL alignments. All 18 traces agree. The console tests also exercise the transition into overscan and the five pending samples at a line boundary. The RGB PPU has a separate output path.

In the 720-frame run of Wayne Gretzky Hockey, 25 fields had changed mismatch counts against Mesen after the attribute latch correction. PPUSim agreed on the attribute changes but exposed seven early blue samples in each of these fields, at palette code $0E. Comparing the nine digital bits caught the error even though the composite DAC produces black at that code. After separating the control timing, all 25 fields agree at all 1,536,000 positions. Run `make -f apps/nes/Makefile emphasis-fields` for three examples. These tests use the one-half-clock bridge delay and do not establish analog color accuracy.

### Changed fields after the rendering port correction

Comparing the two 995-image, 720-frame runs before and after `2d7fc98` identified seven games with changed pixel mismatch counts against Mesen. I checked the affected fields against PPUSim with a one-field lead, including those where disagreement with Mesen grew. These are the results after the OAM, divider and emphasis corrections.

| Game | Exact fields | Fields differing only at (0,0) |
| --- | ---: | ---: |
| Dynablaster | 17 | 0 |
| Fantasy Zone | 71 | 0 |
| North & South | 0 | 1 |
| Rad Racer 2 | 2 | 171 |
| Super C | 1 | 0 |
| Wayne Gretzky Hockey | 25 | 0 |
| Yo! Noid | 1 | 76 |
| Total | 117 | 248 |

`make -f apps/nes/Makefile -k boundary-fields` retains the strict comparison with stock PPUSim. `make -f apps/nes/Makefile boundary-settling` runs the same three cases with the separate decoder experiment. In that experiment all 251 fields from North & South, Rad Racer 2 and Yo! Noid agreed. This isolates the discrepancy to the decoder timing assumption. It does not resolve the physical first pixel. Both checks compare all 61,440 samples.

### Rendering restart

The [PPUMASK probe](../../tests/nes/ppu/mask.omg) runs in `make -f apps/nes/Makefile ppu-probe`. It uses the normal control latches in [PPUSim](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/regs.cpp) without forcing rendering on. At dot 50 it disables both layers. It switches nametables during blanking, writes $23E0 through PPUADDR and enables both layers at each dot from 119 through 126. These are independent pin stimuli, not a CPU instruction stream. CHR echoes the low address. The old and new nametables supply $63 and $52 to distinguish the [tile latch](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/par.cpp) from a new read.

The comparison samples the four [background output lines](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/bgcol.cpp) for pixels 120 through 143 before sprite priority or palette lookup. On NTSC the initial implementation matched only two of eight trials for pixels 136 through 143. Address selection can resume a dot before the picture. An interrupted shift also exposed stale attribute bits. Each reload must replace the entire input stage and its value persists across a missed load.

The PAL blanking path adds a latch. The first read can use the previous low byte from the external address latch. In this fixture the held byte is $FA. At dot 124 this affects the low pattern plane in PAL phase 3, while the other four phases retain the old pattern byte. All 48 restart cases now agree across 24 pixels each, alongside 48 PPUDATA cases. This is a comparison under chosen clock alignments. It does not measure a physical chip.

#### Prefetch across vertical blanking

Run `make -f apps/nes/Makefile ppu-prefetch` for the strict [prefetch probe](../../tests/nes/ppu/prefetch.omg). During a gap in rendering, the CHR bus changes from $55 to $AB. The probe samples all four background lines for the first 16 pixels on the following line. Stopping at dot 300 and resuming at dots 318 through 337 gives 320 matching samples. Stopping on line 257 and resuming on line 2 at dot 327 produces `3030303230303033` in unmodified PPUSim and `0303030330303033` in GameCom. The strict check exits nonzero.

The extra shift appears at the transition into blanking. [PPUSim evaluates the horizontal decoder](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/ppu.cpp#L130) before the [vertical logic](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/fsm.cpp#L188) updates BLNK. `make -f apps/nes/Makefile prefetch-settling` builds a [separate library](../../tests/nes/ppu/prefetch.patch) that propagates BLNK back to the two transparent fetch-enable latches. All 336 samples agree in this experiment, along with every pixel of Gotcha! frame 203. The normal simulator and GameCom are unchanged. A physical test can distinguish the cases using the first eight background pixels after the gap.

### Sprite DMA and PAL refresh

Run `make -f apps/nes/Makefile refresh-fields` to check The Adventures of Rad Gravity (418), Mario & Yoshi (19), Teenage Mutant Hero Turtles (539) and The Legend of Prince Valiant (52). The unmodified Mesen comparison differs at 80, 64, 48 and 59 positions respectively. Each full field matches PPUSim including sprite memory with one lead field. A warm replay must seed both OAM counters and the OAM and PPUDATA buffers along with the RAM. Some of these programs start DMA without a new OAMADDR write. The synthetic probes and cold captures start without this seeding. On Prince Valiant frame 445 all 61,440 pixels also agree with PPUSim despite 50,113 differences against Mesen. The [secondary OAM clear probe](../../tests/nes/ppu/clear.omg) below explains the former one-byte disagreement at $19 after rendering stops on line one. These gate comparisons replay GameCom's CPU strobes and cannot independently validate their timing.

Run `make -f apps/nes/Makefile ppu-clear` for writes to PPUMASK on dots 10, 11, 50, 51 and 60–63. The clear stage now advances the live secondary address independently of the write driver. A write requires the earlier clear latch and an enabled driver. The counter resets after the last byte, and it can freeze during forced blanking. Each case starts with the gate counter and overflow flag sampled at dot one. Across both directions, NTSC and all five PAL alignments, all 6,144 counter samples and 3,072 bytes match. This isolates clear from the preceding fetch. In this probe PPUSim sometimes holds address 31 after fetch. Removing the final fetch increment broke AccuracyCoin's $2004 Stress, Frozen OAM2 Increment and Misaligned OAM2 Address tests. GameCom retains that increment. Prince Valiant frame 445 now passes `refresh-fields` including secondary memory after two lead fields.

Run `make -f apps/nes/Makefile dma-fields ppu-refresh`. The two Digger releases exercise DMA during rendering and during blanking. All six captures (frames 4–6, each with one lead field) agree on primary and secondary OAM, CHR, nametables, strobe counts and 368,640 pixel positions. Replaying frame 6 from reset in both regions also matches, including memory at all ten lead boundaries.

The [OAM control](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/oam.cpp#L92-L164) asserts OFETCH two dots after W4 in the tested NTSC alignment. PAL phase 2 takes one additional dot. The [sequencer](../../consoles/nes/core/video/oam.omg) allows the shared bus to drive the selected row even during rendering. The output latch samples the earlier secondary byte before a copy. CPU reads can see the replacement. The [unit test](../../consoles/nes/core/tests/sprite_tests.omg) distinguishes these at dots 66–67. AccuracyCoin checks the CPU readout on every dot of a scanline.

On the 2C07, treating forced refresh as a visible sprite search changed secondary byte zero on frame 5. The [PAL refresh probe](../../tests/nes/ppu/refresh.omg) samples the primary address, secondary select and OFETCH on every falling PCLK from lines 264 through 311. All 16,368 samples agree, with 7,820 address advances and no secondary accesses. This agrees with the [published PAL counter observations](https://forums.nesdev.org/viewtopic.php?start=15&t=15763). The second run drives $42 and $81 through OAMDATA on dots 70 and 91 on five lines, once per PAL clock alignment. An odd-dot strobe shares the next [counter pulse](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/obj_eval.cpp#L159-L176) with refresh. The ten strobes produce only five extra increments, for 7,825 total. All counter samples and primary bytes agree. RGB PPU strobe timing still needs isolated measurements.

### Sprite memory across rendering gaps

The [row decoder](../../consoles/nes/core/video/oam.omg) uses the live OAMADDR and secondary counter. On the NTSC pre-render edge, the primary row drives the bitlines before the secondary row takes over. All eight primary bytes and the corresponding secondary byte transfer together. A write to OAMADDR during vblank can change the source. During sprite fetch the secondary address advances for three dots and then stays on X for five. [Fiskbit's hardware observations](https://forums.nesdev.org/viewtopic.php?p=249339) report this pattern on a revision H chip. [AccuracyCoin](https://github.com/100thCoin/AccuracyCoin/blob/main/AccuracyCoin.asm#L14560) exercises different source rows.

#### PPU transistor check

```sh
git clone https://github.com/SourMesen/VisualNes.git build/visual-chip
git -C build/visual-chip checkout f7dbdf2b2fb199e59d8ef583c6781aea9b2c8874
make -f apps/nes/Makefile transistor-rows
```

The [native binding](../../tests/nes/transistors/bridge.cpp) uses the [VisualNes transistor network](https://github.com/SourMesen/VisualNes/tree/f7dbdf2b2fb199e59d8ef583c6781aea9b2c8874/Core) with the CPU transistors disconnected. The [Omega driver](../../tests/nes/transistors/main.omg) clocks a field before pulsing $2001. Each strobe lasts 15 master half-clocks. The test writes tags directly into the storage nodes during precharge, when all 32 row selects are low.

The 128 trials cross four stop dots (11, 12, 257, 258), four gaps (12, 15, 18, 21 dots) and eight half-clock offsets. Offsets 4–7 in the driver agree with GameCom's secondary counter on all four dots. None of the 64 gaps at those offsets changed the primary tags. Offsets 0–3 are positive controls. The counter can stop a step earlier and switching rows during access can transfer data on either edge. These offsets are relative to the simulator's initialized clock divider. GameCom currently models one alignment.

The [evaluation sweep](../../tests/nes/transistors/evaluation.omg) then stops on dots 65–80 with two in-range sprites and again with all sprites out of range. It checks both counters and every secondary byte ten dots later. Before the correction all 16 misses left the wrong primary address. Among the hits, 12 trials stopped the secondary counter too early and eight wrote a byte after its driver disconnected. All 32 now agree with VisualNes. The [evaluator](../../consoles/nes/core/video/sprite_eval.omg) separates the carry into the upper address bits from the low pair's count enable. When the copy sequence has already started, its remaining clocks run without writing. These tests use the NTSC timing offset selected above.

A final case stops at dot 300 on line 239, sets OAMADDR to $08 and enables rendering in vblank. On the transition from vertical blank to pre-render, the selected row changes from 1 to 23. The test compares all 288 bytes before and after. The eight bytes at $B8 and secondary byte 23 receive the source data. Row zero stays intact. VisualNes labels the edge H=0 and the corresponding operation in GameCom occurs on dot 1. This checks digital switching in a simulator. Analog margins and behavior across console revisions still need hardware measurements.

#### Cartridge OAM replay

```sh
make -f apps/nes/Makefile transistor-field ROM="$HOME/Games/NES/USA/Rolling Thunder (U).nes" FRAME=62
```

Use a standard NTSC dump and the same board database as the field tests. The [driver](../../tests/nes/transistors/replay.omg) executes the standard Start/Right script. It finds a preceding field with a zero secondary pointer and no pending OAM write. Primary bytes and control registers are initialized from GameCom. The [pin stream](../../tests/nes/transistors/stream.omg) then clocks $2000, $2001, $2003 and $2004 writes, including DMA, through VisualNes. It compares the secondary pointer and all primary bytes after each lead field. It rejects overlaps with the initialization or sample windows. At the target pre-render edge it samples both row selects and all 288 storage bytes one dot apart. The check covers OAM only. It uses GameCom CPU timings and does not verify video or RAM decay.

Rolling Thunder 59 and 62 selected rows 27 and 24 from row zero, changing four and eight bytes respectively in the one-field lead tests. Jungle Book held pointer 19 from field 436 through the blank interval before 447. The simulator changed all nine bytes at that pre-render edge. The Aladdin version of Dizzy retained row 8 from field 401 through the blank interval before 449, when two bytes changed. A long forced blank can require many fields of transistor simulation.

#### Retail comparisons

The [PPU memory check](../../tests/nes/ppu/memory.omg) reads back both arrays after the capture. A difference now fails the probe even when the picture agrees. With the updated model, 18 existing complete fields across `ppu-fields`, `movie-fields`, `vrc6-fields` and `vs-fields` matched in both arrays and all pixels. The 24-title comparison log, including boundary RAM, stayed byte-identical.

To inspect a previously divergent field, use the Rolling Thunder US dump (payload CRC32 `f92be3ec`) with RAMBO-1 register strobes enabled by the probe.

```sh
make -f apps/nes/Makefile ppu-line ROM="$HOME/Games/NES/USA/Rolling Thunder (U).nes" FRAME=62 LINE=157 LEAD=1 DELAY=1 DB=build/MesenDB.txt
```

At `a0776c3` on line 157 all 256 pixels agreed, but eight primary bytes starting at $C0 and eight secondary bytes starting at $18 differed. The first Y coordinate is $9D in PPUSim and $EF in GameCom. With `LINE=all` the primary row still differs, secondary OAM has converged and 128 pixels differ. A separate control build suppressing the held-row transfer eliminated the memory and video differences on both frame 59 and frame 62. This localizes the difference. It does not justify removing the hardware effect. A console capture is still needed to check the specific rows for these two fields.

When sprite memory differs, the probe reports up to 32 [held row transfers](../../consoles/nes/core/video/oam.omg) in GameCom. The coordinates identify the line and dot where the row is restored. Addresses are the first primary OAM bytes in the source and destination rows. This log is separate from the CPU register pin events.

At `a0776c3` the US Jungle Book (61179BFA), frame 447 with one lead field, agreed on all pixels but differed on 14 primary bytes. The trace recorded $00 to $98 at 261/1 and $00 to $18 at 183/259. In a separate build disabling only the row transfer, frames 447, 500 and 720 passed every check. The PAL version (7DA77F11) passed the original checks at 446, 500 and 720. On the Aladdin version of Fantastic Adventures of Dizzy (F732C8FD), frame 449, suppressing transfers removed four primary differences and two pixel differences at (18,23) and (18,26). The strict tests retain the memory checks.

With the precharge correction, Dash Galaxy (170) and US Jungle Book (500 and 720) pass all comparisons. The two Dizzy pixel differences disappear. One primary byte still differs at $40. US Jungle Book (447) retains eight primary differences at $98. Rolling Thunder (59 and 62) retains four and eight primary differences and 9 and 128 pixel differences respectively. In each remaining case the row transfer is at 261/1. PPUSim does not model the shared precharged bitlines. The synthetic transistor check establishes the mechanism, but does not independently verify each retail frame.

#### Isolated bitline experiment

Run `make -f apps/nes/Makefile precharge-fields` with both the PPUSim checkout and the four local fields listed above. This [isolated patch](../../tests/nes/ppu/precharge.patch) samples PPUSim's row address lines before and after the vertical blank logic updates. If BLNK drops during access and the secondary decoder is selected, the array transfers all nine columns. The experiment has no access to GameCom's OAM, trace of row transfers or pixel values. The normal `ppu-line` command still uses stock PPUSim.

With one lead field each, both Rolling Thunder frames, US Jungle Book 447 and Aladdin Dizzy 449 agree on all 245,760 positions and both sprite arrays. This isolates the effect of the decoder change. The patch tests the mechanism suggested by the transistor simulation and does not provide an independent hardware recording.

#### Interrupted evaluation replays

`make -f apps/nes/Makefile -k evaluation-stock` preserves three failures against stock PPUSim. Baseball 204 differs at 23 pixels with seven differing primary sprite bytes. The disagreement in memory stops the lead-in to Baseball 205. Paperboy 405 differs at 65 pixels with five differing primary bytes. All three use the retail Start sequence.

Running `make -f apps/nes/Makefile transistor-field` with the respective ROMs and `FRAME=204` or `FRAME=405` confirms the row changes independently. Baseball starts at field 203 with 51 register writes during the lead. After DMA the OAM address is $AD. Row 21 drives row 0 and seven bytes change. Paperboy starts at field 404, reaches address $59 and transfers row 11 into row 0 with five changed bytes. The die test checks the storage cells across the pre-render edge. It does not test the entire picture.

The isolated bitline experiment matches both sprite arrays on all three fields. One difference at (0,0) remains in each. `make -f apps/nes/Makefile evaluation-combined` links the same bitline change with the [visibility latch experiment](#first-dot-on-scanline-zero). All 184,320 positions then match, including emphasis. Neither experiment changes the strict probe.

#### Optional Mesen row transfer

```sh
make -f apps/nes/Makefile -j3 oam-experiment
make -f apps/nes/Makefile oam-experiment OAM_ROM="$HOME/Games/NES/USA/Quattro Arcade (U).nes"
```

The [single setting change](../../tests/nes/oracle/oam-option.patch) enables [Mesen's existing row transfer](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Core/PPU.cpp#L1206-L1249) in an isolated build. It copies from row zero in primary OAM. GameCom uses the current OAM address and the shared secondary column. The default benchmark and the CPU timing experiment both leave this option off.

| Cartridge | First affected field | Default differing pixels on field | Option enabled | PPUSim |
| --- | ---: | ---: | ---: | ---: |
| Arch Rivals | 409 | 43 | 0 | 43 |
| Quattro Arcade | 520 | 3 | 33 | 3 |

Arch Rivals matches all 720 frames with the option. Quattro Arcade matches 719 in both cases, with a different first mismatch at (183,142) instead of (183,184). Both gate captures used one lead field, delay 1 and the board database. The first primary differences were at $E8 and $F9 respectively. Quattro Arcade also differed at secondary byte zero. The optional behavior still leaves Rolling Thunder frame 62 off by 128 pixels. Treat these cases as unresolved until compared with a physical console.

### Background power-up experiment

```sh
make -f apps/nes/Makefile powerup
make -f apps/nes/Makefile ppu-line ROM=build/primed.nes FRAME=4 LINE=all LEAD=1
make -f apps/nes/Makefile ppu-line ROM=build/powerup.nes FRAME=4 LINE=all LEAD=1
```

The [Omega generator](../../tests/nes/powerup.omg) builds two original NROM-128 test cartridges. Their only difference is the mask value at file offset 101. One runs the background during part of frame three. The other leaves it off from power-on. Both load the same palette, nametable, scroll and pattern data. On GameCom NTSC both turn on the background at line 81, dot 169 of frame four. No controller is needed. The generator checks the mask write, the earlier field and the stable picture on both sides of the transition.

The primed control agrees with PPUSim at all 61,440 positions. The cold comparison exits nonzero with 22 differences. At x=170..183 the simulated [background logic](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/bgcol.cpp) supplies index $D, giving palette color $28. GameCom supplies the backdrop $0F. At 184..191 the simulator fetches tile $FF while GameCom uses tile zero, giving $0F and $30 respectively. The first regular nametable fetch restores agreement. The same initial background index appeared in seven disputed pixels of Super Spike V'Ball frame 17, row 37. PPUSim starts [its latches](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Common/BaseLogicLib/BaseLogic.h) at zero, which can give nonzero output after inversions. A physical capture is needed to determine the initial values and their repeatability.

For a bench comparison, start each cartridge from a cold NTSC console with direct NROM mapping. A menu that renders first can prime the shifters itself. Record the composite output from power-on, find the black-to-white edge in the fourth field and preserve the samples on either side. Repeat after removing power and distinguish cold starts from reset. The [external receiver](../../tests/nes/physical/README.md) also accepts the modeled cable output for each of these cartridges. Four fields gave three complete 256 × 240 frames after sync acquisition.

### Karnov chip identification

The local 4e1c1e3c file has PRG CRC32 a37b0ee3 and CHR CRC32 3ccc1846. The [USA board record](https://nescartdb.com/profile/view/672/karnov) identifies the same PRG checksum, a different graphics checksum (265a2a46) and a horizontal NES-DE1ROM-01 board with Namcot 109 (mapper 206). The unrecognized image specifies mapper 4 with horizontal mirroring. GameCom preserves that header. Its 720-frame bus trace has 8,201 writes each to $8000 and $8001 and none to $A000. [Mesen's MMC3 initialization](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Core/MMC3.h#L199-L211) calls UpdateMirroring on reset. The alternative CPU timing run matched all 720 RAM snapshots but differed by 6,878,365 pixels starting at (24,8) on frame 337. PPUSim agreed on every pixel in that frame using GameCom's horizontal mapping. This does not establish which PCB the local image came from.

### Independent CPU checks

```sh
git clone https://github.com/mist64/perfect6502.git build/perfect
git -C build/perfect checkout 09fc542877a84318291aa42dab143a3e2c3db974
make -f apps/nes/Makefile cpu-probe
```

The [Omega probe](../../tests/nes/cpu/main.omg) executes an original short branch with INX at the target. It asserts NMI on each of three successive bus cycles. The simulated 6502 entered the handler with X equal to 0, 1 and 1 respectively. The corresponding GameCom synthetic cartridge test checks the same sequence using the PPU vblank edge. This checks branch timing in isolation.

For each of twelve KIL opcodes the [transistor simulator](https://github.com/mist64/perfect6502/tree/09fc542877a84318291aa42dab143a3e2c3db974) fetched at $8023 and then read $8024, $FFFF, $FFFE, $FFFE and repeatedly $FFFF with SYNC low. PC held at $8025. IRQ and NMI did not resume instruction fetch. A reset pulse did. Two additional trials execute JSR at $8003. The netlist reads $8004, reads $01FF, writes $01FF and $01FE, reads $8005 and fetches the target at $9234. With RDY held across the pushes, both writes finish and the $8005 read extends by four cycles. All 17 cases passed. The model covers NMOS 6502 pins and synthetic memory. The APU and its DMA controller are outside this netlist.

The [console DMA tests](../../consoles/nes/core/tests/dma_tests.omg) schedule a [DMC reload](https://www.nesdev.org/wiki/DMA) on either side of the stack writes, verify the return address and check the halt, dummy, alignment and get cycles. They also check a full 256-byte sprite transfer. To collect a DMA trace from the [binary engine](../../apps/nes/headless/main.omg), send bytes `08 05 00 00`, advance one frame with `07 00 00 00` and read the trace with `09 00 00 00`. The response is a 32-bit little-endian byte count followed by [16-byte records](../../consoles/nes/core/bus_trace.omg). A count of 0xffffffff means overflow.

| Bytes | Little-endian value |
| --- | --- |
| 0–7 | CPU clock before the bus action |
| 8–9 | Address, or the held CPU address during a stall |
| 10 | 1 halt, 2 dummy, 3 align, 4 sprite get, 5 sprite put, 6 DMC sample get, 7 CPU write delaying a DMC halt |
| 11 | DMC request in bit 0 and sprite transfer in bit 1 |
| 12–13 | DMC bytes left |
| 14–15 | DMC timer |

On TwinBee 3 frame 342 the trace shows the last sprite put at CPU clock 10,153,713. At 10,153,719 the DMC halts the high operand read at $F1A3 and fetches a sample at 10,153,722. [Mesen at the pinned revision](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Core/CPU.h#L530) fetches both operand bytes before the pushes. A separate build changed only JSR to fetch the low byte, read the current stack address, push PC and then fetch the high byte. Before the fetch change, this changed the comparison from 670/720 to 720/720 exact video frames and reduced unequal frame-boundary RAM snapshots from 414 to 79. The strict unmodified comparison and the independent gate results above remain unchanged.

### Isolated input timing experiment

The strict sweep applies a new frame's levels at the first instruction boundary on line 240. The [pinned reference](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Core/PPU.cpp#L1303) polls at the [configured line](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Core/EmulationSettings.h#L489), initially 241. Gotcha! strobes $4016 on CPU offsets 29 and 35 of frame 203 and reads at 41, 62, 83 and 104 before NMI. The fourth bit is Start. The first 1,760,120 instruction records agreed on clock, PC and A against the separate CPU timing build. At clock 6,013,267, PC $9536, the preceding read produced $40 in GameCom and $41 in that build.

`make -f apps/nes/Makefile poll-experiment` runs a single NTSC cartridge with the built-in inputs. It schedules each transition at the first CPU cycle on or after line 241 using GameCom's existing subframe events. The experiment rejects movie files and leaves normal comparisons unchanged. On Gotcha! (4e959173), with a standard pad in each port, the default comparison had 4,274,999 differing pixels in 215 frames. The experiment had 290 in 106 frames. With the separate CPU timing library it had 81 in 74 frames. The two-pad test does not exercise the Zapper.

### Isolated CPU timing experiment

Use a checkout containing the pinned commit in `build/mesen` and the board database. The [experiment](../../tests/nes/oracle/experiments.mk) extracts that commit into a separate build directory. Its [two changes](../../tests/nes/oracle/cpu-timing.patch) fetch the last byte of JSR after both pushes and retain the early NMI sample on same-page taken branches. The normal comparator still loads the unmodified library.

```sh
make -f apps/nes/Makefile -j3 timing-experiment
make -f apps/nes/Makefile timing-experiment TIMING_ROM="$HOME/Games/NES/USA/Lode Runner (U).nes"
```

On Race America the first 397,393 instruction records agreed on CPU clock, PC and A. GameCom took the target of the branch at $CC93 at clock 1,456,859 before NMI entry. With early polling in the reference, the next disagreement followed JSR at $CC8B on frame 146. At 4,328,115 the DMC halted the read of $CC8D and fetched at $C1D3 on clock 4,328,118. The target was entered on clock 4,328,120. The first visible difference was on frame 402, during the second Start press.

| Game | Unmodified exact frames | Experimental exact frames | Experimental unequal RAM snapshots |
| --- | ---: | ---: | ---: |
| Race America | 401/720 | 720/720 | 38 |
| Lode Runner | 535/720 | 716/720 | 3 |

Lode Runner still returns a failure. All pixels differ on frames 2 through 5 while the two cores report different blank-screen palette values. The experiment changes the comparison model only. It is independent of the [netlist tests](../../tests/nes/cpu/main.omg).

#### Full retail timing comparison

`make -f apps/nes/Makefile timing-retail` runs this separate library for 720 frames per cartridge. Use `RETAIL_FIRST`, `RETAIL_COUNT` and `TIMING_REPORT` to choose a slice and a separate output file. The default report is `build/timing-retail.tsv`. Any video mismatch or jam returns a failure after writing the report.

At `fc1339d`, 52 slices covered all 995 entries. Indices, CRCs, mappers, paths, regions and compared frame counts matched the [strict retail run](#strict-retail-sweep) at `d14191b`. The intervening changes affected other boards and the test tools. Neither run used the input timing option.

| Reference | Exact runs | Different runs | Jam | Exact frames of 715,685 | Different pixels |
| --- | ---: | ---: | ---: | ---: | ---: |
| Unmodified | 576 | 418 | 1 | 687,249 | 71,779,694 |
| Branch and JSR experiment | 643 | 351 | 1 | 701,626 | 15,575,365 |

Of the 418 differing entries, 190 had fewer differing pixels and 11 had more. Sixty-seven became exact. All 576 previously exact entries stayed exact. Of the remaining 351, 143 differed in just one frame, 225 differed by at most 100 pixels, and 189 first differed within ten frames of power-on. These sets overlap. Karnov and Gotcha! alone account for 11,153,374 pixels in the experiment. The experiment helps locate timing-sensitive disagreements. It cannot certify console behavior.

The [console checks](../../tests/nes/lock.omg) separately run the twelve opcodes with distinct data at those addresses. They check each read, clock count, interrupt response and reset. The PAL and NTSC movie tests pass through 31 locked fields, a reset that resumes execution using retained RAM and a power cycle that locks again. Seeking across those frames repeats the outcome. Studio pauses on entering a live jam. The CPU, mapper, APU and PPU clocks keep advancing when the user resumes or a movie is playing.

## Startup and TAS

```sh
make -f apps/nes/Makefile inventory
make -f apps/nes/Makefile retail
build/checks/omega-program all ~/Games/NES
```

The [inventory](../../tests/nes/inventory.omg) scans all images through the loader without executing them. It writes `build/inventory.tsv` with the PRG+CHR CRC32, effective mapper, ROM sizes in KiB, metadata source, loader verdict, system and path. CRC is zero when the payload cannot be hashed. An accepted layout only means the loader can construct a board. The [report writer](../../apps/nes/host/io/report.omg) checks publication for both catalog commands. A test with a directory blocking the temporary file returned a failure and preserved the previous report byte for byte. A six-frame comparison of the local Stadium Events image returned a failure and published the jam row with five completed frames.

After adding the legacy size check, 3,305 of 3,537 images are accepted. In USA and World, including alternates, the count is 892 of 894. The two rejected files are the [a1] alternates of Adventures in the Magic Kingdom and Fire Hawk. Their standard releases load. These counts cover file recognition only.

With [legacy dump recognition](../../apps/nes/host/cartridge/legacy_dump.omg), the same 3,537-file inventory accepts 3,307 images and all 894 USA and World files. Only the two previously rejected rows changed. `make -f apps/nes/Makefile legacy-dumps` runs [negative controls](../../tests/nes/legacy_checks.omg), checks the bytes installed in the board and compares each pair of 720-frame Studio runs.

- Fire Hawk [a1] (827BFDA8) stores even and odd bytes separately, each lane repeated twice. Both copies of each lane must agree. Rejoining the two 64 KiB lanes gives 1BC686A8, matching the [BF9097 program chip](https://github.com/mamedev/mame/blob/1ddf4c1615d1600b576986ce26139df24a60451a/hash/nes.xml#L13130-L13143) and the standard image byte for byte. The FM2 payload checksum covers the joined program. The original header remains part of the native movie identity.
- Adventures in the Magic Kingdom [a1] (26C7D763) has [NES-VD-0 PRG](https://github.com/mamedev/mame/blob/1ddf4c1615d1600b576986ce26139df24a60451a/hash/nes.xml#L631-L645) D77B73C8 and CHR 1196987F. Its graphics differ from 6AEC2F85 at file offset 249631 (zero-based), where bit 7 is clear. The loader requires this specific legacy identity, PRG checksum and matching SLROM board profile. It preserves the CHR and displays a warning. The differing bit did not affect the tested 720-frame digest.

`make -f apps/nes/Makefile chip-sizes` checks the World Dr. Mario [a2] image. Its header counts an extra 16 KiB as CHR. The first 32 KiB of PRG and 32 KiB of CHR match the board record for 198C2F41. Recognition requires the mapper and both sizes to agree, no trainer or battery, and no record for the full payload. The [negative tests](../../tests/nes/surplus.omg) cover damaged data, inconsistent board records, a full-length match and NES 2.0. The two World releases produced identical 720-frame digests. This is separate from `make -f apps/nes/Makefile pc10-order`, which checks the RGB boards.

The catalog filters bracketed variants other than [!], prototypes, test carts and Pro Action Replay. It neither authenticates dumps nor deduplicates revisions. A screen with two colors can still be an error message. The script samples every 60 frames through 180, extending to 720 if needed.

| Region with board metadata | Multicolor by 180 | Later | Jam | Rejected | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| USA and World | 792 | 5 | 1 | 0 | 798 |
| Europe | 186 | 3 | 0 | 0 | 189 |

The desktop Retail filter also includes eight images from additional regions and uppercase file extensions. All eight showed multicolor video by frame 180. The Omega retail sweep counted 986 multicolor images by frame 180, eight later, zero flat, zero rejected and one jam. This is 994 of 995 showing video. The sweep exits unsuccessfully on the jam.

### Visible input response

```sh
make -f apps/nes/Makefile response RETAIL_FIRST=0 RETAIL_COUNT=10
make -f apps/nes/Makefile response-tape ROM="$rom" RESPONSE_FRAMES=1800
```

[The paired run](../../tests/nes/response.omg) uses Studio's Retail order, automatic region and board lookup. Omit the range to run every entry. It forks the machine after frame 179 and requires frame 180 to match under neutral input. Starting on frame 181, one console receives four frames of Start, six of A at offset 30 and 36 of Right+B at offset 60, repeated every 120 frames. The other stays neutral. On extended runs from frame 1,801, it also taps Select for four frames at offset 12 and controller two Start at offset 45 if a pad is connected. The test drives a center trigger with A for a Zapper. With a Power Pad it closes switches 1 and 6 during movement, then 9 for eight frames at offset 100. It compares pixel indices and emphasis inside the region's picture area until the first difference. It records at least 720 frames and extends an unchanged pair until a difference or frame 3,600. It then seeks back through a checkpoint to reproduce the last active frame and compares [state and output fingerprints](../../apps/nes/host/replay.omg).

`build/response.tsv` reports completed frames, frames with controller reads after 180, the first changed frame (one-based, zero if none), and its zero-based pixel offset. A jam, failed load, mismatched neutral frame, failed seek or lack of response fails the command. `unpolled` distinguishes a game with no controller reads in the test window from `unchanged`. [Synthetic cartridges](../../tests/nes/response_checks.omg) exercise both outcomes and an emphasis-only change on frame 211. A response can be as small as a skipped title screen. It cannot establish playability or hardware accuracy.

The second command records a single active branch for a fixed duration (720 by default), repeats it from frame zero, checks the final fingerprint and writes `build/response.gcm`. Set `RESPONSE_TAPE` to keep several recordings. Use the printed digest with Studio's `--expect`, matching the board database, region and frame count. This export can succeed for an unresponsive game so that the tape remains available for diagnosis.

At `a1576ed`, 100 slices covered the same 995 paths and CRCs as the raster sweep. The active branches executed 738,549 frames. **993 entries produced a visible response** and reproduced their final active output after seeking. Of those, 931 responded by frame 720, another 57 by frame 1,800 and the remaining five by frame 1,982. Both Double Dragon releases first changed at frame 1,873 after Select. Nintendo World Championships first changed at 1,909 after controller two Start. The M82 display never polled and Stadium Events jammed. The 993 include the Short Order stall below. The sweep leaves these entries in the totals and exits unsuccessfully.

### Power Pad and kiosk media

[Known media notes](../../apps/nes/host/cartridge/media.omg) are informational. They leave the cartridge bytes and emulation alone. When a legacy image has no device metadata, Studio suggests side B for the two Power Pad entries below. An explicit port choice overrides Auto.

- **Short Order / Eggsplode!** Payload 23040FC4 has the documented CHR chip (SHA-1 f481c0b2504d67a1340ddf3f82aaafc403c63136) but only 32 KiB of PRG. [MAME's NES-SBROM record](https://github.com/mamedev/mame/blob/1ddf4c1615d1600b576986ce26139df24a60451a/hash/nes.xml#L34216-L34234) calls for 64 KiB. [The manual](https://www.world-of-nintendo.com/manuals/nes/short_order_eggsplode.shtml) assigns switch 9 to Short Order and 10 to Eggsplode! on side B. Pressing 9 on frames 281 through 288 changes the picture on frame 282. The game then stops polling. Of 3,000 frames, 2,723 had no reads. This is an input response with a stalled game. The reference diverges on frame 283. PPUSim matched frames 282, 284 and 300. On frame 283 it saw 1,122 mapper writes and 2,259 differing pixels with matching final RAM. This exposed four differences in the rendering pipeline. The [attribute mux](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/bgcol.cpp#L90-L133) selects the quadrant at shift register load, with horizontal bit 1 latched and vertical bit 1 live. The address counter prioritizes a step over a simultaneous reload. An overlapping write completes before the corresponding read. Finally, when ALE and /RD overlap during W7, the low address latch can feed memory output back into its input. With one half master clock per memory response, all four fields now agree at all 61,440 positions with matching final video memory. Longer propagation intervals change the simulated result. The timing assumption needs bench measurements.
- **Stadium Events** Payload 63968624 has the documented graphics chip and a different program chip. [MAME's CNROM record](https://github.com/mamedev/mame/blob/1ddf4c1615d1600b576986ce26139df24a60451a/hash/nes.xml#L35929-L35947) gives PRG SHA-1 d4b5dfbf82236203119931f65157501700ad4028. The image tested here has 88b345c414d50245849384dd674535ec13f8e287. See the CPU jam below.
- **M82** Payload FCEBCC5F displays instructions for [a kiosk with a cartridge selector](https://forums.nesdev.org/viewtopic.php?p=283013). The program did not poll the controller during 3,600 frames. The external selector is unimplemented.

The [libretro adapter](../../tests/nes/oracle/libretro.c) can replay GCM 4 with a Power Pad on port two. It uses the [reference's twelve switch assignments](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Libretro/libretro.cpp#L651-L662). Generate a tape with `make -f apps/nes/Makefile response-tape ROM="$rom" RESPONSE_FRAMES=1200` and compare using `build/oracle/omega-program "$lib" "$rom" build/response.gcm --db --details`. Athletic World, Dance Aerobics and Street Cop each matched all 1,200 video frames. World Class Track Meet matched 1,183 with 68 differing pixels at the start of scanline 144 across 17 frames. RAM snapshots are a separate diagnostic.

Run `make -f apps/nes/Makefile power-pad-replay` to check the [track tape](../../tests/nes/tapes/track.gcm) through Studio. `make -f apps/nes/Makefile track-oracle` and `make -f apps/nes/Makefile track-fields` retain strict failure on any difference. The original PPUSim agreed with GameCom at all 68 disputed positions. Each field differed from PPUSim at (0,0) alone. The separate [decoder settling experiment](#first-dot-on-scanline-zero), `make -f apps/nes/Makefile track-settling`, matched all 17 complete fields. Use `make -f apps/nes/Makefile short-oracle` and `make -f apps/nes/Makefile short-fields` with the [switch 9 tape](../../tests/nes/tapes/short.gcm) to reproduce the separate Mesen and PPUSim comparisons. Tape identities require the corresponding images.

### Arcade and PlayChoice

Run `build/checks/omega-program all "$HOME/Games/NES/PC10"` after `make -f apps/nes/Makefile test-host`. All 51 files produced multicolor video by frame 180. The inventory identified all 51 as PlayChoice game boards. The instruction chip and game matched in 50 files, including both Gradius revisions. Tecmo Bowl relied on the board database alone. This count excludes verification of the separate supervisor. The [legacy media table](../../apps/nes/host/cartridge/playchoice.omg) checks game payload size and CRC32 alongside the instruction-chip CRC32. The latter was checked against the [PlayChoice hardware records](https://github.com/mamedev/mame/blob/master/src/mame/nintendo/playch10.cpp). The [iNES layout](https://www.nesdev.org/wiki/PC10_ROM-Images) places the instruction ROM after PRG and CHR.

Run `make -f apps/nes/Makefile pc10-order` for the Dr. Mario alternate with the instruction ROM between PRG and CHR. Each ordering produced the same 720-frame digest. A one-bit change to PRG, INST or either end of CHR prevented recognition with an empty board database. Only the loader's scratch copy is repacked. The original file remains unchanged.

The [mapper 87](https://www.nesdev.org/wiki/INES_Mapper_087) test checks crossed bank bits, writes to both ends of the latch range, isolation from PRG writes and the mapper 101 bank order. The Goonies and Super Mario Bros. reached gameplay with recorded Start and movement inputs by frame 600. Captain SkyHawk reached flight by frame 1,954. Its 128 KiB game checksum A5E0208A and separate 8 KiB instruction checksum 9D988209 select CHR RAM instead of mapping the instruction bytes as tiles.

The local Vs. System collection is separate from the retail sweep. Run `build/checks/omega-program all "$HOME/Games/NES/Versus"` after `make -f apps/nes/Makefile test-host`. Of 57 files, 27 identified by the database as supported single-board configurations showed multicolor video (24 by frame 180, three by 720). Eight were flat, two jammed and 20 were rejected. This checks startup only. The arcade RGB DAC tests check selected codes and emphasis against the [PPU tables](https://www.nesdev.org/wiki/PPU_palettes). The [VRC1](https://www.nesdev.org/wiki/VRC1) tests cover split CHR latches, independent PRG banks and four-screen wiring. The [Sunsoft-3](https://www.nesdev.org/wiki/INES_Mapper_067) tests distinguish the IRQ-enable port from the separate interrupt acknowledge mirrors and check counter underflow. Vs. Gradius and Vs. Platoon both reached gameplay by frame 1561 with coin 1 at frame 981 and Start at 1076. The timing and gun thresholds still need arcade hardware comparisons.

Run `make -f apps/nes/Makefile vs` for a [600-frame input regression](../../tests/nes/tapes/coin.gcm) using Vs. Super Mario Bros. (payload CRC32 98E3C75A) and the database linked in the README. Set `VS_ROM` and `VS_DB` to change the two file paths. The run inserts a coin, starts, runs right and jumps. At frame 600 the player reached the first pipe in World 1-1. The idle control stayed on the insert-coin screen. The target checks the replay fingerprint and compares the exported tape byte for byte. The fingerprint is a GameCom regression baseline. The synthetic cabinet tests additionally read the DIP and coin pins from the CPU and shift the serial gun into zero page.

The broader all-files sweep at `9d8b0a4` counted 3,537 images, including foreign boards, hacks and incomplete dumps. There were 2,944 early multicolor results, 20 later ones, 83 flat images, 30 jams and 460 rejects. The rejects included 408 unsupported boards, 44 size failures, four flagged NES 2.0 headers, three database size conflicts and one unreadable header. Those numbers predate Power Pad and Four Score support.

Stadium Events (CRC32 63968624 over PRG and CHR) executes a $22 jam at $8023 on frame 6. The database has no matching record. The reference continues past that opcode. The payload SHA-1 is 077a47e48770dfd03adc2db7bf1938e35d163b75. The [No-Intro catalog](https://github.com/libretro/libretro-database/blob/master/metadat/no-intro/Nintendo%20-%20Nintendo%20Entertainment%20System.dat) lists the USA headerless payload as F671AFB307E14D08419E55512D82D38F7F1DA6A8, CRC32 FCE71311. The local image differs. No bytes were changed. Without board metadata Death Race also jams, and 3-in-1 stays flat. Their headers select mappers 11 and 4 respectively. The database identifies 144 and 37.

The [Studio export check](../../apps/nes/studio/tests/export_checks.omg) pauses at frame two after editing a four-frame movie. The prefix contains only the two edited frames. Full GCM and FM2 exports include the reset and power events at frames three and four. The check reimports each file, verifies the playhead and CPU clock, and tests full export from frame zero. The command line retains its original export limit.

Run `make -f apps/nes/Makefile replay` for [checkpoint and branch verification](../../tests/nes/rewind.omg). All 24 entries from the NTSC and PAL comparison list passed (23 distinct images). It fingerprints every frame through 960, including CPU summary, raw color and emphasis, PCM, internal RAM and cartridge RAM. After the rolling checkpoint ring wraps, it checks 11 out-of-order seeks, edits Start, advances, restores a pinned branch and checks every frame of the original input again. This establishes repeatability within GameCom. The separate reference comparison tests agreement with another implementation.

A 720-frame Super Spike V'Ball (U) run with Four Score, including input from players 3 and 4, produced the same SHA-256 after GCM 5 to FM2 conversion. Mesen agreed on 715 frames. The five differing frames had 243 differing pixels in total, starting at x=190, y=4 on frame 13. Correcting rendering restart reduced the frame 17 difference from 16 to eight pixels. The updated run hash is `17e2a2f08a9faa8b121ee28e5ff941e1a1315830a4356b0110edf242f0233bed` for both movie formats. The same totals occurred in the standard two-controller comparison. The [serial port test](../../consoles/nes/core/tests/controller_tests.omg) clocks each port independently and checks both controller bytes, the signature and the first trailing bit.

The [optical input test](../../tests/nes/optical.omg) records the local Duck Hunt (JUE) through frame 576, starts from cold and replays the FM2, comparing every input. On frame 577 two branches sample the same target flash. Offscreen yielded 1,940 dark reads, while aiming at (108, 80) first asserted the active-low sensor on read 611. Run `make -f apps/nes/Makefile optical`. This checks game behavior. Physical sensor calibration remains open.

`make -f apps/nes/Makefile zapper-replay` also converts the recording to [GCM](../../tests/nes/tapes/duck.gcm) and back through Studio. Both files reproduce byte for byte with the same frame digest. [FM2 input tests](../../tests/nes/fm2_gun.omg) include independent button and trigger values, blocked light, a disconnected first port, two adjacent binary records, a 64-bit timestamp and malformed fields. The [FCEUX movie reader](https://github.com/TASEmulators/fceux/blob/master/src/movie.cpp#L311-L327) consumes 12 bytes per binary gun sample. The [Zapper driver](https://github.com/TASEmulators/fceux/blob/master/src/input/zapper.cpp#L151-L210) uses the nonzero countdown for D4 and the second mouse button for a forced miss. GameCom stores the port level on each frame, maps forced misses to Y=255 and samples its own beam for D3. Text export sets the countdown to one or zero and initializes the foreign light timestamp to zero. It preserves input levels without reproducing every FCEUX internal value. Cross-emulator shot timing remains unverified.

## Audio conversion

A synthetic cartridge toggles $4011 every half cycle of a square wave. A repeatable measurement in [the timing probe](../../tests/nes/timing.omg) uses 15 + 4N CPU clocks per period and measures the standard deviation of signed 16-bit PCM after six frames. On NTSC at N=12 (28.4 kHz), the original point sampler gave 7,147 counts. The [windowed sinc filter](../../tools/nes/kernel/main.omg) with interpolated phases gave 2.34 counts, a 69.7 dB reduction in aliased output. At N=240 (1.84 kHz), output changed from 7,157 to 7,026 counts. The automated checks require less than 12 and more than 6,500 respectively on both PAL and NTSC, and reproduce the samples after rewind. This measures digital resampling, not analog console output.

A four-second macOS profile of Super Mario Bros. 3 attributed 325 samples to recomputing the mixer every CPU cycle. Updating on possible level changes retained bit-identical PCM, pixels, emphasis, CPU registers, cycles, input polling and final RAM across the nine 720-frame cases. A paired run showed a median 13.1% speedup over the continuously recomputed filter. The comparison against the prior point sampler excluded the intentionally changed PCM.

## Profiling and throughput

A five-second sample of Super Mario Bros. 3 on `04ae98d` placed 1,851 of 3,855 self samples in the PPU tick, OAM cycle and pixel composition. The [PPU bus](../../consoles/nes/core/video/ppu_bus.omg) accounted for another 236 in video reads and A12 observation. Only boards wired to A12 now dispatch edge handling, and only when the level changes. MMC2 and MMC4 still receive the triggering pattern read after the old bank delivers data. The [edge test](../../consoles/nes/core/tests/board_tests.omg) exercises repeated high and low addresses.

In four 1,200-frame Studio runs per cartridge (before, after, after, before), Super Mario Bros. 3 (USA PRG 1) measured 504, 516, 517 and 505 fps. Super Mario Bros. (JU PRG 0) measured 505, 506, 451 and 456 fps. Doki! Doki! Yuuenchi (FFE) measured 478, 462, 471 and 471 fps. All four digests per game agreed. Only the MMC3 case showed a consistent gain in these runs.

The [timeline](../../consoles/nes/lab/timeline.omg) reserves room for the full 256 KiB of pattern RAM per checkpoint. It copies only the range the [cartridge](../../consoles/nes/core/cartridge/cartridge.omg) can address. ROM-only boards need no copy and TQROM needs 8 KiB. A [slot reuse test](../../tests/nes/rewind.omg) checks the top byte and both sides of the 8 KiB boundary. With 1,800 neutral-input frames of Super Mario Bros. 3 (USA PRG 0), always copying the full chip used 24.35–24.40 MB peak resident memory. Copying wired RAM reduced this to 16.19 MB. The same command with the earlier 32 KiB maximum used 16.07 MB. A separate run with no concurrent gate workers measured 475 and 508 fps on that earlier build and 501 and 502 fps with the new timeline. All digests agreed. These timings do not establish a reliable speedup.

The [PPUSCROLL timing change](#early-ppuscroll-write) was measured against `bf23963` with no concurrent verification workers. Each 1,800-frame Studio run used the same cartridge, cold start and neutral inputs, in before/after/after/before order. Super Mario Bros. 3 (USA PRG 0) ran at 519, 538, 537 and 534 fps. Kaiketsu Yanchamaru 2 ran at 559, 557, 550 and 550 fps. Each game reproduced its own digest on all four runs. These short runs show no consistent speed change. The G-101 neutral-input run does not reach the scroll test driven by Start. During a separate five-second sample of the interim build the two largest self-sample counts were the PPU tick (1,020) and pixel composition (545).

An eight-second sample of the native retail scan at `e21f7c1` placed 3,524 of 6,221 top-of-stack samples in the PPU tick, pixel composition, background fetch and video bus. The [background shifters](../../consoles/nes/core/video/background.omg) advance four independent 16-bit lanes in one word. Each dot still clocks the hardware. The [mux test](../../consoles/nes/core/tests/board_tests.omg) checks all 16 color values at eight fine scroll offsets with both polarities of the surrounding bits. All 98 gate comparisons and 24 seek cases passed. The complete 17,280-frame comparison report was byte-identical before and after this change.

Four pairs of 1,200-frame native CLI runs per game covered Super Mario Bros., Super Mario Bros. 3 (USA PRG 1 and Europe) and Castlevania III. Run order alternated. All 16 pairs produced identical digests. The median paired throughput change was +3.4% with 12 pairs faster and substantial scheduling noise (−23% to +51%).

A replay run with the parallel sprite units and filtered audio on Apple Silicon gave the following wall-clock rates. They include native execution, host frame transfer and rolling checkpoints. They exclude startup, seeks, window presentation and device playback. Load and CPU scheduling substantially affect these numbers.

| Game | Frames/s |
| --- | ---: |
| Super Mario Bros. | 663 |
| Super Mario Bros. 3 | 605 |
| Metroid | 403 |
| Contra | 624 |
| Mega Man 2 | 592 |
| The Legend of Zelda | 678 |
| Mike Tyson's Punch-Out!! | 706 |
| Dragon Warrior IV | 669 |
| Castlevania III | 497 |

A five-second macOS `sample` profile of the native process during Super Mario Bros. 3 at 9df87d3 attributed 1,961 of 2,690 nonblocked samples to the PPU tick, pipeline, sprite fetch and video bus. The program spent 1,218 additional samples blocked on host input. CPU instruction lifting was deferred. The subsequent change consumes sprite slots as pixels leave the pipeline and coalesces uneventful NTSC vblank dots. Comparing 61db9e7 with 48b27e2 gave identical frame streams and RAM across the nine titles. Median throughput change across titles was +4.7% in one paired run, ranging from −2.7% to +12.7%.

A paired run with the parallel sprite units and DMC fixes matched all nine 720-frame streams and final RAM against a binary with the DMC fixes alone. The more faithful sprite clocks cost a median 4.4% in CPU throughput in this run.

Compare saved and current studio executables using the same cartridge, inputs and frame count. Pass the earlier replay digest to the second run with `--expect`. This checks registers, cycle count, polling, video, emphasis, PCM and final RAM.

## Limits

- Standard controllers, Four Score, Power Pad, an approximate port 2 Zapper and selected Vs. panels. iNES and the [supported NES 2.0 subset](../../consoles/nes/core/cartridge/ines.omg) allow at most 2 MiB of combined PRG and CHR. Disk System and other specialty devices remain unsupported.
- Power-up memory, bus leakage, unstable instructions, mapper revisions, exact DMA conflicts and rendering-time register races need further hardware testing. PAL has fewer independent timing checks than NTSC.
- Analog emphasis and audio mixing are approximations. MMC5 split and expansion audio have synthetic coverage only. Sunsoft 5B audio has synthetic coverage only. Save size follows recognized RAM wiring. Unidentified boards still use 8 KiB.
- Checkpoints are session-local. Reopening a movie replays from power-on. Subframe events can be scripted in GCM text.
