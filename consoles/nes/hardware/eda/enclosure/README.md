# NES enclosure

The [NES-001 workbench](../../../../../apps/workbench/nes001/workbench.omg)
uses [nes_mesh.omg](nes_mesh.omg). Start with `build_nes001_mesh` for the
complete scene and choose a smaller builder to check a single part.

- In `build_nes001_console_only_mesh`, compare the [chassis](nes_chassis.omg) with the [board assembly](nes_pcba.omg).
- In `build_nes001_controller_only_mesh`, follow [controller assembly](nes_controller.omg) to the [controller shell](nes_controller_shell.omg).
- For the path to the monitor, follow [cable placement](nes_cables_crt.omg), [curve construction](nes_cable_smooth.omg) and the [CRT](nes_pvm_crt.omg).
