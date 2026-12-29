# Provenance: `consoles/ps1/hardware`

- **Source repository:** `CathedralOS/Yaroze`
- **Source commit:** `342ab89`
- **Source paths:**
  - `fabrica/{machine.omg, manufacturing.omg, tests.omg, board/, drive/, cables/, capture/, assembly/, digital/}`
  - `fabrica/workbench/{ps1_mesh.omg, ps1_cables_crt.omg}` (reusable 3D CAD meshes moved into `consoles/ps1/hardware/` with zero `apps/workbench` or `host/` dependencies, matching `consoles/gamecube/hardware/dol_mesh.omg`)
- **Migration notes:**
  - Package renamed from `yaroze_fabrica` to `nostalgia_console_ps1_hardware`, with `Fabrica` and `Silicon` dependencies re-anchored to `../../../../Fabrica/source/...` and `../../../../Silicon/...`.
  - Depends on `..` (`nostalgia_console_ps1`) for live silicon coupling (`machine.omg`), strictly obeying `docs/dependency-rules.md`.
