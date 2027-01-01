# `consoles/gamecube/hardware` — Nintendo GameCube (`DOL-001`) Physical & RTL Hardware Package

Pure-Omega Fabrica hardware package (`nostalgia_console_gamecube_hardware`) containing GameCube **Flipper** `.fab` RTL circuits, manufacture-ready `DOL-CPU-01` / `DOL-CTRL-01` / `DOL-ODD-01` PCBs, sculptural `DOL-001` enclosure + internal mechanics CAD, `DOL-002` multi-rail power/thermal solver, and the reusable 1:1 PBR sculpted 3D CAD mesh (`dol_sculpt.omg`, `dol_mesh.omg`).

Strictly respects Rule 3 of `docs/dependency-rules.md`: depends only on external `Fabrica` foundations and `{omega}` — zero imports of `apps/workbench/` or `host/`.

## Contents

| Path | Role |
| --- | --- |
| [`board.fab`](circuits/board.fab), [`gc_vi.fab`](circuits/gc_vi.fab), [`gc_pi.fab`](circuits/gc_pi.fab), [`gc_di.fab`](circuits/gc_di.fab), [`gc_si.fab`](circuits/gc_si.fab), [`gc_exi_mi.fab`](circuits/gc_exi_mi.fab) | Gate/register-level Flipper RTL `.fab` models (VI NTSC timing, PI IRQ, DI lid interlock, SI JOYBUS, EXI SPI + MemCard hot-unplug, MI MARR protection) |
| [`dol_pcb.omg`](board/dol_pcb.omg), [`dol_odd_pcb.omg`](board/dol_odd_pcb.omg) | 4-layer `DOL-CPU-01` motherboard, 2-layer `DOL-CTRL-01` front daughterboard, 2-layer `DOL-ODD-01` optical drive PCB, and cross-board FFC interconnects |
| [`dol_enclosure.omg`](enclosure/dol_enclosure.omg), [`dol_internals.omg`](enclosure/dol_internals.omg) | Sculptural `150 × 161 × 110 mm` `DOL-001` enclosure CAD, ODD carrier bracket, finned heatsink, M3 chassis bosses, STL/OBJ/3MF build plates |
| [`dol_power.omg`](board/dol_power.omg) | `DOL-002` `12V` (`3.25A`, `39W`) 4-rail power & thermal model |
| [`dol_sculpt.omg`](enclosure/dol_sculpt.omg), [`dol_mesh.omg`](enclosure/dol_mesh.omg) | Reusable 1:1 PBR 3D sculpted CAD mesh builder, 128-part parent-child kinematics solver, and `512 × 512` baked PCB texture generator (consumed downward by `apps/workbench/`) |
| [`sources_fixture.omg`](circuits/sources_fixture.omg), [`tests_helpers.omg`](tests_helpers.omg), [`tests_fab.omg`](tests_fab.omg), [`tests_physical.omg`](tests_physical.omg), [`tests.omg`](tests.omg) | Fabrica `.fab` RTL & physical PCB/CAD/power verification suite |
