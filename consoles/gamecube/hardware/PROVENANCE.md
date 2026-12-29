# Provenance: `consoles/gamecube/hardware`

- **Source repository:** `CathedralOS/Starlet`
- **Source commit:** `14a1e41`
- **Source paths:**
  - `hardware/gamecube/*` (Flipper `.fab` RTL files, `dol_pcb.omg`, `dol_odd_pcb.omg`, `dol_enclosure.omg`, `dol_internals.omg`, `dol_power.omg`)
  - `hardware/workbench/dol_sculpt.omg`, `hardware/workbench/dol_mesh.omg`
  - `hardware/{sources_fixture.omg, tests_helpers.omg, tests_fab.omg, tests_physical_gc.omg}`
- **Migration notes:**
  - Package renamed from `starlet_hardware` (GameCube subset) to `nostalgia_console_gamecube_hardware`.
  - Reusable 1:1 sculpted 3D CAD mesh primitives (`dol_sculpt.omg`, `dol_mesh.omg`) moved out of `workbench/` into `consoles/gamecube/hardware/` so `apps/workbench/` composes downward onto `consoles/gamecube/hardware/` without reverse dependencies.
  - `Fabrica` dependencies re-anchored to `../../../../Fabrica/source/...`.
