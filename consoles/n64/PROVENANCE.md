# Provenance: `consoles/n64`

- **Source Repository**: `CathedralOS/Iris64`
- **Source Commit**: `e5d8817` (includes pure-LLE VR4300/RSP/RDP/VI/AI/PI/SI/PIF/VRU core, RDP non-AA `cvg_bit` & `ZMODE_OPA`/`CVG_DST_CLAMP` silicon fixes from PR #37, portable `.i64s`/`.i64m` savestate & subframe device-event TAS engine, 4-layer `NUS-CPU-04` + 2-layer `NUS-01A-01` Fabrica PCB & `.fab` circuits, and retail photo-accurate `NUS-001` + `NUS-005` Fabrica WebGPU workbench from PR #38)
- **Migration Target**: `CathedralOS/Nostalgia` — `consoles/n64/` (`nostalgia_console_n64`, `nostalgia_n64_core`, `nostalgia_console_n64_hardware`) & `apps/workbench/nus001/`
- **Silicon / Fabrica Foundations**: Sibling `CathedralOS/Silicon` (`core`, `execution`, `processors/mips`) and `CathedralOS/Fabrica`

## Migrated Modules

1. **`consoles/n64/core/` (`nostalgia_n64_core`)**:
   - All 24 pure-LLE hardware modules from `CathedralOS/Iris64/n64/` migrated verbatim with zero `crashes?` and zero `Unsafe` (`reaches none`), preserving all 19 `Iris64N64Tests::run` Psi + native differential tests.
2. **`consoles/n64/state/`**:
   - Migrated `device_events.omg`, `savestate.omg`, `savestate_codec.omg`, `session.omg`, and `tas_movie.omg` from `CathedralOS/Iris64/lab/`, preserving full `"I64S"` portable binary savestates and `"I64M"` subframe-exact device-event TAS replay (controller rip-out/re-plug, MemPak/RumblePak hot-swap, contact bounce, EEPROM swap, cartridge pull, soft/hard reset, power cycle, and `NUS-020` VRU microphone word injection).
3. **`consoles/n64/hardware/` (`nostalgia_console_n64_hardware`)**:
   - Migrated `board/`, `circuits/` (6 `.fab` schematics), `electrical/`, `inventory/`, `manufacturing/`, `mechanics/`, `render/`, and `n64_rig.omg` from `CathedralOS/Iris64/fabrica/`.
4. **`apps/workbench/nus001/` & `site/nus001.html`**:
   - Migrated the interactive WebGPU/WebGL2 `NUS-001` + `NUS-005` + 3D CRT Fabrica workbench (`n64_sculpt.omg`, `n64_mesh.omg`, `workbench.omg`, `wasm/wasm_main.omg`, and `bundler/bundle_html.omg` deduplicated onto `{nostalgia_host_web}/web.omg`).
5. **Standalone Apps Superseded by Unified Nostalgia Frontends**:
   - `Iris64/apps/desktop/` and `Iris64/apps/headless/` are superseded by Nostalgia's unified `apps/desktop/`, `apps/cli/`, and `apps/bench/` with full N64 support wired in.
