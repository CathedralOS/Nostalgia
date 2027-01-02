# Dreamcast Solid-Kernel CAD Compiler (`dc_cad_compile`)

Offline pure-Omega B-Rep/CSG compiler that builds all watertight, 2-manifold,
dual-plane-AO FCAD v4 assets, binary STLs, and faceted STEP AP214 files for
the Sega Dreamcast (`HKT-3020` / `VA1`), `HKT-7700` controller, and `HKT-7000` VMU.

## Rooms
- [main.omg](main.omg) — CLI entry point (`all`, `console`, `controller`, `vmu`) and `slot_arc_travel` / `slot_gap` metrology checks.
- [console/shell.omg](console/shell.omg) — `dc_console_top` & `dc_console_bottom` (tapered lower tub, stepped parting lip, circular GD-ROM bay + open rear trapezoidal hinge apron creating real diagonal V-grooves, 6 right-front intake louvers, 11 rear exhaust slots, rear I/O pockets, modem bay cutout, 4 case screw towers, 6 VA1 standoffs).
- [console/lid.omg](console/lid.omg) — `dc_gdrom_lid` (monolithic domed circular disc + flush rear trapezoidal hinge wing) & `dc_rf_shield` (stamped VA1 EMI shield).
- [console/fascia.omg](console/fascia.omg) — `dc_front_fascia` (4-port Maple Bus fascia w/ machined U-shaped port scoops) & `dc_modem_housing` (flush-contour removable `HKT-7100` modem cartridge w/ RJ-11 pocket).
- [console/buttons.omg](console/buttons.omg) — `dc_btn_power` & `dc_btn_open` flanged captive plungers.
- [controller/shell.omg](controller/shell.omg) — `dc_ctrl_upper`, `dc_ctrl_lower`, `dc_ctrl_dpad` (sculpted curved-wing `HKT-7700` clamshell with open VMU LCD window, thumbstick dish, D-pad & ABXY bores, sweeping front arc groove, rear VMU spine hump, 6 screw counterbores, L/R trigger bays).
- [vmu/shell.omg](vmu/shell.omg) — `dc_vmu_front` & `dc_vmu_back` (`HKT-7000` VMU cartridge shell with recessed LCD bezel & top 14-pin connector).

## Usage
```sh
omega build --offline --build-dir build/dc_cad_compile tools/dc_cad_compile/build.omg
./build/dc_cad_compile/dc_cad_compile all
cp build/dc_cad/*_asset.omg consoles/dreamcast/hardware/enclosure/assets/
```
