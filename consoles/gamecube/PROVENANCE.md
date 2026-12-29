# Provenance: `consoles/gamecube`

- **Source repository:** `CathedralOS/Starlet`
- **Source commit:** `14a1e41`
- **Source paths:**
  - `gamecube/` (`console.omg`, `domains.omg`, `ppc_cache.omg`, `tier2_host.omg`, `savestate.omg`, `savestate_codec.omg`, `memory_map.omg`, `dol_loader.omg`, `memcard.omg`, `flipper_io.omg`, `flipper/`, `gx/`, `dsp/`, `tests/`)
  - `hardware/gamecube/` (Flipper `.fab` RTL circuits, `dol_pcb.omg`, `dol_odd_pcb.omg`, `dol_enclosure.omg`, `dol_internals.omg`, `dol_power.omg`)
  - `hardware/workbench/{dol_sculpt.omg, dol_mesh.omg}` (reusable 1:1 sculpted PBR CAD mesh, moved into `consoles/gamecube/hardware/` with zero `apps/workbench` or `host/` dependencies)
  - `hardware/{sources_fixture.omg, tests_helpers.omg, tests_fab.omg, tests_physical_gc.omg}` (GameCube RTL & physical verification suites)
- **Migration notes:**
  - Core console package renamed from `starlet_gamecube` to `nostalgia_console_gamecube`, with `Silicon` dependencies re-anchored to `../../../Silicon/...`.
  - Physical hardware & `.fab` RTL package split cleanly into `consoles/gamecube/hardware/` (`nostalgia_console_gamecube_hardware`), with `Fabrica` dependencies re-anchored to `../../../../Fabrica/source/...`.
  - Optical disc container codecs are NOT duplicated here; disc formats live in `media/discs/` (`nostalgia_media_discs`).
  - Preserves 100% pure, crash-free (`reaches none`, zero `crashes?`, zero `Unsafe`) GameCube core semantics, `SGCST001` savestates, `SGCDLT01` dirty-page CoW deltas, and live Tier 2 dispatch bridge.
