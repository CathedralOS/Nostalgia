# Nostalgia PlayStation 1 `SCPH-1001` Hardware Workbench (`apps/workbench/scph1001/`)

Interactive 3D CAD, 4-layer PU-8 PCB inspector, 3-rail power/thermal viewer, and live PlayStation 1 (`nostalgia_ps1_core`) curved CRT workbench, composing strictly downward onto:

- **`consoles/ps1/hardware`** (`nostalgia_console_ps1_hardware`): owns the Fabrica `#82` sculpted SCPH-1001 3D PBR CAD mesh (`ps1_mesh.omg`, `ps1_cables_crt.omg`), 4-layer PU-8 PCB + DRC + KiCad 8 + Gerbers + STEP AP214 + SVG Blueprint + 3MF (`manufacturing.omg`), KSM-440ACM optical drive (`drive/ksm440.omg`), and 3-rail `power_tree` (`board/pu8.omg`).
- **`consoles/ps1/core`** (`nostalgia_ps1_core`): owns the pure-Omega MIPS R3000A + GTE + GPU + SPU + CD-ROM emulator bridged into the curved Yaroze PVM-14 CRT (`ps1_emu.omg`).
- **`host/web`** (`nostalgia_host_web`): shared Base64 + HTML template bundler primitives used by `apps/workbench/common/studio_bundler/build.omg`.

## Building `site/scph1001.html`

From the `Nostalgia` repository root:

```sh
omega build --target wasm32_freestanding --build-dir build/scph1001/wasm apps/workbench/scph1001/wasm_build.omg
omega build --build-dir build/studio_bundler apps/workbench/common/studio_bundler/build.omg
./build/studio_bundler/nostalgia_studio_bundler scph1001 build/scph1001/wasm/scph1001_workbench.wasm site/scph1001.html
```
