# MK-1601 (`VA6`) Studio Workbench

Pure-Omega 3-Tab (`3D / PCB / Power`) Studio Workbench for the Sega Genesis Model 1 (`MK-1601` / `VA6` 2-layer mainboard + `MK-1650` crescent 3-button controller + `MK-1600` arched cartridge + shared `Fabrica` Studio PVM-14 CRT).

## Files
- `workbench.omg` — Core session state, kinematics (`Explode`, `Cart Eject`, `Power`, `X-Ray`, `Cutaway`), 3D picking, 2D PCB cross-probing, and Gerber ZIP export.
- `studio_adapter.omg` — `ConsoleProfile` and `studio_shell` frame emitter.
- `gen_views.omg` — Component outliner, dual-`L7805` linear PSU thermal renderer, board switcher pills, and studio bench camera presets.
- `workbench_ui.omg` — Command & slider ID constants.
- `wasm/` — Offline `wasm32_freestanding` exports for `site/mk1601.html`.
- `view_check.omg` / `view_check_build.omg` — Headless Gate 13/14/15 verifier (`pcb_hits == 0`) and multi-angle PNG / 8-panel contact sheet renderer.
