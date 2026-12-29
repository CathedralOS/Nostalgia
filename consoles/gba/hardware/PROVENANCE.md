# Provenance: `consoles/gba/hardware`

- **Source Repository**: `CathedralOS/Atlantis` (`hardware/pcb/` + `apps/agb001/`)
- **Source Commit**: `435ac38` (`Fix protruding shoulder springs, black trigger bars, side bumper seams, speaker Z-fighting, and full threaded M2.0 screws`)
- **Fabrica Foundation**: `CathedralOS/Fabrica@8148d50`
- **Migration Target**: `CathedralOS/Nostalgia` — `consoles/gba/hardware/` (`nostalgia_console_gba_hardware`)

## Nostalgia Adaptations

1. **Strict Rule-3 Decoupling (`Agb001VisualState`)**:
   - Decoupled `agb001_mesh.omg::update_live_transforms` from `apps/workbench/agb001/device.omg` via a plain `[copy]` `Agb001VisualState` value type, ensuring `consoles/gba/hardware/` depends exclusively downward on `CathedralOS/Fabrica` with zero imports of `apps/` or `host/`.
2. **Co-located PCB + CAD Package**:
   - Combined `agb_cpu_01.omg`, `cartridges.omg`, `enclosure.omg`, `agb001_shell.omg`, `agb001_internals.omg`, and `agb001_mesh.omg` into a single discoverable hardware room matching `consoles/gamecube/hardware/`.
