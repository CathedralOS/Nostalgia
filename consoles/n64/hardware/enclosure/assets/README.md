# Compiled mechanical parts

Use the [CAD compiler and pinned build instructions](../../../../../tools/n64_cad_compile/README.md) to regenerate these FCAD assets. Edit the authoring inputs in the [console](../console/README.md) and [controller](../controller/README.md) guides. Each Omega module embeds a compact binary mesh as Base64, with floating-point millimetre coordinates and encoded shading normals.

Use the same Fabrica revision for the compiler and renderer. The NUS-001 case and NUS-005 shell halves use [FCAD v4](https://github.com/CathedralOS/Fabrica/tree/main/source/platform/headless/solid#local-visibility-for-real-time-views) to store visibility with and without the opposite half. The case uses a 2.8 mm search with full occlusion for the first 1.6 mm to resolve the apron and rolled seam. The controller export includes the separately compiled shoulders and directional rocker as blockers in their unpressed pose. Live key transforms still move their geometry. The stored lighting estimates remain fixed over the short stroke. Compare both poses with [traced joint views](../../../../../tools/n64_mechanics/README.md). Register both pairs in [the pose builder](../n64_mesh.omg) before solving kinematics. Render a split view after regenerating to check that interior surfaces become visible. Compare STL positions to verify geometry separately.

| Part | Lower or power | Upper or reset |
| --- | --- | --- |
| NUS-001 case | [Lower](n64_console_bottom_asset.omg) | [Upper](n64_console_top_asset.omg) |
| Lid retention | [Rocker](base/n64_lid_release_asset.omg), [cradle](base/n64_lid_cradle_asset.omg) | [Torsion pin](base/n64_lid_axle_asset.omg) |
| Removable service covers | [Underside EXT](base/n64_ext_cover_asset.omg) | [Expansion](base/n64_expansion_asset.omg) |
| NUS-005 controller | [Lower](n64_ctrl_lower_asset.omg) | [Upper](n64_ctrl_upper_asset.omg) |
| NUS-005 shoulders | [Left](shoulders/n64_ctrl_left_shoulder_asset.omg) | [Right](shoulders/n64_ctrl_right_shoulder_asset.omg) |
| Console switch caps | [Power](n64_power_asset.omg) | [Reset](n64_reset_asset.omg) |
| Separate links under the deck | [SW1 power](n64_power_link_asset.omg) | [SW2 reset](n64_reset_link_asset.omg) |

The [lower RF tray](base/n64_rf_tray_asset.omg), [upper shield](base/n64_rf_cap_asset.omg) and [thermal spreader](base/n64_spreader_asset.omg) come from the [formed stock compiler](../../../../../tools/n64_cad_compile/console/shields.omg). See [assembly dimensions and limitations](../console/README.md).

The [EXT cover](base/n64_ext_cover_asset.omg) and [service recess](../../../../../tools/n64_cad_compile/console/ext_bay.omg) share the dimensions in the [console assembly](../console/README.md). The cover uses two replaceable adhesive strips.

The two [Joybus banks](joybus/) include a housing and six terminals per pair. Use the [assembly notes](../peripherals/joybus.md) and [compiler](../../../../../tools/n64_cad_compile/joybus/README.md) for axes, land placement and installed clearance.

The [cartridge compiler](../../../../../tools/n64_cad_compile/cartridge/README.md) produces the [label half](cartridge/n64_cart_front_asset.omg) and [screw half](cartridge/n64_cart_rear_asset.omg). Regenerate both whenever the PCB mounting pattern changes.

The [NUS-004 carrier](cartridge/n64_pak_body_asset.omg), [service cap](cartridge/n64_pak_cap_asset.omg) and [mechanical card gauge](cartridge/n64_pak_card_asset.omg) share the [Controller Pak compiler](../../../../../tools/n64_cad_compile/pak/README.md).

The [Game Pak guide](cartridge/n64_guide_asset.omg) seats on J1 and carries two [hinged dust doors](../peripherals/nus01_door.omg). Their shared [leaf](cartridge/n64_dust_leaf_asset.omg) is exported once. The runtime uses the common solid builder for both instances.

The [axial controls](buttons/) store local visibility separately from the triangle data. See [key datums](../controller/button_stack.omg) and [tooling](../../../../../tools/n64_cad_compile/controller/controls/README.md).

The [directional rocker](n64_ctrl_dpad_asset.omg) is a separate moving part. Its [compiler](../../../../../tools/n64_cad_compile/controller/dpad.omg) cuts all four arrows and the central thumb well into the solid.

The [four stick components and Z board](controls/) share the same [joint, gate and seat](../../../../../tools/n64_cad_compile/controller/controls/README.md) as the export CLI.

The [part manifest](../../manufacturing/parts.omg) reads sizes and mesh counts from the current assets. The [3MF exporter](../../manufacturing/nus_cad.omg) rejoins split shading vertices at identical positions within each console half. Refer to the [workbench exports](../../../../../apps/workbench/nus001/README.md) for prototype output and to [provenance](../../PROVENANCE.md) for measurement limits.
