# GameCube enclosure

Follow the [DOL-001 workbench](../../../../apps/workbench/dol001/workbench.omg)
to [dol_mesh.omg](dol_mesh.omg). Start at `build_dol001_mesh_with_ctrl`
or isolate the case with `build_dol001_console_only_mesh`.

- From the [console shell](dol_console_shell.omg), check the [top deck](dol_top_deck.omg) and [rear panel](dol_console_rear.omg). For a cutaway, see [internals](dol_internals.omg) and [vents](dol_vent_internals.omg).
- For the DOL-003, follow [controller assembly](dol_controller.omg) to the [loft](dol_controller_loft.omg) and [subdivision surface](dol_controller_subd_fit.omg).
- Use `build_dol003_controller_only_mesh_with_board` to check the fit of the [controller internals](dol_controller_internals.omg).
