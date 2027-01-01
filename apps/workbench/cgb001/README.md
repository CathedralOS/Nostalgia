# Atlantis CGB-001 — Sculpted Game Boy Color Hardware & Emulation Workbench

Pure-Omega, spec-accurate, manufacturing-ready **Nintendo Game Boy Color (`CGB-001`)** interactive hardware CAD & SM83 emulation workbench.

## Caliper & Hardware Specifications

- **Envelope**: `78.0 mm × 133.5 mm × 27.4 mm` portrait silhouette (`make_gbc_contour_ring`) with sweeping `17.5 mm` ergonomic bottom-right speaker palm curve and sculpted lower-rear curved 2×AA battery hump.
- **Shell Finishes**:
  1. **Atomic Purple** (`0x6B4CA8` translucent `MAT_GLACIER_SHELL`, default — reveals internal stiffening ribs, screw bosses, AA cells, and the 146-footprint `CGB-CPU-01` motherboard)
  2. **Teal** (`0x008A8E` satin opaque ABS)
  3. **Berry** (`0xC62058` satin opaque ABS)
- **Motherboard & Cartridge PCBs**:
  - `CGB-CPU-01` (`68.0 × 118.0 × 1.2 mm`, 4-layer FR-4 with lower-center AA battery notch, 146 footprints, 313 pads, 82 traces, 119 vias — 0 DRC violations, 0 opens, 0 shorts)
  - `GBC-CART` (`50.0 × 46.0 × 0.8 mm`, 4-layer FR-4, 35 footprints, 32-pin ENIG card-edge, MBC3/5 + Mask ROM + SRAM + CR2025 battery + 32.768 kHz RTC crystal — 0 DRC violations, 0 opens, 0 shorts)
- **Emulation Engine**: Pure-Omega `atlantis_core_gbc` Sharp SM83 CPU + 160×144 RGB555 CGB PPU + 4-channel APU + MBC1/2/3/5 + RTC + built-in 32 KiB interactive demo ROM + drag-and-drop `.gb`/`.gbc`/`.zip` ROM loading up to 8 MiB.
- **Perimeter I/O & Exterior Details**:
  - Top edge: Translucent dark-ruby Infrared (IR) transceiver window (`SHARP GP2W`) with visible internal optical diodes
  - Left edge: Recessed 6-pin EXT Game Link port shroud with gold pins, knurled 24-tooth volume thumbwheel, and 3V DC coaxial power barrel jack
  - Right edge: Recessed textured Power slide switch with live vertical throw animation
  - Bottom edge: Brushed-steel 3.5 mm stereo headphone jack and wrist-strap lanyard loop
  - Rear: Upper Game Pak bay + smoked-clear sculpted cartridge, curved lower 2×AA battery hump + hinged Battery Door with grip ridges & model/serial plate, 6× recessed M2.0 Tri-Wing fasteners.

## Building & Running

```bash
export OMEGA=/Users/zcanann/Documents/Projects/Omega/target/release/omega
export OMEGA_LIBRARY_ROOT=/Users/zcanann/Documents/Projects/Omega/source/library

# Model tests (Psi == Native)
"$OMEGA" build --compare-tests --target macos_x86_64 --build-dir build/cgb001/model_tests apps/cgb001/build.omg

# Native desktop workbench
"$OMEGA" build --target macos_x86_64 --build-dir build/cgb001/desktop apps/cgb001/desktop_build.omg

# Standalone Wasm + WebGPU HTML workbench
"$OMEGA" build --target wasm32_freestanding --build-dir build/cgb001/wasm apps/cgb001/wasm_build.omg

# Manufacturing export pack (.3mf, .stl, .obj, print plate, bare-board Gerbers, KiCad 8)
"$OMEGA" build --target macos_x86_64 --build-dir build/cgb001/export_cli apps/cgb001/export_build.omg
```
