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

## Parting through the arches

The common elevation grid in [controller_compile.omg](../../controller_compile.omg)
defines the parting cut, stepped return and wall reinforcement. Inverse distance
weighting of the control cage alone let the outside joint drift by nearly
3 mm at the center grip and over 4 mm at the side tips. The two tangent
rows then produced an inward fold if only the seam height was corrected.
Adjust both [cages](../upper_cage.omg) and check the local offset orientation,
the [lower skin](../lower_cage.omg), projected outline and assembled motion.

To reproduce the nominal profiles, section the archived upper triangles in
their stored millimetre frame. At integer Z from 6 to 74, isolate the center
grip (|X| < 30). At Z from 0 to 37 use the inner and outer sides of each
wing (37 < |X| < 66 and 67 < |X| < 85). On each flank take the lowest
crossing endpoint in the outermost 0.8 mm of the section. This excludes
the recessed tongue. Average elevations at ±X. The center fit is
Y = 26.31 + 0.1373 Z − 0.00354 Z². The side fit has a small cross slope
between the two wing edges. Blend its rear arc back toward the measured
shoulder contact. The unchanged rear cage controls the joint around
the bore and switches.

At the arches, repeat the measurement at integer |X| from 24 to 47,
using the outermost Z instead of X. At X = 36 mm the archived break
is near Z = −0.28 mm and Y = 24.18 mm. The finished wall must reach
the nearby probe at Z = −0.85 mm on each side. This detects a missing
landing even if a silhouette and the exposed deck appear continuous.

`GRIP_PARTING_OK` requires [17 paired rays](../feature_checks.omg) through
the exterior step after Boolean operations and mesh cleanup. Compare
the midpoint of the physical air gap to the nominal archived upper
height within 0.65 mm and the measured separation to the design clearance
within 0.01 mm. These are design checks. They cannot establish mold
shrinkage or part tolerance. For a negative control use both cages and
the unblended inverse distance field from `74f2f884`. The projected tip
lengths alone miss the seam error. Inspect shoulder and arch tangents
in the oblique and side views too.
