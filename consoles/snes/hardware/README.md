# Cartridge edge and external RGB monitor

[display.omg](display.omg) connects the NTSC video source to a detachable RGB cable and an external digitizer. [slot.omg](slot.omg) connects the CPU address and read lines to a cartridge. Both run as the dependency-free Omega package `nostalgia_snes_hardware`. The separate [Fabrica bench](../../../tests/snes/fabrica/bench.omg) compares those paths against a digital circuit and emits the received test picture.

## Connect the console

- For a CPU read, call `slot.drive(address, false)`. The resulting edge exposes active-low ROM and work RAM selects. For a single mask ROM, `slot.rom_address(edge, hirom)` routes address lines. `slot.sample` accepts power-of-two images from 32 KiB through 4 MiB and returns the previous data bus value with `driven = false` if the chip cannot drive the bus. Cartridge-specific SRAM, coprocessors, non-power-of-two mirroring and bus arbitration belong to the caller.
- For live scanout, start with a zeroed `display.Display` and call `display.tick` every master clock, including blanking. Pass the final BGR555 pixel, forced blank state and contact mask. Bits 0 through 5 connect red, green, active-low composite sync, blue and the two ground returns. Use `video.RGB_CABLE` for a seated cable, 61 for an open green wire and 0 to unplug.
- Alternatively, at the start of a field call `display.frame` with a full 256 × 224 or 512 × 224 array of BGR555 words and the contact mask. Retain the display across calls. A cold monitor acquires vertical sync during the first field. A true return means the monitor sampled all 57,344 or 114,688 pixels. Read `display.picture` for the active slice and `d.monitor.locked` for sync. Removing the cable drops lock and leaves the capture memory untouched. A mid-field call fails without advancing the scanner.

The receiver in [monitor.omg](monitor.omg) sees only quantized RGB, sync continuity and the sync level. It recovers line and field position from the low pulse widths, using the same nominal sample frequency as the source. There is no coordinate side channel. For live wide output set `d.monitor.wide` before scanout. The frame helper sets this digitizer option from the source length. Wide sampling uses the second clock of each two-clock interval. Narrow sampling uses the third clock of four.

## Standalone adapter RAM

