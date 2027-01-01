# PlayStation 2 enclosure

The [SCPH-30001 workbench](../../../../apps/workbench/scph30001/workbench.omg)
calls [ps2_mesh.omg](ps2_mesh.omg). Follow `emit_console_core` for the
[case](ps2_shell.omg) and `emit_gh004_pcba_clean` for the board.

- Use `build_scph10010_controller_only_mesh` to inspect the pad. Follow [controller assembly](ps2_controller.omg) to the [loft](ps2_controller_loft.omg), [shell](ps2_controller_shell.omg) or [internals](ps2_controller_internals.omg).
- The [memory card](ps2_memcard.omg) and [cabling](ps2_cables_crt.omg) have separate geometry.
- For a part that moves incorrectly, compare `setup_kinematic_topology` with `update_scph30001_kinematics` in the mesh builder.
