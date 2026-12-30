# Standard controllers

[driver.omg](driver.omg) owns the two pad shift registers, latch drivers and automatic reader. [Timing](../../clock/timing.omg) schedules the first edge at VBlank and advances the reader on the master clock, including refresh and DMA. [I/O](../io.omg) routes manual reads and latch writes through the same lines. SGC1 supplies one pair of port values per field.

An idle pad and an empty socket both return zero for all 16 automatic reads. The next manual clock reads one for a pad and zero for an empty socket. See the [Fullsnes controller ID table](https://problemkaputt.de/fullsnes.htm) and the [XBAND comparison](../../cartridge/xband/README.md#controller-detection). In SGC1, `----` disconnects a port for the run. A subsequent button mask reconnects it. The sentinel stays outside the 16-bit word and never shifts onto the data wire. Connection changes occur at field boundaries. The model makes no claim about electrical transients or connecting partway through a latch pulse.

The divider follows [Anomie's timing notes](https://github.com/gilligan/snesdev/blob/master/docs/timing.txt). The first NTSC read starts at dot 74.5 on line 225. Later starts fall on the same 256-clock grid. The divider runs through the short scanline. The sequence uses the [separate read and write edges](https://github.com/bsnes-emu/bsnes/pull/351) and models early cancellation after the S-CPU-A observations below.

| Master clocks from start | Action |
| ---: | --- |
| 0 | Check $4200 bit 0. If enabled, raise the automatic latch, clear JOY1 and JOY2 and assert busy. |
| 128 | Release the automatic latch. The pads capture buttons when both latch drivers go low. |
| 256 through 4,096, every 256 | Read one bit from each port. A manual read can consume a bit on its own port. |
| 384 through 4,224, every 256 | Shift the sampled bits into JOY1 and JOY2. The final shift clears busy. |

Dropping enable during the latch pulse releases the automatic latch. Busy survives until the first sample, when a disabled reader stops without consuming a bit. Once sampling has begun, clearing enable stops the transfer and leaves the partial words visible. [Tests](tests.omg) cover latch overlap, interleaved manual reads, cancellation, re-enabling and divider phase. The [checkpoint test](../../../lab/tests.omg) restores between sample and shift. [Replay](../../../lab/replay.omg) compares both ports, pending bits, latch drivers, phase, deadline, poll count and NMITIMEN each field.

## Hardware comparisons

Use Marcus Rowe's [test cartridges and recordings](https://github.com/bsnes-emu/bsnes/issues/322#issuecomment-2952297191) and [source](https://github.com/undisbeliever/snes-test-roms/tree/ac6ef8006809c0ff5dabc8ff137a4623967697fe/src/hardware-tests/auto-joypad). The ZIP SHA-256 is `a22f033b08d77b00948974997732be51c85d5417cc4b48161566cdce2e8b48e3`. Extract it under `build`. From the repository root, with the [headless player](../../../README.md) built, run for example

```sh
roms=build/auto-joypad-tests-and-results/binaries
printf 'SGC1\n2400 8000 0000\n' > build/hold-b.sgc
build/engine/omega-program 360 --verify build/hold-b.sgc < "$roms/14-clear-autojoy-after-autojoy-active.sfc" > build/clear.ppm
build/engine/omega-program 2400 --verify < "$roms/11-clear-autojoy-timing-test.sfc" > build/timing.ppm
```

All 14 binaries replayed deterministically. Tests 01, 05, 11 and 12 ran for 2,400 fields with A, B, X and Y held. The others ran for 360 fields with B held for 02, 09, 13 and 14, and A alone for the rest. The following comparisons use the displayed hexadecimal values from the NTSC 2/1/3 console in `recordings/3chip`. Delays are decimal master clocks.

* **01** reported OPHCT start $2B–$71 and end $4C–$9A. The author observed start minima $2B–$2D, maxima $6F–$71, end minima $4B–$4C and maxima $9A–$9C across resets. These counters include polling and beam latch latency. In `0f13559` a 360-field run showed $09–$10 and $2A–$32.
* **05** reached minimum $36 with both interrupted and completed rows, as in capture 05b.
* **11** matched all seven min/max pairs in 11b. Delays 0, 64, 128, 192, 256, 384 and 512 gave 06–08, 04–06, 02–04, 01–02, 01–01, 01–01 and 01–01. The old reader showed FF throughout.
* **12** at delay 200 gave 00–36. Capture 12a shows 00–00 and 12b shows 00–36. At 202 through 206 the emulator stayed at 00 while 12b occasionally reached 36. A fixed reset phase does not reproduce every observed boundary.
* **14** with B held gave JOY1 $0000 and manual $8000 in all 16 rows, matching the recording. The old reader gave $8000 and $FFFF.

The remaining tests exercise late enables, latch contention and manual reads. The recordings include live changes of buttons. No field-aligned input trace was available for them. Console revision, reset phase, reads coincident with a clock edge, PAL and nonstandard peripherals need further measurements.
