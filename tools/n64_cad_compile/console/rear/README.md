# Rear bay and connector fit

**Unpowered prototype.** The tray is an empty fit gauge with a solid cord boss. The exported sockets and plugs describe insulating stock around separately fitted metal. Keep power disconnected. No latch, mains isolation, certified cable exit or contact preload has been qualified.

| Task | Where to start |
|---|---|
| Change a mounting axis | [Case datums](../../../../consoles/n64/hardware/enclosure/console/nus001_datums.omg), [drill stations](../../../../consoles/n64/hardware/board/layout/rear_terminals.omg) |
| Adjust a rib, sill, split or window | [Rear wall](../rear.omg), [shield trim](../shields.omg) |
| Adjust removable hardware | [Stepped power tray and closure](../brick.omg), [both jack and plug profiles](housing.omg) |
| Review the A/V plug leaves | [Load and support assumptions](../../../../consoles/n64/hardware/enclosure/console/rear/README.md), [finished lane checks](p7.omg) |
| Check an insertion | [Solid checks](fit.omg), [contact stock](../../../../consoles/n64/hardware/enclosure/console/rear_contacts.omg), [runtime registration](../../../../consoles/n64/hardware/enclosure/console/rear_io.omg) |
| Regenerate or export | [Compiler and manifest](../../README.md#regenerate-and-inspect) |

## Rounded web

The bay and cavity cutters use concentric R2.60 and R4.80 quarter circles, each with the same ten intervals. The 9° steps keep the larger arc's chord error at 0.0148 mm and the web between matching flats at 2.1932 mm, before intersections with other features. The narrower R1.10 jack corners share the 0.015 mm chord budget. Earlier five-sector core rounds changed direction by 18° across long strips above the power tray. Check these surfaces on both shell halves after regeneration.

## Inspect the fit

Use `n64_cad_compile console` and inspect the `REAR AV`, `REAR PSU` and `BRICK` lines. All positions are in assembly mm. Translate toward +Z for insertion. The case checks sample the two laps, through windows, panel stock, ten ribs, adjacent channels and both sill ramps after the shell is finished.

- A/V mates at X 65.51, Y 25.00. The guide opening is 17.60 × 6.50 with four corner chamfers and a 3.50 × 1.30 key. The tongue is 14.10 × 1.60 with a 0.14 axial lead on each flat. Keep the full thickness under the inserts from Z −70.85.
- Power mates at X −70.84, Y 21.20. Two upper radii key the collar. A lower stop spans the socket in front of the substrate at Z −53.80 to −52.85, with its top at Y 17.20. A 0.40 mm insulating floor extends 1.70 mm forward to the insert carrier. The lower plug lip ends at Z −54.05. The two arms pass above the stop at Y 17.50, beside the six barrels. The board edge at Z −52.50 clears the step by 0.35.
- The 109.30 × 35.20 tray has 2.00 stock and a 4.00 drop between ramps. Seat the closure on the flat rim at Y 32.25 and centre the collar on the 21 × 16 land at Z −58.10. The two seats assume a zero-thickness bond. Allow for real adhesive and tolerances before fabrication.

Fabrica checks continuous translation over the last 48 mm against the shell for the plug bodies, 40 mm for tray and closure and 4 mm against each jack. The power test uses all six turned insulating barrels in their installed frame. It checks the carrier seat and wall clearance, board-edge envelope, socket travel and that the blades cannot engage at the reversed stop. It also demands actual interference of both reversed plug bodies. A straight rear view can hide the open slot behind a partial stop. The compiler checks 21 sections across the mouth at each of Z −53.30, −52.60 and −51.30. Inspect the missing-floor case from above with the camera directed toward (−70.84, 21.20, −56.50) from (0.10, 0.14, −1.00) and (0.40, 0.41, −1.00) using a 46 mm horizontal span. The camera views are additional evidence. Review the empty rear, side and loaded hardware in [the inspector](../../../n64_mechanics/README.md).

## Evidence

Use the [archived lower case](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/assets/n64_console_bottom_asset.omg) as a secondary lateral reference. Rearward sections through the old recesses support roughly 111 mm across the power bay and 40 mm across A/V. The former shallow depth conflicted with a complete insert.

- The [Darkace1337 adapter](https://github.com/Darkace1337/N64PowerAdapter/tree/409022eff2a85804b2aa8d66baa9ff98789d4803) lower STEP spans X 26.548 to 135.848 mm and Y −29.70 to 5.50 mm in its frame. This gives the trial width and depth, excluding the latch. The author identifies the photographs as an earlier revision. They show a stepped foot and six socket contacts.
- The [modified gold console](https://github.com/jeffqchen/N64Digital-Mini-To-Full-HDMI-Adapter/blob/1119e0bb3b786951b3f6c67af747b8e6b5791376/Pics/13.jpg) shows the ceiling ribs, power sill, A/V tongue, top key and four lead-ins. The blue lower port is a modification. The [inside view](https://github.com/borti4938/n64adv2_pcb/blob/fbdcbedef0db11190e296cecda44dcd484c24a69/doc/img/shell_fit_no_cut.jpg) shows the split. Photographs establish feature types and proportions only.
- Register the [OpeN64 revision 03](https://github.com/cy-888/OpeN64/tree/4c40512f563ce95b60cce6f2ad0be6859ca31008) P6 drill midpoint at board (109, 108) mm. P4 and P7 contact bank centres give X −70.84 and +65.51. These are PCB tails. In particular the 3.06 mm power drill row spacing does not establish the 4.20 mm vertical mating pitch. The latter, all lead-ins, axes in height, lands and running clearances are proposed design dimensions.

Measure a matching physical board, contacts, cordset and case before using these dimensions for replacement parts. The short floor assumes a thin-wall process and support on a flat, insulated PCB. Verify fill, strength, solder mask and lead clearance on a real stack. Resolve overmould boundaries, draft, spring travel, isolation and retention independently. The [board comparison](../../../../consoles/n64/hardware/board/motherboard_reference.md) covers the different source outline and connector assumptions.
