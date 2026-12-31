# `consoles/n64/hardware/enclosure/` — Nintendo 64 (`NUS-001` & `NUS-005`) 3D CAD

Clean Diablo package map (`<= 10` `.omg` files per folder):

| Path | Responsibility |
|---|---|
| `n64_primitives.omg` | Shared `N64MeshPool` buffers & zero-alloc primitive helpers |
| `n64_mesh.omg` | Top-level N64 studio assembly (console + internals + controller + cart + PVM CRT + cables) |
| [`assets/`](assets/) | Auto-compiled 1:1 OEM `FCAD` v1 pure-Omega assets (`Top.stl`, `Bottom.stl`, `NUS-005` front/back, `loopj` STEP port) |
| [`console/`](console/) | `NUS-001` console shell emitter, top-deck surface helpers, buttons, front badge & Expansion Pak bay |
| [`controller/`](controller/) | `NUS-005` trident controller assembly, 3-point bench grounding, face buttons, D-pad, analog stick & L/R/Z triggers |
| [`peripherals/`](peripherals/) | `NUS-01` Game Pak cartridge, underside labels/barcode/EXT connector, Joybus plug/sockets & Studio PVM-14 CRT |
