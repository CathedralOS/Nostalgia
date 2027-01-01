# N64 hardware sources

[Hardware map](README.md) · [Regeneration and pinned compiler](../../../tools/n64_cad_compile/README.md)

| Area | Evidence and limits |
| --- | --- |
| Console | The [surface model](enclosure/console/n64_console_surface.omg) uses section approximations inherited from the project's Wesk reference work. The [assembly datums](enclosure/console/nus001_datums.omg) include proposed mounting and switch adaptations. Confirm critical dimensions on the target revision. |
| Controller | The [controller compiler notes](../../../tools/n64_cad_compile/controller/README.md) record the archived cage source, rim corrections and changes for PCB clearance. External scan provenance and manufacturing rights require independent confirmation. |
| Controller PCB | The [reference record](board/controller_reference.md) pins RWeick's CFS8120-200010-00 KiCad files by commit and checksum. The [fit gauge](board/reference/README.md) preserves the outline and nonplated holes under the included [GPL v3](board/reference/LICENSE). The [electrical review](board/reference/electrical.md) documents blockers on both examined revisions. |
| Controller port | The [Joybus notes](enclosure/peripherals/joybus.md) distinguish dimensions measured from an aftermarket connector model from the proposed grip, shroud and contacts. |
| Console and Game Pak boards | The [integration models](board/nus_fabrica_pcb.omg) exercise partial routed nets, including eight representative Game Pak contacts. Generated CAM is simulation-only. |

## Archive

The original migration record identifies `CathedralOS/Iris64` at `e5d8817`, directory `fabrica/`. Historical renders, scan references and exported meshes describe prior revisions. Regenerate the current [nine FCAD v2 assets](enclosure/assets/README.md) from the tracked Omega sources.
