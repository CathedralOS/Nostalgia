# Nostalgia Hardware Workbenches

Interactive 3D Fabrica hardware workbenches (WebGPU/Wasm + Desktop) composing downward onto `consoles/<console>/hardware/` and `host/web/`.

## Room Layout

Start with the model's local README. The workbenches use two layouts.
For example, [DOL-001](dol001/README.md) has a [package](dol001/build.omg)
and a [Wasm host](dol001/wasm/build.omg). [AGB-001](agb001/README.md)
keeps the [Wasm](agb001/wasm_build.omg) and [desktop](agb001/desktop_build.omg)
plans beside each other. Check the plan for the selected host before moving
an entry point.

For the GameCube runtime shared with the Wii, follow
[gc_emu.omg](dol001/gc_emu.omg) into [its subsystem guide](dol001/README.md#room-layout).

All single-file offline HTML studio pages are bundled via the shared bundler at [apps/workbench/common/studio_bundler/build.omg](common/studio_bundler/build.omg) (`nostalgia_studio_bundler <console_id> <input.wasm> <output.html>`).

All physical 3D enclosure meshes, PCBs, and `.fab` circuits live under `consoles/<console>/hardware/` (`board/`, `circuits/`, `enclosure/`), never inside `apps/workbench/`.

## Workbenches

| Model | Console | Hardware Package |
|---|---|---|
| `nes001/` | NES | `consoles/nes/hardware/eda/` |
| `sns001/` | SNES | `consoles/snes/hardware/eda/` |
| `nus001/` | N64 | `consoles/n64/hardware/` |
| `cgb001/` | Game Boy Color | `consoles/gbc/hardware/` |
| `agb001/` | Game Boy Advance | `consoles/gba/hardware/` |
| `ags101/` | Game Boy Advance SP | `consoles/gba/hardware/` |
| `scph1001/` | PlayStation 1 | `consoles/ps1/hardware/` |
| `dol001/` | GameCube | `consoles/gamecube/hardware/` |
| `rvl001/` | Wii | `consoles/wii/hardware/` |
| `common/studio_bundler/` | Shared 12-console zero-DOM HTML bundler (`nostalgia_studio_bundler`) | `host/web/` |
