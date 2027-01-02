# Dreamcast Enclosure (`HKT-3020` / `HKT-7700` / `HKT-7000`)

The [HKT-3020 workbench](../../../../apps/workbench/hkt3020/workbench.omg)
uses [dc_mesh.omg](dc_mesh.omg), which assembles 13 compiled 2-manifold
solid-kernel FCAD v4 parts (produced by [dc_cad_compile](../../../../tools/dc_cad_compile/README.md))
and a drilled 2-face copper-laminate `VA1` mainboard.

## Rooms
- [console/](console/) — single-source console datums ([hkt3020_datums.omg](console/hkt3020_datums.omg)), FCAD v4 asset emitters ([dc_shell_fcad.omg](console/dc_shell_fcad.omg)), and 2-face copper laminate atlas baker ([dc_laminate.omg](console/dc_laminate.omg)).
- [controller/](controller/) — single-source `HKT-7700` controller & `HKT-7000` VMU datums ([hkt7700_datums.omg](controller/hkt7700_datums.omg)).
- [assets/](assets/) — 13 compiled dual-plane-AO FCAD v4 solid-kernel assets (`dc_console_top`, `dc_console_bottom`, `dc_gdrom_lid`, `dc_front_fascia`, `dc_modem_housing`, `dc_btn_power`, `dc_btn_open`, `dc_rf_shield`, `dc_ctrl_upper`, `dc_ctrl_lower`, `dc_ctrl_dpad`, `dc_vmu_front`, `dc_vmu_back`).

## Assembly Entry Points
- [dc_mesh.omg](dc_mesh.omg) — master 3D scene, drilled `VA1` copper-laminate PCBA, and 128-part kinematics.
- [dc_shell.omg](dc_shell.omg) — console shell, articulated GD-ROM lid, front fascia, flush modem, ports, & internal PSU/GD-ROM/fan.
- [dc_controller.omg](dc_controller.omg) — `HKT-7700` controller shells, Hall-effect thumbstick/triggers, ABXY/D-pad/START, & internal PCBA.
- [dc_vmu.omg](dc_vmu.omg) — separable `HKT-7000` VMU cartridge & 48x32 dot-matrix LCD.
- [dc_cables_crt.omg](dc_cables_crt.omg) & [dc_pvm_crt.omg](dc_pvm_crt.omg) — warm satin walnut studio bench, PVM-14 CRT, & PBD cables.
- [dc_cad.omg](dc_cad.omg) — STL / 3MF / STEP AP214 / SVG manufacturing exports & `DeviceAudit` / Gate 11 reference parity.
