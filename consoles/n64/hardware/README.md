# Nintendo 64 hardware

Start with the [physical rig](n64_rig.omg) for simulation or the [assembly](enclosure/README.md) for mechanical work. The [NUS-001 workbench](../../../apps/workbench/nus001/README.md) combines the two with the [N64 console](../console.omg).

**Prototype status.** The [parts manifest](manufacturing/parts.omg) lists the mechanical exports for dimensional review and trial builds. Physical fit remains unverified. All board CAM produced by the workbench is simulation-only. Keep the copper-free controller gauge separate from electrical orders.

## Choose a task

| Task | Start here |
| --- | --- |
| Change a case, actuator or connector | [Console datums and stack](enclosure/console/README.md), [controller assembly](enclosure/controller/README.md), [Joybus mating pair](enclosure/peripherals/joybus.md) |
| Regenerate and verify parts | [CAD compiler and pinned toolchain](../../../tools/n64_cad_compile/README.md), [compiled assets](enclosure/assets/README.md), [mechanics tests](../../../tools/n64_mechanics/README.md) |
| Test controller PCB fit | [Board revision, gauge and audit](board/controller_reference.md), [electrical blockers](board/reference/electrical.md) |
| Check crystal lock and clock ratios | [Electrical clock domains](electrical/clock_domains.omg), [live RCP clock](../core/console.omg), [clock tests](tests.omg) |
| Trace board and Game Pak signals | [Switches and indicator](board/supply.md), [console and cartridge layouts](board/nus_fabrica_pcb.omg), [controller simulation](board/nus_ctrl_pcb.omg), [power tree](electrical/power_tree.omg), [cable paths](electrical/cables.omg) |
| Review bare boards | [Gerbers, KiCad layouts and site inventories](manufacturing/exports.omg) use the routed [simulation boards](board/nus_fabrica_pcb.omg). The motherboard ZIP has eleven files and the Game Pak ZIP has nine. Neither includes assembly selections. |
| Inspect or export the assembly | [Scene](enclosure/n64_mesh.omg), [part manifest](manufacturing/parts.omg), [print geometry](manufacturing/nus_cad.omg), [export CLI](../../../apps/workbench/nus001/export_cli.omg) |
| Follow a live reading | [Inventory](inventory/catalog.omg), [telemetry](inventory/readings.omg), [rig tests](tests.omg), [hardware audits](tests_audit.omg) |

Review [source history and evidence](PROVENANCE.md) before relying on a measurement. Geometry uses millimetres with +Y up and +Z toward the front. PCB layout coordinates use integer micrometres. The viewer converts to centimetres at assembly time.

## Follow a board contact

Start from [NUS-CPU-04](board/nus_fabrica_pcb.omg) or the [Game Pak](board/layout/cartridge.omg). The workbench and manufacturing exports use the same board builders. Use `export_nus_cpu04_kicad_pcb` or `export_nus01_cart_kicad_pcb` to inspect numbered contacts. The former 24-site `.net` export assigned every signal to pin 1 and has been retired. The inventory, top copper and outline exporters now take only an output buffer.

The [motherboard tests](tests.omg) reimport the board and check J1 power, ground and read signals. The [card audit](tests_audit.omg) checks the eight routed trial contacts across the pair. See [motherboard evidence](board/motherboard_reference.md) for limits on using those assignments. Battery-backed SRAM behavior belongs to the [simulated cartridge](electrical/cartridge.omg). The routed trial card uses a battery-free save device.
