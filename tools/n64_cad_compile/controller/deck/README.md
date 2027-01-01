# NUS-005 crown and grips

The [controller compiler](../../controller_compile.omg) calls [loft.replace](loft.omg) twice, first for the outside and then for the cavity. Run `controller` and inspect the exported shells with [the anonymous trace](../../review/README.md) and `qualify`.

| File | Edit here |
| --- | --- |
| [guides.omg](guides.omg) | Plan curves of the raised crown and its rolled edge. The intermediate guide distributes sections across the control face. |
| [survey.omg](survey.omg) | Nominal smooth crown heights, board frame, and changing shoulder cross-section along the raised central spine. |
| [section.omg](section.omg) | Profile joins, grip knuckles, landing and cavity section constraints. |
| [Paired upper](../upper_cage.omg) and [lower](../lower_cage.omg) cages | Grip widths, wing cutbacks, center stem, rear shoulders and common plan sections at the parting rim. |
| [form.omg](form.omg) | Stock for the three recessed controls. |
| [loft.omg](loft.omg) | Replace the old cover, keep the tangent loop and connect the matched sections. |

## Construction

One half follows the original tangent ring from rear center at station 0 to center grip tip at 80. Mirror across X = 0. Each meridian starts on the axis, crosses an intermediate guide and reaches the crown boundary at point 12. Over the wings the roll ends at 17, the finger grip reaches its knuckle at 24, and the flank returns to the existing tangent ring at 28. The rear wall and the center grip have separate continuous spans. Each end of the axis collapses to a pole. The loft uses 20 exterior stations and 16 cavity stations per meridian, selected from the 29-point design profile. The upper comes from this connected surface before drilling the controls and attaching the posts.

Fabrica's [section tools](https://github.com/CathedralOS/Fabrica/tree/main/source/geometry/solid_kernel/sections) interpolate each fitted curve and height field, trace cubic spans and bridge the indexed meridians. Opening the old cover requires a single closed boundary. The replacement must have consistent winding, no open edges, positive volume and Euler characteristic 2. Opposing-wall distances and non-neighbor crossings need the separate checks on the finished part.

The cavity starts on the 1.8 mm inward offset of the retained base. It uses the same profile family as the exterior with a 2.16 mm inset of the crest in plan and a 2.02 mm allowance below the crown. The well stock increases the latter locally. The tighter turns ease into the existing inside wall. The deck and grip have different plan normals. Near the front arch the cavity follows the knuckle normal as the grip turns into the arch. Compared to carrying the crest normal into the grip, this moved the sampled base wall bound from 1.30 to 1.56 mm on the isolated shell. Recheck thickness after changing the L/R openings.

## Evidence and limits

The starting sections came from the archived [FCAD upper](../README.md#face-and-grip-reference), registered in the X,Z plane using D-pad, START, A, B and four C centers. A rigid fit gave a +0.444° rotation, −0.022 mm X and −0.549 mm Z translation, with 0.253 mm RMS and 0.393 mm maximum residual. There is no calibrated Y registration. The two wings disagree in height, by about 2.5 mm at X = ±52. Average the left and right section heights for the nominal crown, and retain both sides for independent inspection.

The tables are design controls in millimetres. They include nominal continuations through holes and beyond the trimmed domain. The face and the grip use different coordinates along their boundaries. Control positions, stock, board corner clearances and the stick opening constrain the fit. The archive cannot establish tooling tolerances or certify the shape. Recheck the finished model in side, end and oblique views, including the front arches and shoulder transitions. Contiguous returns alone do not establish agreement with a physical controller.

## Grip depth and taper

A plan outline cannot establish how a handle fills the palm. The former lower shell
passed nearly all the projected tip-distance screens but the base of each outer
grip rose only 2.43 mm in a section where the archive rose 4.77 mm. The lower
cage now follows the cross-sectional rise through the three handles. The common
rim controls the inner flanks. The upper knuckle profile keeps the thumb side
flatter than the underside. Changing a rim station also changes the parting
surface and cavity. Run both `controller` and `qualify` and inspect both lower
pin variants for non-neighbor intersections.

[Grip checks](../feature_checks.omg) take two Y-parallel rays per comparison.
Use the exterior maximum Y on the upper and minimum Y on the lower. For each
row take the second hit minus the first. Mirror X for the opposite side.
To reproduce the nominal values, decode both [archived FCAD files](../../qualification/shape/metrology.omg)
at `ee3d767e` in their own millimetre frames, intersect their triangles at
the listed X and Z, then average the signed differences from the two sides.
This cancels the unknown relative Y translation. The archive halves overlap
if simply assembled on their stored origins.

| Shell | First X, Z (mm) | Second X, Z (mm) | Nominal ΔY (mm) |
| --- | --- | --- | --- |
| Upper | 64, 10 | 73, 10 | −1.25 |
| Upper | 65, 28 | 73, 28 | −1.21 |
| Upper | 64, 8 | 66, 36 | −10.87 |
| Upper | 4, 28 | 4, 70 | −12.66 |
| Lower | 64, 10 | 73, 10 | 4.77 |
| Lower | 65, 28 | 73, 28 | 4.44 |
| Lower | 4, 42 | 11, 42 | 5.41 |
| Lower | 4, 54 | 10, 54 | 5.33 |

The production compiler checks each side separately within 0.75 mm of
the nominal rise. The [reference views](../../../n64_mechanics/README.md)
are a separate visual review. Their cameras fit control centers, leaving
the grips out of the fit. The blue view still shows longer tips than the
photo, while the gray view suggests a lateral offset at the center grip.
These projections disagree about shortening the handles. Preserve the
measured Z spans until a registered physical measurement is available.
