# Provenance: `consoles/wii/hardware`

- **Source repository:** `CathedralOS/Starlet`
- **Source commit:** `14a1e41`
- **Source paths:**
  - `hardware/wii/*` (Hollywood `.fab` RTL files, `rvl_pcb.omg`, `rvl_enclosure.omg`, `rvl_power.omg`)
  - `hardware/{sources_fixture.omg, tests_fab.omg, tests_physical_wii.omg}`
- **Migration notes:**
  - Package renamed from `starlet_hardware` (Wii subset) to `nostalgia_console_wii_hardware`.
  - Imports backward-compatible Flipper `.fab` source fixtures and verification helpers from `../../gamecube/hardware` (`nostalgia_console_gamecube_hardware`), explicitly permitted by Rule 3c (`wii -> gamecube`).
  - `Fabrica` dependencies re-anchored to `../../../../Fabrica/source/...`.
