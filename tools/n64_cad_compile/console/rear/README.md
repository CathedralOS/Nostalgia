# Rear bay and connector fit

**Unpowered prototype.** The tray is an empty fit gauge with a solid cord boss. The exported sockets and plugs describe insulating stock around separately fitted metal. Keep power disconnected. No latch, mains isolation, certified cable exit or contact preload has been qualified.

| Task | Where to start |
|---|---|
| Change a mounting axis | [Case datums](../../../../consoles/n64/hardware/enclosure/console/nus001_datums.omg), [drill stations](../../../../consoles/n64/hardware/board/layout/rear_terminals.omg) |
| Adjust a rib, sill, split or window | [Rear wall](../rear.omg), [shield trim](../shields.omg) |
| Adjust removable hardware | [Stepped power tray and closure](../brick.omg), [both jack and plug profiles](housing.omg) |
| Review the A/V plug leaves | [Load and support assumptions](../../../../consoles/n64/hardware/enclosure/console/rear/README.md), [finished lane checks](p7.omg) |
| Change a corner roll | [Perimeter](../shoulder.omg), [witnesses](reference.omg) and [verification](#roll-over-the-rear-corners) |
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

## Seat the guide between the rear jacks

The [lower receiver](../../cartridge/seating.md#installed-trial) puts
the guide below the tops of both board anchors. Their footprints and
the two plug cavities stay fixed. The [paired cuts](guide_fit.omg)
leave 0.35 mm between the guide and the housings. On the power side
relieve the underside to Y 27.55 outboard of X −58.99 and behind
Z −37.035. On the A/V side use X 58.15 and Z −37.145. Leave 0.80
between that cut and the inside wall at X 57.35.

The first A/V insert prevents cutting the full overlap from the guide.
Lower the inboard end of the anchor to Y 23.75 back to Z −47.75,
leaving the full height from X 58.50. The nearest insert begins at
X 58.92, just 0.42 away. Check that remaining wall, fill and retention
on a real moulding. [Socket sections](fit.omg) and [rail sections](../cartridge_guide.omg)
sample the finished parts 0.05 either side of the cuts to catch removal
of excess stock as well as missing cuts.

## Evidence

Use the [archived lower case](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/assets/n64_console_bottom_asset.omg) as a secondary lateral reference. Rearward sections through the old recesses support roughly 111 mm across the power bay and 40 mm across A/V. The former shallow depth conflicted with a complete insert.

- The [Darkace1337 adapter](https://github.com/Darkace1337/N64PowerAdapter/tree/409022eff2a85804b2aa8d66baa9ff98789d4803) lower STEP spans X 26.548 to 135.848 mm and Y −29.70 to 5.50 mm in its frame. This gives the trial width and depth, excluding the latch. The author identifies the photographs as an earlier revision. They show a stepped foot and six socket contacts.
- The [modified gold console](https://github.com/jeffqchen/N64Digital-Mini-To-Full-HDMI-Adapter/blob/1119e0bb3b786951b3f6c67af747b8e6b5791376/Pics/13.jpg) shows the ceiling ribs, power sill, A/V tongue, top key and four lead-ins. The blue lower port is a modification. The [inside view](https://github.com/borti4938/n64adv2_pcb/blob/fbdcbedef0db11190e296cecda44dcd484c24a69/doc/img/shell_fit_no_cut.jpg) shows the split. Photographs establish feature types and proportions only.
- Register the [OpeN64 revision 03](https://github.com/cy-888/OpeN64/tree/4c40512f563ce95b60cce6f2ad0be6859ca31008) P6 drill midpoint at board (109, 108) mm. P4 and P7 contact bank centres give X −70.84 and +65.51. These are PCB tails. In particular the 3.06 mm power drill row spacing does not establish the 4.20 mm vertical mating pitch. The latter, all lead-ins, axes in height, lands and running clearances are proposed design dimensions.

Measure a matching physical board, contacts, cordset and case before using these dimensions for replacement parts. The short floor assumes a thin-wall process and support on a flat, insulated PCB. Verify fill, strength, solder mask and lead clearance on a real stack. Resolve overmould boundaries, draft, spring travel, isolation and retention independently. The [board comparison](../../../../consoles/n64/hardware/board/motherboard_reference.md) covers the different source outline and connector assumptions.

## Roll over the rear corners

Run `n64_cad_compile console`, then replay `n64_deck_trace --rear-roll build/n64_cad_top.stl`. Keep the checks separate.

- `REAR_ARC` still gauges the wall against eight horizontal circle fits and checks all 496 radial spans. The [fit description](../../../../consoles/n64/hardware/enclosure/console/README.md#rear-corner-return) identifies the earlier reconstructed upper.
- `REAR_ROLL` measures dihedrals on the paired finished casing. For each side use edge midpoints at |X| = 87…118, Y = 45.6…65 and Z = −98…−66 mm. Both incident faces must have normal dot product ≥ 0.25 with the unit direction toward the outer, upper, rear octant. This selects the exterior of the turn. The largest turn must stay ≤ 12°. An empty selection fails.
- `REAR_PROFILE` measures 20 [witnesses](reference.omg) per side against the finished solid or an anonymous STL. Keep the assembly frame fixed. The [closest point](https://github.com/CathedralOS/Fabrica/blob/9870c1e/source/geometry/solid_kernel/relations/proximity.omg) must lie on an outward face. Require RMS below 0.35 and peak below 0.75 mm on **each** side. Distances are unsigned. The STL reader retains independent triangles.

- `REAR_WALL` checks 36 solid [patches](#rear-saddle) per side immediately inside the rolled corners.

### Why the former dome failed

The earlier loft applied four fixed inset ratios to the whole outline and raised each ring by a fraction of the deck height. It passed the horizontal checks through Y = 52 mm while turning too early above the rim. The two sides of the [36,276-triangle direct conversion](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) show a tighter turn. The [16,000-triangle reconstruction](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) rounds this area more. Both derive from the same Wesk Top.stl. They provide different reductions of one measurement.

For an oblique section in assembly millimetres, use |X| = 80 + R sin θ and Z = −62 − R cos θ. Intersect both sides of each FCAD independently. Take the largest R at fixed Y or the largest Y at fixed R. At θ = 45° the readings are

| Station | Direct left / right | Reconstructed left / right | [Prior](https://github.com/CathedralOS/Nostalgia/blob/e59f2424/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) | Revised |
|---|---|---|---:|---:|
| R at Y = 46 | 34.384 / 34.339 | 34.314 / 34.352 | 34.205 | 34.344 |
| R at Y = 52 | 33.835 / 33.828 | 33.396 / 33.487 | 33.146 | 33.920 |
| R at Y = 54 | 33.683 / 33.646 | 33.091 / 33.168 | 31.630 | 33.779 |
| Y at R = 32 | 56.418 / 56.286 | 55.900 / 55.844 | 53.731 | 56.597 |

Use the [perimeter](../shoulder.omg) to change the wall and roll. Follow the plan quadrant with uniformly spaced directions using the available meridians. Above Y = 45.6 use 0.07 mm inward draft per millimetre of rise. Meet the local roof slope with a [tangent arc](https://github.com/CathedralOS/Fabrica/blob/9870c1e/source/geometry/solid_kernel/sections/profile.omg) over eight intervals. The 2.65 mm outer radius and 3.40 mm guide radius are fit choices. The second controls the reference for the 2.20 mm cavity offset. Reuse the existing rings and retain the boundary of the deck grid. Below the roof transition, keep the rear opening profiles clear of the displaced wall stations.

### Independent checks

At θ = 24°, 39°, 48°, 60° and 75° record the highest Y at R = 28, 30 and 31 mm, then the farthest R at Y = 54 mm. Use the direct conversion and store each ordinate to 0.001 mm. These stations were held out of fitting the corner. Measuring 3D distance retains the steep station at 24°, R = 31 where the two archived Y values differ by 0.803 mm.

| Exported STL | Left RMS / peak, mm | Right RMS / peak, mm |
|---|---:|---:|
| Prior | 1.258 / 2.016 | 1.232 / 1.982 |
| Revised | 0.087 / 0.217 | 0.113 / 0.205 |

The former asset had a 32.470° turn between adjacent faces at (103.004, 53.262, −85.157) mm. The paired revised shell peaks at 10.963° in the inspected box. At Y = 52 mm the older reconstructed circle fit worsens from 0.308 mm peak to 0.732 mm. Preserve its 1 mm limit and check the upper grille, joint, connector insertion and roof clearance on every change. Other case edges fall outside this inspection. Neither image agreement nor the sampled profile establishes draft or production tolerances.

## Rear saddle

The former corner sweep passed `REAR_ROLL` outside |X| = 87 mm. Its wall and dome rows used different blend weights between |X| = 48 and 90. At a given X that interpolation paired a nearly horizontal part of one meridian with the vertical wall of another. It left a visible ridge inside the inspected corners. The old broad centre dome also turned in too early.

Use the farthest rear surface in the direct [Top.stl conversion](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg). Keep assembly coordinates and measure D = −Z. At Y = 45.625 the right half reads D = 93.547, 93.398, 92.647 and 91.817 mm for X = 28, 40, 60 and 76 mm. The left opening interrupts this row. For a centre check, D = 93.701 at X = 0 and Y = 49. Use D = 93.98 − 0.000370 X² mm at Y = 45.60 and continue the 0.07 draft through the entire saddle. Approach the plan quadrant between |X| = 78 and 91.10. Keep the lower wall and rear openings. Move the last intermediate wall station 55% of the remaining distance to the drawn line before meeting the common tangent. The upper eight intervals now span the same tangent roll on every meridian.

To reproduce the comparison on the anonymous upper STL, sample |X| = 0…86 at 2 mm steps at Y = 49.375, 51.125, 52.875 and 54.625. Record the most negative Z. Count X = 0 on both sides. The table reports fixed-height residuals to the corresponding side of the same direct conversion. They include tangency error where a nearly horizontal surface crosses a fixed-height section.

| Region | Before, RMS / peak mm | After, RMS / peak mm |
|---|---|---|
| Left, 176 | 1.363 / 4.557 | 0.096 / 0.322 |
| Right, 176 | 1.308 / 4.557 | 0.098 / 0.618 |
| Left, 60 for X magnitude ≥ 58 | 0.533 / 0.918 | 0.087 / 0.113 |
| Right, 60 for X magnitude ≥ 58 | 0.578 / 0.960 | 0.030 / 0.060 |

At the 900 × 675 rear camera in [view_check](../../../../apps/workbench/nus001/view_check.omg), cast a ray through the centre of each pixel using the original camera pose and compare the first upper-shell face. At (445, 467) the outward Y component was 0.496 against 0.061 on the direct conversion. At (830, 313) it was 0.377 against 0.071. Both are now 0.070. These comparisons use flat triangle normals and do not depend on the renderer’s smoothing.

### Test the inner wall on the finished mesh

`REAR_WALL` uses [Fabrica’s patch comparison](https://github.com/CathedralOS/Fabrica/blob/6498545/source/geometry/reference/README.md#compare-two-surface-patches). Cover each side at |X| = 64…84 in steps of 4 and Y = 49.5…54.5 in steps of 1. Start at Z = −92. Along outward −Z record the highest hit at each centre and eight evenly spaced stations on a 0.60 mm circle in the (−X, +Y) frame. Store centre height, ring mean and two fitted slopes from the direct conversion to three decimals. Require all 648 crossings. Report the worst tilt location as assembly X,Y.

Apply the same 0.35 RMS and 0.75 peak budgets as the corner to centre offsets on each side. Require tilt below 8° (about 0.084 mm rise over a 0.60 mm radius on a level wall) and signed centre-minus-mean differences below 0.05 mm in magnitude. These are surface review budgets. The recorded samples share a source with the fitting data. They do not establish tool accuracy.

| Anonymous upper STL | Max offset mm | Max tilt ° | Max sag difference mm |
|---|---:|---:|---:|
| Original | 1.208 | 32.756 | 0.114 |
| Corner roll only | 0.962 | 14.315 | 0.038 |
| Common tangent and draft | 0.114 | 3.999 | 0.019 |

The corner-only alternative passed all 40 nearest-point checks. Its ridge was visible nearer the centre in the rear view. At X = 70.200 and Z = −91.800 its height differed by 4.782 mm, yet the nearest surface was only 0.920 mm away. Sampling the draft along its own normal avoids amplifying small shifts near a vertical tangent. Keep the separate tilt limit to detect a ledge inside the distance budget.
