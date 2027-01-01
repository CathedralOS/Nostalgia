# Nostalgia 3D Physical Hardware Workbench (`apps/workbench/`)

Thin interactive 3D physical hardware workbench host composing downward onto Nostalgia's console emulation cores, physical Fabrica hardware models, disc containers, and shared web bundler primitives.

Currently ships the **Nintendo GameCube `DOL-001` + 14" Broadcast CRT + Drag-and-Drop `.iso`/`.gcm`/`.rvz`/`.dol`** offline single-file HTML application (`build/dol001.html`), with the same clean room structure ready for future console workbenches (e.g., Wii `RVL-001`, SNES `SHVC-CPU-01`, GBA `AGB-001`).

## Architecture & Dependency Boundaries

`apps/workbench/` strictly obeys [docs/dependency-rules.md](../../../docs/dependency-rules.md) — zero hardware mesh duplication and zero reverse edges:

- **`consoles/gamecube/hardware`** (`nostalgia_console_gamecube_hardware`): owns the 1:1 sculpted `DOL-001` CAD mesh (`dol_sculpt.omg`, `dol_mesh.omg`), 4-layer `DOL-CPU-01` & 2-layer `DOL-CTRL-01` PCBs (`dol_pcb.omg`), and `DOL-002` 12V 4-rail power/thermal model (`dol_power.omg`).
- **`consoles/gamecube`** (`nostalgia_console_gamecube`): owns the pure-Omega Gekko PowerPC + Flipper + GX + DSP emulation engine and Tier 1/Tier 2 superblock execution cache.
- **`media/discs`** (`nostalgia_media_discs`): owns streaming `.iso`/`.gcm` and Zstd-compressed `.rvz` container readers.
- **`host/web`** (`nostalgia_host_web`): owns shared RFC 4648 Base64 encoding and template subslice/append primitives.
- **`../Fabrica`**: owns the 3D PBR mesh renderer, Studio chrome, 2D PCB viewer (`pcb_view.omg`), bare-board Gerber ZIP packager (`fab_pack.omg`), and WebGPU/WebGL 2 HTML host template (`wasm.html.in`).

## Room Layout

| Path | Role |
|---|---|
| `build.omg` | `nostalgia_workbench` library package |
| `workbench.omg` | Shared zero-OS-dependency Studio session (3D / PCB / Power tabs, camera presets, Lid/Explode/Cutaway sliders, 4 shell finishes, DI lid interlock, one-click `dol_cpu01_gerbers.zip` export) |
| `crt_tv.omg` | Sculpted 14" Sony PVM-style Broadcast CRT monitor, curved `MAT_SCREEN` phosphor glass, and routed Yellow/White/Red Analog AV Multi-Out cable harness |
| `dol_views.omg` | Component outliner, bidirectional 3D <-> PCB cross-probe tables, 2-board PCB selector pills, and `DOL-002` 12V 4-rail power/thermal breakdown view |
| [gc_emu.omg](gc_emu.omg) | Entry points shared with RVL-001. Start at `init_gc_emu`, choose `load_direct_rom` or `begin_streamed_disc`, then follow `step_gc_burst` and `present_crt_now`. |
| [Buffers and state](emulation/buffers.omg) | GameCube memory, staging capacities, disc phases and bounds for byte copies |
| [Disc reads](emulation/disc.omg) | `fulfill_host_disc_read` passes a bounded chunk to `accept_chunk`. Follow `advance_rvz_logical_read` across compressed groups. |
| [Tier 2 handoff](emulation/tier2.omg) | Code invalidation, register packing and operation buffers for the Wasm host |
| [CRT output](emulation/display.omg) | Standby drawing, status text and video scanout into the 320×240 BGR555 surface |
| `wasm/build.omg`, `wasm/wasm_main.omg` | `wasm32_freestanding` shared-library host (`dol001_workbench.wasm`) exporting the Mesh PBR bridge, CRT screen buffer, streaming disc hooks, and Wasm32 Tier 2 JIT trampoline |
| `../common/studio_bundler/build.omg` | Shared pure-Omega offline HTML bundler (`nostalgia_studio_bundler`) producing standalone `build/dol001.html` |

## Building & Running `build/dol001.html`

Run all commands from the Nostalgia repository root:

```powershell
# 1. Build the wasm32_freestanding workbench module -> build/dol001/wasm/dol001_workbench.wasm
omega build --target wasm32_freestanding --build-dir build/dol001/wasm apps/workbench/dol001/wasm/build.omg

# 2. Build the shared pure-Omega offline HTML bundler -> build/studio_bundler/nostalgia_studio_bundler(.exe)
omega build --build-dir build/studio_bundler apps/workbench/common/studio_bundler/build.omg

# 3. Bundle the self-contained single-file HTML application -> build/dol001.html
build/studio_bundler/nostalgia_studio_bundler dol001 build/dol001/wasm/dol001_workbench.wasm build/dol001.html
```

Open `build/dol001.html` directly in any WebGPU- or WebGL 2-capable browser (no local web server required), then drag and drop a GameCube `.iso`, `.gcm`, `.rvz`, or `.dol` file onto the window to boot and play directly on the 3D Broadcast CRT.

### Controls

- **Orbit / Zoom**: Left-drag on 3D viewport, scroll wheel
- **Camera**: `T` toggles CRT TV Focus vs. Desk Iso; click `Iso / Front / Back / Top / Bot / PCB` pills
- **Hardware**: `O` opens/closes the optical lid (triggers Flipper DI cover-open interlock), `F` cycles finishes (Indigo / Jet Black / Platinum / Glacier X-Ray), `P` toggles power, `X` toggles X-Ray, `C` toggles cutaway
- **Tabs**: `1` (3D) · `2` (PCB: `DOL-CPU-01` 4L & `DOL-CTRL-01` 2L) · `3` (Power: `DOL-002` 12V 4-rail)
- **GameCube Controller (when a disc is loaded)**: Web Gamepad API auto-detected, or keyboard (`WASD` / Arrows = Main Stick, `Z`/`J` = A, `X`/`K` = B, `U` = X, `I` = Y, `Q` = L, `E` = R, `Shift` = Z, `Enter`/`Space` = Start)
