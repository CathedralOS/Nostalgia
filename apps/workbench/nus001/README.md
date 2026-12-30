# `apps/workbench/nus001` — Interactive Nintendo 64 (`NUS-001`) WebGPU Studio Workbench

Self-contained WebGPU/WebGL 2 hardware & emulation workbench for the Nintendo 64 (`NUS-001`), combining:

- Retail photo-accurate `NUS-001` shell (`n64_sculpt.omg`, `n64_mesh.omg`) with stepped front feet, 4 recessed rounded-D Joybus sockets, gloss-black front logo + ruby LED, matte-charcoal Expansion Pak bay door, 19 curved top vents, 14 flank vents per side, twin dust flaps, oval-scooped `POWER`/`RESET` controls, flush rear `NUS-002` PSU brick, and lofted 3-prong `NUS-005` controller.
- Full articulated disassembly teardown stack exposing the live-baked 4-layer `NUS-CPU-04` motherboard (`58` footprints, `0` DRC), stamped RF shields, cast heatsink + 3 thermal blocks, and 2-layer `NUS-01A-01` Game Pak cartridge.
- Live `nostalgia_n64_core` LLE emulation streaming video strictly over the modeled 12-pin Multi-Out AV cable onto the 3D CRT TV (`MAT_SCREEN`), with drag-to-flash `.z64`/`.v64`/`.n64` ROM loading and browser `.3mf` / `.stl` / `gerbers.zip` manufacturing downloads.

## Build & Bundle (`site/nus001.html`)

```sh
$OMEGA build --target wasm32_freestanding --build-dir build/nus001/wasm apps/workbench/nus001/wasm/build.omg
$OMEGA build --build-dir build/studio_bundler apps/workbench/common/studio_bundler/build.omg
build/studio_bundler/nostalgia_studio_bundler nus001 build/nus001/wasm/nus001_workbench.wasm site/nus001.html
```