[adapter.omg](adapter.omg) routes CPU address lines to 32 KiB of workspace. Pro Action Replay exposes four 8 KiB pages at $6000–7FFF in banks $00, $02, $04 and $06. X-Terminator 2 exposes 32 pages of 1 KiB at $2C00–2FFF in banks $00–1F. See the Pro Action Replay SRAM and X-Terminator memory map sections of [Fullsnes](https://problemkaputt.de/fullsnes.htm).

[Cartridge identification](../core/cartridge/adapter/layout.omg) examines reset setup and vectors because these 32 KiB firmware images lack ordinary game headers. [Memory](../core/bus/memory.omg) selects BIOS ROM in bank zero. Unpopulated ROM space retains the data bus value. [Checkpoints](../lab/checkpoint.omg) preserve workspace. Cold power clears it, assuming no battery. These are [menu tests](../../../tests/snes/catalog/SWEEP.md#adapter-menus) with empty slots. Switches, pass-through cartridges, expansion ROMs and code hardware are outside the model. Board mirrors and power retention still need physical checks.

The [Gamars FC-301](../core/cartridge/adapter/README.md) has its own 2 KiB RAM window and address-driven BIOS latch. See [tests.omg](tests.omg) for serial and parallel selection checks.

[copier.omg](copier.omg) decodes the 8 KiB BIOS pages and workspace selects used by Front Fareast and Sane Ting. [Firmware tests and wiring assumptions](../core/cartridge/adapter/README.md#paged-copier-firmware) describe the traces behind the latch model.

## Run the checks

Run from this directory with Omega on PATH. The local Omega SDK works on Apple silicon.

```sh
export PATH="$PWD/../../../build/sdk/bin:$PATH"
omega build --compare-tests build.omg
```

The package tests compare native execution with Psi for cartridge selection, open lines, alternate short scanlines and monitor capture. They need no other repositories or cartridge images.

### Optional Fabrica comparison

[Fabrica's GBA sample](https://github.com/CathedralOS/Fabrica/tree/6a8c0956c8d3cf58cd66f1c066b98bddfaa5b0c2/samples/gba_lcd) uses separate timing and raster components. Here [board.fab](fabrica/board.fab) connects the [cartridge socket](fabrica/slot.fab) and [video circuit](fabrica/rgb.fab). The circuit drives Multi-out lines, which the Omega monitor samples. The mask ROM byte is an external input because Fabrica's built-in ROM is limited to 64 KiB.

With a working Fabrica CLI, use its `check` and `omega` commands below. For the local Omega SDK (`dc282c6`), prepare the pinned CLI once in an ignored checkout. The [compatibility patch](fabrica/omega-0.1.0.patch) adds a macOS ARM64 entry point and replaces two newer slice helpers in the CLI source path. It leaves the circuit evaluator and code generator untouched.

```sh
git clone https://github.com/CathedralOS/Fabrica.git build/cli
git -C build/cli checkout --detach 6a8c0956c8d3cf58cd66f1c066b98bddfaa5b0c2
git -C build/cli apply ../../fabrica/omega-0.1.0.patch
omega build --offline --build-dir build/fabrica-cli build/cli/build.omg
```

Regenerate the circuit after any netlist edit. A zero exit status verifies the checks before writing the PPM picture to standard output.

```sh
mkdir -p ../../../tests/snes/fabrica/generated
build/fabrica-cli/omega-program check fabrica/board.fab
build/fabrica-cli/omega-program omega fabrica/board.fab > ../../../tests/snes/fabrica/generated/board.omg
omega build --offline --build-dir build/bench ../../../tests/snes/fabrica/build.omg
build/bench/omega-program > build/ramp.ppm
build/bench/omega-program --wide > build/ramp512.ppm
shasum -a 256 build/ramp.ppm build/ramp512.ppm
```

The two-field comparison checks 714,732 master clocks, including the short line in field two. It drives synthetic cartridge addresses, data and insertion state, tests each of 64 cable contact combinations during startup and checks each received sample's clock, position and value. The second field contains a color ramp with the green wire open on rows 96 through 127 and forced blank on row 223. The separate raster test sends all 32,768 colors through the embedded display and then unplugs the cable.

The wide ramp toggles the blue low bit every other sample. It checks 114,688 positions at two master clocks per sample. Its PPM is 344,079 bytes with SHA-256 `26bb35b3deaa47f626baea17fc77bd8e940544cfc59fdbd563ae57116221f29c`.

The narrow PPM is 172,047 bytes with SHA-256 `3504215060aa765a4e61371239c53d530880eaa3415fe0801c5945bcfeff5bed`. Exit codes 1–2 indicate initialization or drive failure, 3–4 address selection or cartridge data, 5 beam timing, 6 cable values, 7 capture, 8 field length or count, 9 output and 10 the raster test.

### Boot the NMI diagnostic

After generating the netlist and building the bench above, run these commands from this directory. The bench also needs the matching Silicon processor packages next to SuperGameCom.

```sh
omega build --offline --build-dir build/probe ../../../tests/snes/nmi/build.omg
build/probe/omega-program > build/nmi.sfc
build/bench/omega-program --boot < build/nmi.sfc > build/received.ppm
shasum -a 256 build/received.ppm
```

[boot.omg](../../../tests/snes/fabrica/boot.omg) connects Silicon's W65C816 bus to the generated board. The reset vector and instruction fetches traverse the generated address decoder, mask ROM offset and data mux. A separate 32 KiB array answers the ROM pins one clock after the address settles. The circuit advances once per master clock through bus waits and refresh. The bench compares its beam counters with the console timing model after each interval.

The Omega PPU supplies the last completed field to the circuit. The receiver recovers sync from the RGB cable during field one and captures field three, which carries the second PPU picture. The [diagnostic](../../../docs/snes/VERIFICATION.md#nmi-sampling-cartridge) should produce 57,344 green samples and store 1 at WRAM $0001. The received PPM matched the headless result byte for byte with SHA-256 `49996470e856c1ca1ecaa2707bd59999f6a0bf75e853c6ca29fac4a001b9c857`.

The boot mode targets this one diagnostic. It handles bank-zero work RAM and I/O, NMI and a plain NTSC LoROM. It omits DMA, sound, IRQ and expansion chips. Status 11 indicates initialization or input size, 12 reset fetch, 13 a bus or timing error, CPU stop or unsupported DMA, 14 incomplete capture and 15 the wrong color or counter. Empty input, a changed reset vector and a changed palette yielded 11, 12 and 15 respectively.

## Evidence and limits

- [SNESdev cartridge connector](https://snes.nesdev.org/wiki/Cartridge_connector) and [memory map](https://snes.nesdev.org/wiki/Memory_map) describe the address bus, strobes and LoROM/HiROM wiring. The detachable cartridge follows the boundary in [Atlantis](https://github.com/CathedralOS/Atlantis/blob/f860cbf10a53752fd2efca4237637d215a814fc6/core/cartridge.omg).
- [Multi-out pinout](https://gamesx.com/wiki/lib/exe/fetch.php?media=schematics%3Apinout_av_multiout.pdf) identifies the six contacts used here. [Fullsnes](https://patrickjohnston.org/ASM/ROM%20data/snestek.htm) documents S-PPU2 pins 95–97 and 100, sync polarity and the 1,360-clock alternate line at V=240.
- The 256-dot aperture uses dots 22–277, an estimate in [Anomie's timing notes](https://github.com/gilligan/snesdev/blob/master/docs/timing.txt). Sync assumptions follow the [MiSTer constants](https://github.com/MiSTer-devel/SNES_MiSTer/blob/master/rtl/PPU_PKG.vhd) and [PPU counters](https://github.com/MiSTer-devel/SNES_MiSTer/blob/master/rtl/PPU.vhd). The model uses a 92-clock low pulse at H=1184 and inverts it for three lines beginning at V=236. These phases need comparison with hardware captures.

Agreement between the netlist and the Omega code checks internal consistency. The default bench supplies synthetic transactions and pixels. The boot bench executes a diagnostic using the Omega CPU and PPU. Neither measures a board or emulates analog voltage, impedance, slew, cable delay, composite encoding, audio, a CRT, mechanical dimensions, CIC, PAL, overscan or interlace.

## Revisit with Fabrica manufacturing support

The pinned CLI above reproduces the digital experiment. When revisiting geometry, check the current Fabrica revision and its export and manufacturing checks. Record the tool revision, board revision and measured dimensions with the model. Preserve the electrical bench as a regression when changing the mechanical design.

Start with a documented board and its actual mating parts. Verify the edge contact pitch, plating, board thickness, socket insertion depth, mounting holes, shell clearance and cable orientation against measurements. Keep the console connector and cartridge connector on separate assemblies. For a Super FX board, include the work RAM and check whether the clock comes from the slot or an on-board oscillator. The existing digital circuit supplies no fabrication drawings or validated mechanical dimensions.
