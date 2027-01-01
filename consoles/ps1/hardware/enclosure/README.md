# PlayStation enclosure

Start at [ps1_mesh.omg](ps1_mesh.omg), called by the
[SCPH-1001 workbench](../../../../apps/workbench/scph1001/workbench.omg).
Use `build_ps1_console_only_mesh` to inspect the [case](ps1_console_shell.omg)
and [console details](ps1_console_details.omg) in isolation.

- For the SCPH-1010 pad, [controller assembly](ps1_controller.omg) connects the [shell](ps1_controller_shell.omg) and [internals](ps1_controller_internals.omg).
- Check the [clamshell](ps1_controller_clamshell.omg) for the seam, wall thickness and resting pose. Use `build_ps1_controller_rear_mesh` to see the underside.
- For the removable card, start at [ps1_memcard.omg](ps1_memcard.omg).
