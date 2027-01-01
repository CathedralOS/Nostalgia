# Dreamcast enclosure

The [HKT-3020 workbench](../../../../apps/workbench/hkt3020/workbench.omg)
uses [dc_mesh.omg](dc_mesh.omg). Follow `emit_console_core` for the
[case](dc_shell.omg) and `emit_va1_pcba_clean` for the VA1 board.

- Use `build_hkt7700_controller_only_mesh` for the pad. Follow [assembly](dc_controller.omg) to its [shell](dc_controller_shell.omg) and [internals](dc_controller_internals.omg).
- The [VMU](dc_vmu.omg) has its own geometry. Check its placement in the surrounding assembly before changing the accessory.
- For the display, trace [cable and monitor placement](dc_cables_crt.omg) to the [CRT](dc_pvm_crt.omg).
