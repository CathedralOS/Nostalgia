# Original Xbox enclosure

Follow the [X00805 workbench](../../../../apps/workbench/x00805/workbench.omg)
to [xbox_mesh.omg](xbox_mesh.omg). Start at `build_x00805_mesh` for the full
scene or `update_x00805_kinematics` for parts that move after assembly.

- For the case, follow [shell geometry](xbox_shell.omg). The [CAD exports](xbox_cad.omg) build the printable lofts and mounting plate.
- For the Duke, [controller assembly](xbox_controller.omg) places the [shell](xbox_controller_shell.omg) and [accessory bay](xbox_controller_bay.omg). Check `solve_duke_desk_ground` if the pad floats.
- For a cable bend, follow the [scene wiring](xbox_cables_crt.omg) to the [curve helpers](xbox_smooth_cable.omg).
