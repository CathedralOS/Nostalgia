# `consoles/gbc/hardware` — Nintendo Game Boy Color (`CGB-001`) Physical Hardware Package

Pure-Omega Fabrica hardware package (`nostalgia_console_gbc_hardware`) containing the 4-layer `CGB-CPU-01` motherboard PCB, Game Boy Color Game Pak cartridge PCB, 3D-printable clamshell enclosure CAD, and Atomic Purple / Berry / Teal sculpted 3D CAD mesh & pivoting D-pad kinematics (`cgb001_shell.omg`, `cgb001_internals.omg`, `cgb001_mesh.omg`).

Strictly respects Rule 3 of `docs/dependency-rules.md`: depends exclusively downward on `CathedralOS/Fabrica` with zero imports of `apps/` or `host/`.


## Drill and assembly checks

[CGB-CPU-01](board/cgb_cpu_01.omg) routes battery power clear of the mounting hole and opposing vias. The rear decoupling bank now uses 1.45 mm pitch so both end vias clear the CPU pads. The [cartridge](board/cartridges.omg) resistor row moved 0.5 mm toward the board interior. Mounting holes and connectors are unchanged.

Run `GbcHardwareTests` for design rules, connectivity and file generation. Confirm the revised part spacing, via-in-pad process, enclosure fit and poured copper connectivity before manufacturing.
