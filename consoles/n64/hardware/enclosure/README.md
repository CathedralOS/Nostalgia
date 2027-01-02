# `consoles/n64/hardware/enclosure/` — Nintendo 64 (`NUS-001` & `NUS-005`) 3D CAD

Start with the [console assembly notes](console/README.md) and the [controller notes](controller/README.md).

| Path | Responsibility |
|---|---|
| [n64_primitives.omg](n64_primitives.omg) | Live scene capacities, `N64MeshPool` buffers and primitive helpers |
| [mesh_capacity.omg](mesh_capacity.omg) | Decoded FCAD, controller clamshell, console print plate and binary STL storage |
| [Solid placement](peripherals/n64_plug_solid.omg) | `ingest_solid_to_scene_framed` indexes exact per-corner position, normal and UV data in the plate scratch before placing each rigid part. Reserve three index words per plate vertex so the scene never has to stage unshared corners for these parts. |
| `n64_mesh.omg` | Top-level N64 studio assembly (console + internals + controller + cart + PVM CRT + cables) |
| [visibility.omg](visibility.omg) | Workbench unit filters by joint ancestry, after resolving the assembly pose |
| [print_panel.omg](print_panel.omg) | Registration and meshing of the Game Pak artwork and console underside labels. [PrintStockTests](../manufacturing/print_test.omg) checks each source run, its colour and the total area in square micrometres. |
| [turned_mount.omg](turned_mount.omg) | Socket-head screws and turned stock for the Game Pak and Controller Pak |
| [`assets/`](assets/) | Generated FCAD meshes for the console and controller shells |
| [`console/`](console/) | `NUS-001` console shell emitter, top-deck surface helpers, buttons, front badge & Expansion Pak bay |
| [`controller/`](controller/) | `NUS-005` trident controller assembly, 3-point bench grounding, face buttons, D-pad, analog stick & L/R/Z triggers |
| [`peripherals/`](peripherals/) | `NUS-01` Game Pak cartridge, underside labels/barcode/EXT connector, Joybus plug/sockets & Studio PVM-14 CRT |
