# Nostalgia Hardware Workbenches

Interactive 3D Fabrica hardware workbenches (WebGPU/Wasm + Desktop) composing downward onto `consoles/<console>/hardware/` and `host/web/`.

## Room Layout

Every console workbench follows the same structure:

```text
apps/workbench/<model>/
├── build.omg        # Shared workbench state & view package
├── workbench.omg    # Main workbench controller
├── wasm/            # Wasm32 entry & exports (`build.omg`, `wasm_main.omg`)
└── desktop/         # Optional native desktop runner (`build.omg`, `desktop_main.omg`)
```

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
