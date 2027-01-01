# PlayStation 1 SCPH-1001 / PU-8 Physical Hardware (`consoles/ps1/hardware`)

Fabrica-integrated physical hardware engineering package (`nostalgia_console_ps1_hardware`) for the PlayStation 1 SCPH-1001 / PU-8 console, strictly freestanding (`reaches none`) with zero `apps/workbench/` or `host/` dependencies.

## Contents

- `board/pu8.omg`: PU-8 motherboard QFP ICs, dual crystal clocks (33.8688 MHz / 53.2034 MHz), 3-rail `power_tree`, and CXA1645M video encoder.
- `drive/ksm440.omg`: KSM-440ACM optical drive CLV spindle mechanics, disc inertia, radial laser sled, and lid interlock switch.
- `cables/av_multiout.omg` & `capture/external_sink.omg`: AV Multi-Out / RCA cables and external CRT capture sink.
- `digital/`: `.fab` RTL blocks (`ksm440_spindle.fab`, `ps1_av_sync.fab`).
- `manufacturing.omg`: Verified manufacturable outputs — 4-layer PU-8 carrier PCB (0 DRC / 0 opens / 0 shorts / 11-file bare-board Gerber ZIP / lossless KiCad 8 round-trip), Fabrica `#82` ISO 10303-21 STEP AP214, 2D SVG Technical Blueprint, watertight 3MF build plate, print DFM / STL / OBJ, PCB-driven M3 bosses, interlocking parting lips, and 16/16 PCBA parity.
- `ps1_mesh.omg` & `ps1_cables_crt.omg`: Reusable Fabrica `#82` sculpted 3D PBR CAD enclosure (zero trademarked logos, hollow stepped-deck wings, 48-sided domed CD lid, deep open-mouth recessed sockets, underside screw wells & Phillips screws, 16-sided circular Bezier cables, and smooth-lofted Yaroze PVM-14 CRT).
- `machine.omg`: Live `Ps1PhysicalMachine<'mem>` coupling `nostalgia_console_ps1` silicon to physical hardware models.
- `tests.omg`: Full Psi + native `--compare-tests` hardware verification suite.
