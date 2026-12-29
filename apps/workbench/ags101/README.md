# Atlantis AGS-101 — Game Boy Advance SP Clamshell Workbench (Pure Omega)

Museum-grade, spec-accurate, manufacturing-ready **Nintendo Game Boy Advance SP (`AGS-101`)** interactive hardware & ARM7TDMI emulation workbench built 100% in pure Omega.

## Hardware Specifications

- **Folded Caliper Envelope**: `82.0 mm × 84.6 mm × 24.3 mm` (`14.8 mm` Lower Base Deck + `9.5 mm` Upper Display Lid)
- **Articulated Clamshell Hinge Kinematics**: Live `0°..165°` rotation around the dual-barrel rear hinge (`Y = +37.5 mm, Z = +3.2 mm`), defaulting to the iconic Nintendo **155°** open viewing detent, with one-click **Open (155°) / Half (95°) / Folded (0°)** toggle and continuous HUD slider.
- **3 Authentic SP Finishes**:
  1. **Pearl Blue Metallic** (`0x2856A8`, default)
  2. **Graphite / Onyx Satin** (`0x343842`)
  3. **Glacier Translucent** (`0x9EB8DA`, alpha 148 — reveals internal 147-fp `AGS-CPU-11` PCB, 600 mAh Li-Ion pack, steel hinge clutch, and coiled amber LCD flex ribbon)
- **Backlit 240×160 AGS-101 TFT LCD**: Live ARM7TDMI + GBA PPU emulation with interactive **Backlight Brightness** button (`Level 2 High` ↔ `Level 1 Low`), crystal-clear glass lens, dark bezel, and 5 circular rubber bumper pads.
- **4-Layer Manufacturing-Ready PCBs**:
  - `AGS-CPU-11` (`76.0 × 76.0 × 1.0 mm`, 147 footprints, 319 pads, 88 traces, 122 vias — 0 DRC, 0 opens, 0 shorts)
  - `GBA-CART` (`52.0 × 24.5 × 0.8 mm`, 27 footprints — 0 DRC, 0 opens, 0 shorts)
- **Complete Mechanical & I/O Detail**: Clicky cross D-pad, dome-switch A/B/Start/Select/Brightness, 5×5 staggered circular speaker grille matrix, rear corner L/R triggers, recessed 6-pin EXT.2 & SP Power/Audio Charge ports, left Volume slider, right Power switch + dual Emerald/Amber LED lightpipes, bottom-loading Game Pak slot, underside 600 mAh `AGS-003` Li-Ion pack + captive-screw battery cover + Nintendo spec plate + 6× Tri-wing screws.

## Targets

- **Unit Tests (`Psi == Native`)**: `omega build --compare-tests --target macos_x86_64 --build-dir build/ags101/model_tests apps/ags101/build.omg`
- **Native Desktop (`Metal` / `CPU`)**: `build/ags101-desktop [--rom FILE.gba|FILE.zip]`
- **Standalone WebGPU / Wasm Workbench**: `build/ags101.html` (supports drag-and-drop `.gba` & `.zip` ROMs)
- **Manufacturing Pack CLI**: `build/ags101-export build/ags101_mfg` (watertight `.3mf`/`.stl`/`.obj`/print-plate + 4-layer JLCPCB Gerbers/BOM/CPL + `.kicad_pcb`)
- **Headless 10-View Verifier**: `build/ags101-view-check`
