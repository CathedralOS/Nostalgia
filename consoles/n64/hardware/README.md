# Nintendo 64 hardware

Start with the [physical rig](n64_rig.omg) for simulation or the [assembly](enclosure/README.md) for mechanical work. The [NUS-001 workbench](../../../apps/workbench/nus001/README.md) combines the two with the [N64 console](../console.omg).

**Prototype status.** The nine mechanical parts include the four shell halves, the D-pad, two switch caps and two separate links under the deck. They support dimensional review and trial builds. Physical fit remains unverified. All board CAM produced by the workbench is simulation-only. Keep the copper-free controller gauge separate from electrical orders.

## Choose a task

| Task | Start here |
| --- | --- |
| Change a case, actuator or connector | [Console datums and stack](enclosure/console/README.md), [controller assembly](enclosure/controller/README.md), [Joybus mating pair](enclosure/peripherals/joybus.md) |
| Regenerate and verify parts | [CAD compiler and pinned toolchain](../../../tools/n64_cad_compile/README.md), [compiled assets](enclosure/assets/README.md), [mechanics tests](../../../tools/n64_mechanics/README.md) |
| Test controller PCB fit | [Board revision, gauge and audit](board/controller_reference.md), [electrical blockers](board/reference/electrical.md) |
| Trace board and Game Pak signals | [Switches and indicator](board/supply.md), [console and cartridge layouts](board/nus_fabrica_pcb.omg), [controller simulation](board/nus_ctrl_pcb.omg), [power tree](electrical/power_tree.omg), [cable paths](electrical/cables.omg) |
| Review bare boards | [Gerbers and site inventories](manufacturing/exports.omg) list geometry only. The motherboard ZIP has eleven files and the Game Pak ZIP has nine. Neither includes assembly selections. |
| Inspect or export the assembly | [Scene](enclosure/n64_mesh.omg), [part manifest](manufacturing/parts.omg), [print geometry](manufacturing/nus_cad.omg), [export CLI](../../../apps/workbench/nus001/export_cli.omg) |
| Follow a live reading | [Inventory](inventory/catalog.omg), [telemetry](inventory/readings.omg), [rig tests](tests.omg), [hardware audits](tests_audit.omg) |

Review [source history and evidence](PROVENANCE.md) before relying on a measurement. Geometry uses millimetres with +Y up and +Z toward the front. PCB layout coordinates use integer micrometres. The viewer converts to centimetres at assembly time.
