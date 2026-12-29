# `apps/workbench/agb001` — Nintendo Game Boy Advance (`AGB-001`) Hardware & Emulation Workbench

Interactive pure-Omega Fabrica workbench composing `consoles/gba/core` (`nostalgia_gba_core`), `consoles/gba/hardware` (`nostalgia_console_gba_hardware`), `CathedralOS/Silicon`, and `CathedralOS/Fabrica`.

## Targets

- **Standalone Wasm `.html` Workbench** (`wasm_build.omg` -> `wasm32_freestanding`): Live WebGPU PBR 3D AGB-001 console with built-in interactive ARM32 Pixel Painting Studio cartridge, drag-and-drop `.gba` ROM loading, 3D/PCB/Fit/Logic views, exploded & translucent Indigo/Glacier/Spice shells, pivoting D-pad rocker kinematics, and one-click JLCPCB/3MF export.
- **Native Metal/GPU Desktop App** (`desktop_build.omg`): Hardware-accelerated macOS desktop workbench supporting up to 32 MiB `.gba` ROMs (`--rom FILE.gba`).
- **Headless Visual Regression Check** (`view_check_build.omg`): Software-rasterized multi-angle PNG verification (`agb001_front_check.png`, `agb001_iso_check.png`, `agb001_rear_check.png`).
- **Manufacturing Exporter CLI** (`export_build.omg`): Emits complete JLCPCB manufacturing packs (4-layer RS-274X Gerbers, Excellon drill, BOM, CPL, KiCad 8 `.kicad_pcb`, and watertight `.3mf`/`.stl`/`.obj` shells).
