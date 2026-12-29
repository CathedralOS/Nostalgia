# Provenance: `consoles/n64/hardware`

- **Source Repository**: `CathedralOS/Iris64` (`fabrica/`)
- **Source Commit**: `e5d8817`
- **Target Package**: `nostalgia_console_n64_hardware` (`consoles/n64/hardware/`)
- **Contents**:
  - `board/`: 4-layer `NUS-CPU-04` motherboard (58 footprints, 0 DRC) & 2-layer `NUS-01A-01` Game Pak PCB + KiCad 8 / Gerber X2 / Excellon / BOM / CPL export
  - `circuits/`: 6 Fabrica `.fab` hardware schematics (`n64_board.fab`, `n64_joybus_mux.fab`, `n64_mi_irq.fab`, `n64_multiout_gate.fab`, `n64_power_reset.fab`, `n64_rambus_term.fab`)
  - `electrical/`: 12-pin Multi-Out AV cable, `NUS-002` PSU power tree, `NUS-005` controllers & accessory paks, `NUS-020`/`NUS-021` VRU mic, `NUS-01` cartridge bus
  - `mechanics/`, `manufacturing/`, `inventory/`, `render/`, `n64_rig.omg`: physical enclosure CAD, `.3mf`/`.stl`/`.obj` exporters, thermal/voltage telemetry, and physical cable rig
