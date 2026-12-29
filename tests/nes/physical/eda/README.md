# NES-001 board checks

Run `make -C tests/nes/physical eda-test` from the Nostalgia root. This stages
[Fabrica 61774e2](https://github.com/CathedralOS/Fabrica/tree/61774e285bd64b92861c64a89a4178cccab7a472)
in `build/eda/Fabrica-61774e2`, separate from the [live receiver](../README.md).
Use a development Omega SDK with `slice.bytes_equal`. Place the SDK in
`build/eda/sdk`, supply `EDA_OMEGA=/absolute/path/to/omega`, or use
`omega` on PATH. GameCom's desktop SDK lacks that library function.
The tested macOS arm64 compiler reported 0.1.0-dev with no revision and
SHA-256 `f565f52776218a352668f58f5a393d36891c899dcb6ca2c9d4f784373211fd51`.

## What the tests establish

- [Connector](connector.omg) compares an independent [socket pinout](https://www.nesdev.org/wiki/Cartridge_connector)
  with the [console's cartridge model](../edge/cartridge.omg) in receptacle
  order. Fabrica allows 40 mates per link, so each face has a separate
  36-contact test. The 93.5 mm tongue, 2.50 mm pitch and 12 mm fingers
  use [measured cartridge dimensions](https://www.nesdev.org/wiki/NES_cartridge_dimensions).
  A 1 mm square spring contact and 5 V signal domain are assumptions.
  Exchanging pins 62 and 63 must report exactly two mismatches.
- [Mask ROMs](roms.omg) check the signals on all 28 pins for 16 and 32 KiB
  program chips and the 8 KiB graphics chip against the independent socket
  table. The live harness uses the same [cartridge contacts](../edge/mask_rom.omg).
  This checks logical assignments only. It adds no copper or land patterns.
- [Routing fixtures](nes_pcb.omg) model eleven motherboard nets and five
  cartridge nets. Their paired contacts are ground (1), CPU A0 (13),
  +5 V (36), PPU A10 (63) and CIC clock (71). The schematic pad locations
  in these fixtures do not define a mating connector.
- [Exports](exports.omg) check modeled copper for opens, shorts and
  design-rule violations. The tests parse Gerber and drill data, build an
  archive in memory and check KiCad object counts and connectivity after
  reading the board back. They do not establish a lossless round trip.
- [Power](power.omg) compares two assumed loads on a nominal 7805 supply.
  The source voltage, currents, heatsink and ambient temperature are model
  inputs. Measurements of a particular console are still needed.

**These are development fixtures. Do not order boards from them.**
The connector tests do not route the full CPU and PPU buses. The boards
still need verified land patterns, complete schematics, placement, holes,
full copper routing and electrical and mechanical validation. The emulator's
external receiver tests run independently of these PCB checks.
