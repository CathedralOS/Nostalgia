# N64 (`NUS-001` / `NUS-005`) 3D Enclosure (`consoles/n64/hardware/enclosure/`)

Entry dispatcher [`n64_mesh.omg`](n64_mesh.omg) + shared [`n64_primitives.omg`](n64_primitives.omg) + 3 focused doors:

| Door | Purpose | Modules |
| --- | --- | --- |
| [`console/`](console/) | `NUS-001` upper/lower console shell, surface loft, solid export & details | `n64_console_shell.omg`, `n64_console_solid.omg`, `n64_console_surface.omg`, `n64_console_details.omg` |
| [`controller/`](controller/) | `NUS-005` trident controller SubD cages, loft, hollow clamshell & controls | `n64_controller.omg`, `n64_controller_loft.omg`, `n64_controller_controls.omg`, `n64_ctrl_upper_cage.omg`, `n64_ctrl_lower_cage.omg`, `n64_controller_solid.omg` |
| [`peripherals/`](peripherals/) | `NUS-01` Game Pak cartridge, Joybus plugs, and Studio PVM-14 CRT | `n64_cartridge_mesh.omg`, `n64_plug_solid.omg`, `n64_pvm_crt.omg` |
