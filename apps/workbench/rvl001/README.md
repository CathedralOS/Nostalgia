# Nintendo Wii (`RVL-001`) 3D Physical Hardware Workbench

Pure-Omega interactive 3D CAD, 4-layer manufacturing PCB (`RVL-CPU-01`), 5-rail power/thermal telemetry (`RVL-002`), and live Wasm32 Broadway/Hollywood + GameCube backward-compatibility workbench.

## Room Map

- `workbench.omg` — Studio session orchestrator (`3D | PCB | Power` tabs, Doors `0..95°`, Explode `0..100%`, Cutaway `-100..100%`, 4 finishes, one-click `rvl_cpu01_gerbers.zip` export).
- `rvl_views.omg` — Outliner component tree, 3D <-> `RVL-CPU-01` PCB cross-probing, 5-rail `RVL-002` power/thermal view, and camera presets.
- `wii_emu.omg` — Live Broadway/Hollywood/MEM2 + GameCube backward-compatibility engine, streaming `.wbfs`/`.rvz`/`.iso`/`.dol` dropper, and Wii System Menu / Disc Channel CRT broadcast scanout.
- `wasm/` — `wasm32_freestanding` Wasm host bridge (`rvl001_workbench.wasm`).
- `../common/studio_bundler/` — Shared offline self-contained HTML bundler (`apps/workbench/common/studio_bundler/build.omg`, run `nostalgia_studio_bundler rvl001 build/rvl001/wasm/rvl001_workbench.wasm site/rvl001.html`).

## Controls

- `1` / `2` / `3` — Switch between **3D**, **PCB**, and **Power** tabs.
- `T` — Toggle **CRT TV Focus** vs Desk Isometric view.
- `O` — Open / close the hinged **SD/SYNC** and top **4x GameCube / 2x MemCard** flip doors.
- `F` — Cycle shell finishes (**Glossy White** / **Jet Black** / **Mario Red** / **Glacier X-Ray**).
- `P` — Toggle console power (illuminates neon-blue slot LED & green power LED).
- `X` / `C` — Toggle X-Ray shell transparency / Z-axis cutaway plane.
- Drag & drop `.wbfs`, `.rvz`, `.iso`, `.gcm`, or `.dol` directly onto the browser window.
