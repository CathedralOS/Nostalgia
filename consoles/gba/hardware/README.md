# `consoles/gba/hardware` — Nintendo Game Boy Advance (`AGB-001`) Physical Hardware Package

Pure-Omega Fabrica hardware package (`nostalgia_console_gba_hardware`) containing the manufacturing-ready 4-layer `AGB-CPU-01` motherboard PCB, `AGB-E05-01` Game Pak cartridge PCB, 3D-printable clamshell enclosure CAD, and the OEM-accurate sculpted 3D CAD mesh & parent-child kinematics solver (`agb001_shell.omg`, `agb001_internals.omg`, `agb001_mesh.omg`).

Strictly respects Rule 3 of `docs/dependency-rules.md`: depends only on external `Fabrica` foundations and `{omega}` — zero imports of `apps/workbench/` or `host/`.

## Contents

| Path | Role |
| --- | --- |
| [`agb_cpu_01.omg`](board/agb_cpu_01.omg) | 4-layer `134.0 × 70.0 × 1.2 mm` `AGB-CPU-01` motherboard (0 DRC, 0 opens, 0 shorts) |
| [`cartridges.omg`](board/cartridges.omg), [`helpers.omg`](helpers.omg) | 2-layer `AGB-E05-01` Game Pak cartridge PCB & shared footprint/via builders |
| [`enclosure.omg`](enclosure/enclosure.omg) | Integer-micrometre `144.5 × 82.0 × 24.5 mm` clamshell enclosure & fit verification |
| [`agb001_shell.omg`](enclosure/agb001_shell.omg) | OEM AGB-001 forehead-arch + stepped-shoulder-pocket shell, 60×12 curved L/R triggers, seamless convex-tapered side bumpers, circular Start/Select with shell etchings, pinhole Power LED, open 5-slot speaker grille, D-pad & A/B buttons, and 3MF/STL/OBJ export |
| [`agb001_internals.omg`](enclosure/agb001_internals.omg) | Textured `AGB-CPU-01` mainboard + 65 IC/connector/SMD footprints, TFT LCD + amber FPC ribbon, speaker transducer, AA cells & springs, cartridge + 32-pin daughter PCB, and full-length threaded M2.0 stainless screws |
| [`agb001_mesh.omg`](enclosure/agb001_mesh.omg) | Top-level `MeshScene` orchestrator, `Agb001VisualState` decoupled 60fps kinematics (pivoting D-pad rocker, hinged L/R triggers, cartridge slide, battery door hinge, continuous explode), and live PCB texture baker |
| [`tests.omg`](tests.omg) | `GbaHardwareTests` verifying 0 DRC, 0 opens, 0 shorts, and enclosure fit clearance |
