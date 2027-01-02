# Sega Genesis Model 1 (`MK-1601` / `VA6`) Hardware & Solid-Kernel CAD

Pure-Omega (`reaches none`, zero heap allocation, `wasm32_freestanding`-compatible) physical hardware specification, 2-layer `VA6` & `MK-1650` PCBs, dual-`L7805` linear power/thermal solver, and 12 compiled watertight 2-manifold dual-plane-AO FCAD v4 CAD parts for the Sega Genesis Model 1.

## Layout

- `board/`:
  - `gen_va6_pcb.omg` — 1:1 `214.5 × 185.7 × 1.6 mm` 2-layer `VA6` mainboard (`MC68000`, `315-5313` VDP, `315-5308` I/O, `Z80A`, `YM2612`, `CXA1145P`, `CXA1034P`, dual `L7805`, `J3` 64-pin cart, `J5/J6` DE-9, `J1` DIN-8, `J4` EXT, `RF1`, `J7` DC IN, `J2` Sega CD expansion), 0 DRC violations, 0 opens/shorts, Gerber/KiCad/ZIP.
  - `gen_ctrl_pcb.omg` — 2-layer `MK-1650` crescent controller PCB (`74HC157` mux + D-pad/A/B/C/START carbon domes).
  - `gen_power.omg` — 9V DC -> dual `L7805` +5V linear power tree & shared aluminum heatsink thermal solver.
- `enclosure/`:
  - `console/` — Single-source `MK-1601` datums (`mk1601_datums.omg`), 2-face copper laminate atlas (`gen_laminate.omg`), and FCAD v4 decoders (`gen_shell_fcad.omg`).
  - `controller/` — Single-source `MK-1650` controller & `MK-1600` cartridge datums (`mk1650_datums.omg`).
  - `assets/` — 12 compiled watertight 2-manifold dual-plane-AO FCAD v4 parts from `tools/genesis_cad_compile`.
  - `gen_shell.omg`, `gen_controller.omg`, `gen_cart.omg`, `gen_cables_crt.omg`, `gen_mesh.omg`, `gen_sculpt.omg`.
- `tests.omg` — Verified on both Psi interpreter and native via `omega build --offline --tests consoles/genesis/hardware/build.omg`.
