# `apps/ps1_web` — WebGPU / WebGL2 PlayStation 1 Browser Player (`wasm32_freestanding`)

Standalone, strictly freestanding (`reaches none`) PlayStation 1 WebAssembly player powered by:

- **`consoles/ps1` + `Silicon/processors/mips`** Tier 1 block-chaining R3000A + GTE + GPU + CD-ROM + SPU + MDEC
- **`host/graphics/{gpu_present,ps1_compute_shader}.omg`** one-way WebGPU WGSL VRAM compute scanout (`ps1_vram_scanout`) + CRT-Scanline / EPX-2x / Linear / Nearest display shaders with automatic WebGL2 fallback and **zero `mapAsync` readback stalls** (1× canonical 1 MiB VRAM stays authoritative inside WASM linear memory!)
- **Live Browser Drag-and-Drop**: drop any `.exe`/`.psx`, `.bin`/`.iso`, `.chd` (up to 16 MiB), or 512 KiB PS1 BIOS directly onto the canvas
- **Live Physical Controls & Audio**: CD lid toggle, Memory Card hot-unplug/insert, keyboard + HTML5 Gamepad DualShock input, and 48 kHz stereo WebAudio

## Build & Run

```sh
omega build --target wasm32_freestanding apps/ps1_web/build.omg
python3 -m http.server 8091 --directory apps/ps1_web
```
