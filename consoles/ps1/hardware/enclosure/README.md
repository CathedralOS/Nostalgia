# PlayStation 1 (`SCPH-1001`) Enclosure

Start at [ps1_mesh.omg](ps1_mesh.omg), called by the
[SCPH-1001 workbench](../../../../apps/workbench/scph1001/workbench.omg).
All enclosure shells, buttons, controller clamshell halves, memory card shells, and the top RF shield are compiled 2-manifold B-Rep/CSG solids (`FCAD` v4 with dual-plane AO) built by [`tools/ps1_cad_compile`](../../../../tools/ps1_cad_compile/README.md).

## Entry & Assembly Modules
- [ps1_mesh.omg](ps1_mesh.omg): Master 3D studio scene, PU-8 drilled copper-laminate PCBA, KSM-440ACM optical drive, walnut studio desk, and 128-part kinematics.
- [ps1_console_shell.omg](ps1_console_shell.omg): Console lower/upper FCAD v4 shells, M3 case screws, and articulated domed CD-ROM lid.
- [ps1_console_details.omg](ps1_console_details.omg): Captive POWER/RESET/OPEN plungers, LED light-pipe, twin front controller/memory-card bays, launch 5-port rear I/O, and underside details.
- [ps1_controller.omg](ps1_controller.omg): Solid-kernel `SCPH-1010` digital controller clamshell, 4-piece segmented D-pad, color-coded face buttons, amber FR-2 PCBA, and PBD ferrite-choke cord.
- [ps1_memcard.omg](ps1_memcard.omg): Solid-kernel `SCPH-1020` memory card with 3-bay keyed connector mouth (`PicoMemcard`) seated in Slot 1.
- [ps1_pvm_crt.omg](ps1_pvm_crt.omg) & [ps1_sculpt.omg](ps1_sculpt.omg): Studio PVM-14 broadcast monitor and zero-alloc mesh pool helpers.

## Rooms
- [assets/](assets/README.md): Compiled FCAD v4 solid-kernel assets (12 parts).
- [console/](console/): Single-source-of-truth [`scph1001_datums.omg`](console/scph1001_datums.omg), [`ps1_shell_fcad.omg`](console/ps1_shell_fcad.omg) emitters, and [`ps1_laminate.omg`](console/ps1_laminate.omg) 2-face copper atlas baker.
- [controller/](controller/): Single-source-of-truth [`scph1010_datums.omg`](controller/scph1010_datums.omg).
- [peripherals/](peripherals/): Single-source-of-truth [`scph1020_datums.omg`](peripherals/scph1020_datums.omg).
