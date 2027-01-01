# SNES enclosure

The [SNS-001 workbench](../../../../../apps/workbench/sns001/workbench.omg)
enters [sns_mesh.omg](sns_mesh.omg) at the scene builders. Use
`build_sns001_console_only_mesh` to isolate a console fit problem.

- Check the [chassis](sns_chassis.omg) and [lower case](sns_chassis_lower.omg) against the [board assembly](sns_pcba.omg).
- For a controller part, start at [assembly](sns_controller.omg) and follow the [shell](sns_controller_shell.omg) or [internals](sns_controller_internals.omg). The pad has its own [shape helpers](sns_controller_prims.omg).
- For the display, start with [cabling and CRT placement](sns_cables_crt.omg) and follow the [monitor](sns_pvm_crt.omg).
