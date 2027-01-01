# Wii enclosure

The [RVL-001 workbench](../../../../apps/workbench/rvl001/workbench.omg)
uses [rvl_mesh.omg](rvl_mesh.omg). Compare `build_rvl001_mesh` with
`build_rvl001_console_only_mesh` to isolate the console from the bench.

- Look in [console shell](rvl_console_shell.omg) for the housing and [console details](rvl_console_details.omg) for its fittings.
- The inserted SD and GameCube memory cards share [rvl_cards.omg](rvl_cards.omg).
- Start a Remote inspection at `build_rvl003_remote_only_mesh`. Follow [assembly](rvl_remote.omg) to its [shell](rvl_remote_shell.omg) and [internals](rvl_remote_internals.omg).
