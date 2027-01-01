# `consoles/wii/hardware` — Nintendo Wii (`RVL-001`) Physical & RTL Hardware Package

Pure-Omega Fabrica hardware package (`nostalgia_console_wii_hardware`) containing Wii **Hollywood** `.fab` RTL circuits (reusing GameCube Flipper `gc_vi.fab`/`gc_pi.fab` via Rule 3c), the 4-layer `RVL-CPU-01` motherboard PCB, sculptural `RVL-001` vertical tower enclosure + 12°-angled display stand CAD, and the `RVL-002` `12V` 5-rail power/thermal solver.

## Contents

| Path | Role |
| --- | --- |
| [`board.fab`](circuits/board.fab), [`hollywood_ipc.fab`](circuits/hollywood_ipc.fab), [`hollywood_mem2_prot.fab`](circuits/hollywood_mem2_prot.fab), [`hollywood_crypto_nand.fab`](circuits/hollywood_crypto_nand.fab) | Gate/register-level Hollywood SoC RTL `.fab` models (dual-CPU IPC doorbell, `HW_AHBPROT`/`HW_MEM2_PROT`, SLC NAND FSM, AES-128-CBC + SHA-1 DMA engines) wired to Flipper VI/PI |
| [`rvl_pcb.omg`](board/rvl_pcb.omg) | 4-layer `190 × 135 × 1.6 mm` `RVL-CPU-01` motherboard PCB (Broadway, Hollywood, 64 MiB GDDR3 MEM2, 512 MiB SLC NAND, Wi-Fi, Bluetooth, 4× GC ports, Gerber X2, KiCad 8, bare-board ZIP) |
| [`rvl_enclosure.omg`](enclosure/rvl_enclosure.omg) | Gloss White `44 × 157 × 215.4 mm` sculptural enclosure + 12°-angled silver vertical display stand, STL/OBJ/6-part `.3mf` build plate |
| [`rvl_power.omg`](board/rvl_power.omg) | `RVL-002` `12V` (`3.7A`, `44.4W`) 5-rail power & thermal model |
| [`sources_fixture.omg`](circuits/sources_fixture.omg), [`tests_fab.omg`](tests_fab.omg), [`tests_physical.omg`](tests_physical.omg), [`tests.omg`](tests.omg) | Fabrica `.fab` RTL & physical PCB/CAD/power verification suite |
