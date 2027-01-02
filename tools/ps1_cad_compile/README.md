# PS1 (`SCPH-1001` / `SCPH-1010` / `SCPH-1020`) Mechanical Compiler

Pure-Omega offline `solid_kernel` B-Rep/CSG CAD compiler for the PlayStation 1 console, controller, and memory card. All dimensions are millimetres with `+Y` up and `+Z` toward the player.

| Task | Entry point |
| --- | --- |
| Build and run targets (`all`, `console`, `controller`, `memcard`) | [main.omg](main.omg), [build.omg](build.omg) |
| Edit console case, gills, stepped seam, ports, and screw stacks | [console/shell.omg](console/shell.omg), [scph1001_datums.omg](../../consoles/ps1/hardware/enclosure/console/scph1001_datums.omg) |
| Edit domed CD-ROM lid, rear hinge bar, and RF shield | [console/lid.omg](console/lid.omg) |
| Edit POWER, RESET, and OPEN captive plungers | [console/buttons.omg](console/buttons.omg) |
| Edit SCPH-1010 controller clamshell and controls | [controller/shell.omg](controller/shell.omg), [scph1010_datums.omg](../../consoles/ps1/hardware/enclosure/controller/scph1010_datums.omg) |
| Edit SCPH-1020 memory card shell halves | [memcard/shell.omg](memcard/shell.omg), [scph1020_datums.omg](../../consoles/ps1/hardware/enclosure/peripherals/scph1020_datums.omg) |

## Regenerate

Run from the Nostalgia repository root:

```sh
omega build --offline --build-dir build/ps1-compiler tools/ps1_cad_compile/build.omg
build/ps1-compiler/ps1_cad_compile all
```

Outputs are written under `build/ps1_cad/` as FCAD v4 `.omg` modules (with baked local + seated ambient visibility), binary `.stl` meshes with exact float32 triangle parity, and faceted solid `.step` files. Promote reviewed `.omg` assets into `consoles/ps1/hardware/enclosure/assets/`.
