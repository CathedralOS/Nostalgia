# NES-001 physical harness

Start at [nes.omg](nes.omg). This optional Omega package connects the GameCom
core to a model of a front-loading NTSC NES, a seated cartridge, two RCA
cables and an external composite receiver. It uses Fabrica’s
[series contacts](https://github.com/CathedralOS/Fabrica/blob/6a8c0956c8d3cf58cd66f1c066b98bddfaa5b0c2/source/electrical/contacts.omg)
and [turned geometry](https://github.com/CathedralOS/Fabrica/blob/6a8c0956c8d3cf58cd66f1c066b98bddfaa5b0c2/source/geometry/turning.omg)
packages directly. The CPU, PPU, APU, mapper and controller state stay in
GameCom and Silicon. There is no duplicate console core.

## Run

From the Nostalgia root, with the normal Omega SDK and Silicon checkout available,
run these targets. The first build stages the pinned Fabrica checkout in
`build/hardware/Fabrica`. For a local clone, pass an absolute path as
`FABRICA_REPO=/path/to/Fabrica` on the first invocation.

```sh
make -C tests/nes/physical test
make -C tests/nes/physical layout
make -C tests/nes/physical nrom-test
make -C tests/nes/physical capture ROM="/absolute/path/to/cartridge.nes" FRAME=180
```

The outputs are `build/hardware/layout.ppm` and `build/hardware/screen.ppm`.
The layout is a component placement drawing, with both sides of the cartridge
edge in connector order and an enlarged RCA section. The capture target boots
an iNES cartridge from reset with neutral controllers. The default is frame
180. Use the receiver directly to pipe consecutive frames to a player, or to
inspect the waveform without the RGB decoder.

```sh
build/hardware/capture/omega-program 600 --stream < "$ROM" > build/hardware/movie.ppms
build/hardware/capture/omega-program 180 --wire < "$ROM" > build/hardware/signal.u16le
build/hardware/capture/omega-program 600 --signal < "$ROM" | build/hardware/monitor/omega-program > build/hardware/received.ppms
```

* The first output is a sequence of binary P6 images, 256 × 240, one per
  frame from power-on. Each image is 184,335 bytes including its header.
  The program runs unpaced. A consumer can present it at approximately
  60.1 frames per second.
* The second output is a single frame of 240 scanlines in display order.
  Each line has 2,728 unsigned little-endian 16-bit millivolt samples, starting
  at dot zero. The total size is 1,309,440 bytes. Horizontal sync, blanking,
  burst and borders are present. The vertical blanking interval is outside
  this capture window. These are digital measurements for another program.
* The third command connects two separate processes by a continuous
  unsigned little-endian 16-bit millivolt stream. Each field starts on
  line zero and carries 262 lines, including vertical sync. At eight
  samples per dot a field takes 1,429,472 bytes or 16 fewer when the
  pre-render line is short. No headers or clock markers cross the pipe.
  The [monitor](monitor/main.omg) waits for three wide sync pulses,
  checks horizontal pulse spacing and recovers color phase on each row.
  It emits the first complete P6 picture after acquisition, so expect
  599 pictures from this command. It discards partial or unlocked pictures.
* With no option the executable sends just the requested P6 image. Frame
  zero runs the built-in diagnostic without reading a ROM. With `--stream`
  or `--signal`, zero drives an eight-field color test instead.

## Follow a signal

1. [cartridge.omg](edge/cartridge.omg) maps all 72 contacts, including the A10/A11
   reversal. `mate` checks the intended pad under each spring. A centered row
   at 2.50 mm pitch starts 3 mm from the tongue edge. The point-contact model
   uses the middle of each finger as the default seat. Depth, clamping and
   lateral alignment can be varied. A missing non-expansion contact rejects
   the assembly. The model does not infer what a dirty contact, short or
   partially inserted cart would do.
2. [motherboard.omg](motherboard.omg) associates each contact with a selected
   device and DIP lead. A zero lead denotes an unresolved package pin.
   [nrom.omg](nrom.omg) independently checks the reset vector for fixed
   16 and 32 KiB mapper-zero boards by selecting PRG with M2 and A15,
   sampling address fingers and returning data through D0–D7. It checks
   the two-screen nametable solder bridge against the core. For an 8 KiB
   graphics ROM it compares every pattern byte at cold boot. Each read
   goes through the modeled PPU address pins and back through all eight
   data leads. The [DIP-28](edge/mask_rom.omg) follows the standard
   [mask ROM pinout](https://www.nesdev.org/wiki/Mask_ROM_pinout).
   The modeled wiring assigns PRG /CE to /ROMSEL and /OE to ground,
   CHR /CE to PPU A13 and /OE to PPU /RD. These assignments assume
   one NROM layout. Other package variants and mapper circuits are
   outside this test.

   For an assembled NROM board, the harness resolves both address halves
   and all 256 data values through the contacts before reset. It checks the
   16 KiB mirror and 32 KiB decode. Every live PRG and 8 KiB CHR-ROM read
   uses those [socket tables](../../../consoles/nes/core/cartridge/rom_bus.omg). They describe wires and
   contain no cartridge bytes. Two-screen CIRAM reads and writes follow
   the selected A10/A11 bridge. The core supplies the read strobes, with
   no propagation delay. CHR RAM, four-screen storage and other mappers
   still use the ordinary memory paths. The [diagnostic](capture/diagnostic.omg)
   perturbs address lines, data lines and the bridge after boot to detect
   bypassed connections.

   `nrom-test` uses Ice Climber and Super Mario Bros. PRG 0. For each
   game it runs 12 fields through both receiver paths and compares
   the 11 complete pictures after synchronization.
3. [cables.omg](cables.omg) checks the power path and each RCA plug at
   both ends. A powered, seated system can run with either cable unplugged.
   Use `nes.frame` with the normal two-controller bitfield. Call `nes.audio`
   for the available mono PCM count and `nes.video` for a terminated
   scanline. Discard the destination if a video call returns false.
4. [composite.omg](composite.omg) derives phase from actual accumulated
   PPU ticks, including a skipped pre-render dot and any instruction or DMA
   overshoot. Each visible dot drives eight samples at approximately
   42.95 MHz. The 12-phase carrier, hue, brightness and emphasis choose
   measured voltage levels. A fixed-point, voltage-dependent one-pole
   response approximates the 2C02G’s differential phase distortion.
5. [receiver.omg](receiver.omg) sees only millivolts. It checks the sync
   edges, recovers the carrier from burst, integrates one period around
   each pixel and decodes YUV to RGB. The black and white points are
   312 and 1,100 mV. This receiver can produce genuine composite color
   fringing. Compare `--wire` and the unmodified core samples when
   investigating a rendering error.

The applications start in [capture/main.omg](capture/main.omg) and
[layout/main.omg](layout/main.omg). The tests compare native and Psi execution
for contact geometry, pin routing, ROM select, cable opens, waveform levels,
all twelve burst alignments and layout probes. The native
[diagnostic](capture/diagnostic.omg) boots a small original program, waits
for two vertical blanks, writes a white backdrop through the PPU registers
and checks the received voltages and RGB values while disconnecting the
audio and video paths independently. A second test enables rendering, locks the CPU
with KIL, begins listening mid-line and checks seven recovered pictures
byte for byte. The eight-field waveform matched all 11,435,712 bytes
from the earlier JMP loop under the same conditions. Dropping a sample midway through scanout must cause loss
of that picture followed by recovery on the next field.

## Board checks with Fabrica

The [PCB checks](eda/README.md) use a separate Fabrica revision and a newer Omega SDK.
Run `make -C tests/nes/physical eda-test` to exercise both 36-contact faces, representative
copper routes, export formats and the nominal power model. The board fixtures are
incomplete and unsuitable for manufacturing.

The [Makefile](Makefile) pins the tested revision. Before adopting a new fabrication release, compare its connector, footprint and board rules in a separate build directory and rerun the layout, contact and signal tests. Keep calibration tied to the exact NES-CPU-07 revision. The Super NES has its own board revisions, cartridge edge and AV connector.

The drawing is a reference model. A production design still needs a measured board outline, stackup, plated holes, mounting and enclosure tolerances, verified component land patterns, netlist and routed copper. Check continuity against a known board, run electrical and fabrication checks with the intended manufacturer's constraints, and review exported drill, layer, assembly and parts files before ordering.

## Evidence and limits

* The [NES-CPU-07 component photograph](https://boardmaps.silvestron.com/nintendo-entertainment-system/NES-CPU-07)
  is the basis for the rectangular board bounds and 19 placements. The
  component side faces the viewer with the front edge at the top. The
  estimate of 113 µm per source pixel comes from 19 intervals of 2.54 mm
  between the end DIP pins. The envelope omits cutouts, routing, screw
  holes and most passives. These estimates have no manufacturing tolerance.
* Signal references include the [NES-001 schematic redraw](https://retrotechwiki.com/NES-001_Schematic),
  [cartridge connector](https://www.nesdev.org/wiki/Cartridge_connector),
  [CPU](https://www.nesdev.org/wiki/CPU_pin_out_and_signal_description),
  [PPU](https://www.nesdev.org/wiki/PPU_pinout),
  [address decoding](https://www.nesdev.org/wiki/CE_Decoder) and
  [NROM wiring](https://www.nesdev.org/wiki/NROM).
  The [measured EWROM cartridge outline](https://www.nesdev.org/wiki/NES_cartridge_dimensions)
  supplies the nominal edge dimensions. Coordinates count up from contact
  1 on the top row and 37 below. When looking at the cartridge label,
  contacts run from 36 to 1 left to right.
* The jack uses the diameters of a [generic RCA jack](https://www.addicore.com/products/rca-jack-black)
  and a [3.2 mm plug](https://www.farnell.com/datasheets/2645248.pdf).
  The 8.8 mm sleeve length is a photo estimate. The seat, internal bore
  and insertion threshold are assumptions. Each load has an ideal isolated
  return. Audio retains the core’s PCM units. Cable loss, RF modulation,
  power transients and CIC behavior are outside the model.
* [NTSC voltage measurements, phase and timing](https://www.nesdev.org/wiki/NTSC_video)
  and [PPU frame timing](https://www.nesdev.org/wiki/PPU_frame_timing)
  inform the encoder and receiver. The 30 ns full-white time constant is
  an approximation. The optional connector samples backdrop, grayscale
  and emphasis at the borders. Random-access lines use two cycles of
  initial settling. Continuous output carries filter state across lines
  and field boundaries. PAL is unsupported.
* The [PPUSim timing circuit](https://github.com/emu-russia/breaknes/blob/215ab82e5ebaeab59312bbe8b38f03ea5429ce39/Chips/PPUSim/fsm.cpp)
  provided a cross-check on pulse positions. In the cable coordinates,
  horizontal sync occupies dots 277 through 301, burst 306 through 320.
  Three broad pulses start at dot 277 of lines 244 through 246. Each is
  318 dots low followed by a 23-dot gap. The monitor expects a fixed
  sample rate and a clean digital capture. Agreement with the direct
  decoder does not establish an oscilloscope match to a particular console.
