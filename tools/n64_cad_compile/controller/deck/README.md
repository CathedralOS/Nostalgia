# NUS-005 crown and grips

The [controller compiler](../../controller_compile.omg) calls [loft.replace](loft.omg) twice, first for the outside and then for the cavity. Run `controller` and inspect the exported shells with [the anonymous trace](../../review/README.md) and `qualify`.

| File | Edit here |
| --- | --- |
| [guides.omg](guides.omg) | Crest, landing, grip knuckle and [lip setback](registration.md#keep-the-ledge-and-its-cutter-registered). The intermediate guide distributes sections across the control face. |
| [survey.omg](survey.omg) | Crown heights, central spine and the [horizontal sections through both arches](#shape-the-two-front-arches). |
| [section.omg](section.omg) | Profile joins, landing and cavity section constraints. |
| [Registration and ledge sections](registration.md) | Separate archival pose from physical terrace shape and reproduce the finished `WING_LEDGE` tests. |
| [Paired upper](../upper_cage.omg) and [lower](../lower_cage.omg) cages | Grip widths, wing cutbacks, center stem, rear shoulders and common plan sections at the parting rim. |
| [form.omg](form.omg) | Stock for the three recessed controls and [grip core taper](#grip-tooling-and-stock). |
| [tips.omg](tips.omg) | Fit the common arch rows to the exterior survey and refine the grip ends before forming the joint and cavity. |
| [loft.omg](loft.omg) | Replace the old cover, keep the tangent loop and connect the matched sections. |

## Construction

One half follows the original tangent ring from rear center at station 0 to center grip tip at 80. Mirror the exterior across X = 0. Evaluate the two interior cutter envelopes independently. Each meridian starts on the axis, crosses an intermediate guide and reaches the crown boundary at point 12. Over the wings the roll ends at 17, the finger grip reaches its knuckle at 24, and the flank returns to the existing tangent ring at 28. The rear wall and the center grip have separate continuous spans. Each end of the axis collapses to a pole. The loft uses 21 exterior stations, 26 on the free palm, and 16 cavity stations per meridian. Both profiles use 31 storage slots. The upper comes from this connected surface before drilling the controls and attaching the posts.

Fabrica's [section tools](https://github.com/CathedralOS/Fabrica/tree/main/source/geometry/solid_kernel/sections) interpolate each fitted curve and height field, trace cubic spans and bridge the indexed meridians. Opening the old cover requires a single closed boundary. The replacement must have consistent winding, no open edges, positive volume and Euler characteristic 2. Opposing-wall distances and non-neighbor crossings need the separate checks on the finished part.

The cavity starts on the 1.8 mm inward offset of the retained base. It uses the same profile family as the exterior with a 2.16 mm inset of the crest in plan and a 2.02 mm allowance below the crown. The well stock increases the latter locally. Sample the crown symmetrically, then pass signed station X to [form.stock](form.omg) when computing cavity height. Reusing the C-cluster allowance at the opposite X position used to leave only 1.133 mm beneath the D-pad dish. A 0.40 mm D-pad allowance restores about 1.39 mm at the thinnest sampled section. Check the opposing D-pad recess and cavity faces, and re-run both rocker sweeps. The control axes and the outer meridians stay fixed. The tighter turns ease into the existing inside wall. The deck and grip have different plan normals. Near the front arch the cavity follows the knuckle normal as the grip turns into the arch. Compared to carrying the crest normal into the grip, this moved the sampled base wall bound from 1.30 to 1.56 mm on the isolated shell. Recheck thickness after changing the L/R openings.

## Evidence and limits

The starting sections came from the archived [FCAD upper](../README.md#face-and-grip-reference), registered in the X,Z plane using D-pad, START, A, B and four C centers. A rigid fit gave a +0.444° rotation, −0.022 mm X and −0.549 mm Z translation, with 0.253 mm RMS and 0.393 mm maximum residual. There is no calibrated Y registration. The two wings disagree in height, by about 2.5 mm at X = ±52. Average the left and right section heights for the nominal crown, and retain both sides for independent inspection.

The tables are design controls in millimetres. They include nominal continuations through holes and beyond the trimmed domain. The face and the grip use different coordinates along their boundaries. Control positions, stock, board corner clearances and the stick opening constrain the fit. The archive cannot establish tooling tolerances or certify the shape. Recheck the finished model in side, end and oblique views, including the front arches and shoulder transitions. Contiguous returns alone do not establish agreement with a physical controller.

## Spine and shoulder returns

A six millimetre section across the raised spine registered the correct
total drop even when the wall turned a millimetre early. Define the
cross-section by the center, depth and half width in [survey.omg](survey.omg).
Move the [crest and intermediate guides](guides.omg) with the step.
In [section.omg](section.omg), the rear tangent steepens over the two
pivots. This leaves more stock between the crown and the moving paddle.
Sampling a steep break between unrelated meridians can replace the face
with alternating long triangles. Check both bevels in the oblique capture.

For a physical comparison, take the outermost Y crossing of the archived
upper at both signs of X in its original frame. Average the two drops to
cancel the measured left/right height mismatch. The [finished shell
checks](../feature_checks.omg) require each side independently, using the
same ±0.75 mm comparison budget as the grips. Values are in millimetres.

| Z | Absolute X | Nominal drop | Previous drop | Revised drop |
| ---: | ---: | ---: | ---: | ---: |
| −62 | 26 to 29 | 0.52 | 1.81 | 0.92 |
| −62 | 29 to 31 | 2.10 | 1.43 | 2.21 |
| −57 | 26 to 28 | 0.23 | 1.15 | 0.39 |
| −57 | 28 to 31 | 2.43 | 1.33 | 2.05 |

A negative control uses the [prior guides and survey](https://github.com/CathedralOS/Nostalgia/tree/a4c4daa7/tools/n64_cad_compile/controller/deck)
with the new checks. The old long chord still passes but three of the
four short chords fail on each side. Over the integer grid |X| = 25…31
and Z = −66…−48, RMS of the mean Y residual falls from 0.485 to 0.159 mm,
with peak 0.354 mm. This does not cover the rear overhang. Expanding the
grid to |X| = 23…34 and Z = −65…−46 gives 237 sites with both flanks
present at Y > 24 mm. RMS here falls from 0.464 to 0.230 mm. At |X| = 33,
Z = −64 the proposed return still sits 1.32 mm high. The archive and
proposed hinge differ in both opening extent and actuator geometry.

Check the terminal taper separately. The shoulder cut crosses the rounded
outside, so section height tends to zero right at their intersection.
`SHOULDER_TAPER` locates that intersection 0.001 mm above the cutter plane
and measures the remaining Y span 1.0 mm inward along Z. On each side
sample from 1 mm inboard to 3 mm outboard of the pivot at 0.25 mm pitch.
Every ray must meet the cutter plane and find at least 1.0 mm of rise.
Keeping the new guides and restoring only [the old rear tangent](https://github.com/CathedralOS/Nostalgia/blob/a4c4daa7/tools/n64_cad_compile/controller/deck/section.omg)
leaves 0.900 mm on both sides and fails this check. The revised minimum
is 1.069 mm. Check 4228 still measures wall along the local surface normal.
These samples do not establish draft, a continuous lower bound or moldability.

### Plan turn above L and R

A chord measured in Y can locate the spine step and still miss a long
ramp in plan. Check the *bare* upper first. The right shoulder key reaches
D = 66.70 near X = 34. It partly hides the shell when
looking down the button axes. Compare the populated `reference` and
`joints` views separately.

Use the [archived FCAD pair](../README.md#face-and-grip-reference) in
its stored frame. At fixed X cut the triangles by that plane. Take the
rear intersection D = −Z every 0.05 mm in Y and retain the greatest D
on each shell. For comparison sample at X = ±i + 0.003 mm with integer
i from 24 to 65. The small offset avoids a coincident edge. Average the
mirrored depths. The baseline is [#940](https://github.com/CathedralOS/Nostalgia/tree/a2375528).
Disagreement between the two sides includes reference pose uncertainty.
The archived heights differ by about 1.9 mm across X = ±40 and 3.2 mm
across X = ±66 at D = 46. They cannot establish a calibrated Y datum.

| Plan RMS to archive, mm | Before | After |
| --- | ---: | ---: |
| Upper, i = 24…65 | 1.759 | 0.695 |
| Upper, odd i only | 1.750 | 0.710 |
| Lower, i = 24…65 | 2.385 | 1.594 |
| Lower, odd i only | 2.359 | 1.603 |

The lower shell is still over 2 mm RMS away near the inboard hinge.
From the cord centre to X = 24, its RMS rises from 0.52 to 0.68 mm.
Measure a physical unit before committing the split to tooling.

The [shared cage](../shoulders.omg) carries the turn through two
successive stations at |X| = 31. Their upper tangents straddle that
station. Carrying only the outer guides inward folded eight triangles
in the offset below the pivot. The lower tangent and underside follow
the same turn. The upper tangent continues over the moving key while
[the rolled shoulder](section.omg) pulls back towards the crown.

Preserve [the height net](survey.omg) around the C-up flange. The broader
trial changed the ordinates at X = 50 and 60, D = 52 and failed
button guide construction. With those ordinates retained, compare
the highest Y on integer stations X = 34…62, D = 44…60. Average
opposite sides only where all six samples exceed Y = 25.
RMS across 402 sites falls from 0.46 to 0.39 mm. At fixed Y = 28,
rear depth RMS from X = 30…64 worsens from 1.38 to 1.54 mm. The
highest point and the rearmost point do not determine the whole roll.

[The `LOCAL_SECTIONS` plan check](../feature_checks.omg) measures
the rear intersection at Y = 25, above the 24.82 mm blade cut. Two
successive 6 mm chords must retreat on each side and the first retreat
must be at least twice the second. This design limit distinguishes
a turn from a broad ramp. It allows more spread than the archive.

| Absolute X interval, mm | Archived retreat, mm | Before, mm | After, mm |
| --- | ---: | ---: | ---: |
| 28…34 | 8.37 | 4.27 | 5.88 |
| 34…40 | 0.97 | 3.29 | 2.30 |

Rebuild `controller` keeping [the check](../feature_checks.omg) and
restoring the prior [cage rules](https://github.com/CathedralOS/Nostalgia/blob/a2375528/tools/n64_cad_compile/controller/shoulders.omg),
section and survey. `WING_RETURN`, `CORD_ARCH` and `SHOULDER_TAPER`
pass while `LOCAL_SECTIONS` fails. A passing turn does not establish
stock behind the pivot, PCB clearance or draft.

For a separate check, hold the two [reference cameras](../../../n64_mechanics/README.md)
fixed. In each 800 × 800 source start at row 300, walk up each column to
the first alpha value below 128 and use the boundary of the last opaque
pixel. Compare with the highest projected triangle crossing at that
column. These are vertical RMS errors in pixels. The second number
includes both shoulder keys at rest. The blue cord hides much of the
right shoulder, so only the outer end is included.

| Camera and columns | Before, bare / with keys | After, bare / with keys |
| --- | ---: | ---: |
| Grey 230…390 | 6.72 / 5.93 | 4.66 / 4.36 |
| Grey 570…690 | 5.44 / 5.90 | 4.54 / 6.20 |
| Blue 125…288 | 16.16 / 9.16 | 11.57 / 8.50 |
| Blue 640…675 | 20.75 / 14.05 | 12.09 / 12.08 |

The right grey silhouette with the key installed is worse. The rear
paddle projects beyond the shell near the hinge. Its overlap and
motion still need separate evaluation against a physical part. Neither
the photographs nor these residuals set nominal dimensions.

## Cord arch

The centre of the upper shell used to stop 1.77 mm short of the stored
archive near the joint. At X = ±24 mm the cavity could not pull cleanly
past a bulge in the outer wall. Offsetting upper guides from the straight
PCB edge produced a local reversal of 0.495 mm even though the top
finished farther inward than the lip.

Use the [archived pair](../README.md#face-and-grip-reference) in its
stored frame. At each integer |X| through 25 mm intersect the triangles
with the section plane, take the largest D = −Z and average mirror
stations. Fit the even upper stations to the circle through D = 77.12 mm
at X = 0. Radii from 65 to 100 mm in 0.1 mm increments give the best
RMS error of 0.033 mm at R = 81.6 mm. The odd stations favour 81.5 mm.
The lower shell independently gives about R = 82.5 mm with the centre
depth free, using odd stations from 7 to 25 mm outside the bore. The
archive is scan-derived and lacks an independently measured pose.

[Shoulders](../shoulders.omg) sets both sides of the split from an
R82 arc, D = 77.45 mm at the centre before subdivision. Tangent guides
on each side withdraw from the lip. A separate [crest](guides.omg)
starts at D = 75.00 mm. [The return](section.omg) rolls into this
wall before the joint and eases into the original hinge taper. The
[retainer and its seat](../controls/README.md#controller-cord-capture)
move together. Use the finished housing to check PCB clearance.

| Plan RMS to stored archive, mm | Prior | Arch |
| --- | ---: | ---: |
| Upper, all 26 stations | 1.043 | 0.324 |
| Upper, odd stations | 1.018 | 0.332 |
| Lower, all 26 stations | 0.401 | 0.511 |
| Lower, 6 to 25 mm | 0.439 | 0.402 |

The lower comparison worsens around the revised cord seat. Its maximum
difference rises from 0.86 to 1.34 mm. Verify that region against a
physical controller and boot before fixing the joint for production.

Inspect `CORD_ARCH` during a controller build. [The finished-wall
test](../feature_checks.omg) casts 29 rays per section from Y = 20 to
27 mm in 0.25 mm increments at X = ±4, ±8, …, ±24 mm. The first
crossing at Y = 20 has a 0.65 mm design budget relative to the archived
plan support at that station. Each section needs 0.123 mm net withdrawal
over 7 mm (1°) and allows at most 0.01 mm of local reversal. The arch
gives a 0.474 mm peak deviation, at least 0.572 mm net withdrawal and
no measurable reversal at this spacing. Check draft on individual
facets separately.

In this study the all-face blocked projected areas (5106) fell from
430.31 to 351.02 mm² above and 270.44 to 267.63 mm² below. The lower
area-stratified screen (5104) went from 0 of 80 to 4 of 81 blocked.
The first witness at X = −68.06155, Z = −45.67016 on the outer wing
already had an obstruction along +Y in the prior STL. From the face
centroid, the two nearly vertical facets gave 0.8213 mm to the next
intersection before and 0.8220 mm after, with the same 0.0000031 mm²
projected blocker area. Different sample membership can expose earlier
issues. Both checks remain in the release report.

## Outboard wall and landing

The [shoulder cage](../shoulders.omg) supplies the shared seam and both
tangents. Keep the five rows separately editable. A control point is an
input to subdivision. The first upper row is removed when this deck is
installed, but still sets the retained tangent. Moving only the common
rim left a fold under the crown. Fit the side and rear stations with the
[crest, landing](guides.omg) and [knuckle](guides.omg), then inspect the
cavity over the same interval. At the tightest turn the cavity needs a
direct return to the tangent ring. Delaying the blend into the knuckle
keeps those sections ordered.

The former 78.8 mm outer station produced a side silhouette 2.437 and
2.509 mm beyond the archived upper. The revised wall reduces the errors
to 0.525 and 0.613 mm. Check 6307 measures five stations
per side in that file’s stored frame. Keep the two historical sides
separate. The [trace](../../qualification/shape/deck_trace.omg) also
checks the drop, and the [connectivity test](../../qualification/shape/deck.omg)
traces both returns from the front to within 0.30 mm of the projected edge at Z = −27. Check 6311 still reports the old fixed |X| ≥ 75.85 mm target. Matching
the profile by removing the step fails the latter checks.

A continuous return and a matching silhouette can hide a pinched wall
below the ledge. [CHEEK_REVERSAL](../feature_checks.omg) probes the two
outermost X values of the finished shell at 13 sections from Z = −33
through −21, and at Y = 25…28.5 in 0.1 mm increments. Accumulate the
smallest half width so far on each side as Y increases. The largest rise
above this running minimum must be ≤ 0.10 mm. This local shape budget
allows small changes of slope. Inspect the adjacent arc, mirrored shoulder
and depressed key independently. Keep draft and blocked pull findings in
the tooling report.

To reproduce the failed trial start with [the prior shoulder routine](https://github.com/CathedralOS/Nostalgia/blob/a4c4daa7/tools/n64_cad_compile/controller/shoulders.omg).
Set the side and rear stations to (75.16, −33.20) and (71.90, −55.90)
in X,Z. Keep both tangent half widths equal to their rim values.
In the deck files set the landing X at 22 to 75.94 and knuckle X,Z at
21 and 22 to (75.66, −28.10) and (76.12, −24.06). Start the cavity
blend at 22. This passed both side silhouettes and return seams but left a
0.628 mm reversal. The initial correction measured 0.087 mm. The tangent returns below reduce this to 0.043 mm.

There is a second failure inside the corrected contour. Starting only
the cavity blend at 22 turns the pair of triangles between meridians
22 and 23, points 24 and 26, through about 96°. The loft stops before
the non-neighbor check. Starting that blend at 24 reduces the angle
to about 45° on the same cell. Use the shape report for opposing
walls, clearance and crossings after all cuts.

## Tangent returns

The grip used to meet the ledge with a sharp inward turn. A second sharp
turn at the knuckle produced an extra ridge across the grip. Meridians
23…57 in [section.omg](section.omg) now trim the adjoining spans at both
turns with Fabrica’s [tangent return](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/solid_kernel/sections/profile.omg).
The 1.42 and 3.50 mm setbacks scale by local speed and stop short of the
next feature. These are design lengths. The resulting blends have a
common tangent at each join, with varying curvature. Keep station 21 in
the web when sampling the outer loft. This costs 320 triangles across
the full upper. At meridians 20…22 there is too little space for a
second knee. Connect the landing directly to the retained tangent ring.

For a negative control, restore [the three former deck files](https://github.com/CathedralOS/Nostalgia/tree/bc91952e/tools/n64_cad_compile/controller/deck)
`guides.omg`, `loft.omg` and `section.omg`. The old shape passes the
cheek width test despite a local fold. Before openings or mating cuts,
[WING_RETURN](../feature_checks.omg) compares adjacent face normals
across every edge with either end at Z ≥ −45 mm, in every direction.
The 35° limit catches the fold and both sharp turns. At cheek edge
midpoints with |X| ≥ 73, Y ≥ 26 and −33 ≤ Z ≤ −21 mm, neither incident
face may point down. The old master peaks at 112.95° with 66 offending
cheek edges. The new one peaks at 33.61° over 14,428 edges, with no
downward faces on 370 cheek edges. Keep the finished wall and pull
tests too. This angle budget depends on the sampling pitch.

To compare section shape, take the highest Y on the upper at each
|X| = 48…67 mm in 0.5 mm steps. Use the mean of mirrored heights, at
the archive’s stored coordinates. On each section, step Z from −14
to 0 by 0.25 mm. At each station compare the angles of two consecutive
0.5 mm chords in the Y,Z plane, taking positive turn as recovery at
the foot of the ledge. Keep the largest recovery on each section.

| Upper | Median of 39 peaks | Largest turn |
| --- | ---: | ---: |
| Archived | 20.93° | 26.83° |
| Earlier master | 55.46° | 64.12° |
| Revised master | 22.98° | 31.10° |

For an independent transverse test use the integer grid |X| = 47…77,
Z = 0…36 mm with both flanks present on all three surfaces. Across
923 sites, RMS of mirrored Y residuals falls from 0.989 to 0.982 mm.
Subtracting the mean of each Z row gives 0.370 and 0.362 mm. The worst
centered error remains about 3.5 mm near the steep arch at (47, 1).
The separate finished-section turn errors in 6115 fall from 33.16 to
20.85° on the left but rise from 24.32 to 30.06° on the right.

At Z = −27 mm the finished seam reaches |X| = 75.618 mm, about 0.235 mm
inside the finished rim. The archived upper sides here are at 75.350
and 75.278 mm. The fixed targets in 6310 and 6311 remain failed.
Check 6316 measures the connected face, and 6317 the seam, against
the same finished rim with separate 0.45 and 0.30 mm design budgets.
The archived silhouette comparisons in 6105 probe the maximum Z of
the grip tips and do not measure the front ledge.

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

### Transverse rise through the outer wings

An almost unchanged outline hid a narrow, rounded crown. At Z = 8 mm
the outer flank fell 2.322 mm from |X| = 65 to 74. The archived mean
was 1.468 mm. At Z = 22 the opposite flank fell 1.932 mm toward
|X| = 56, compared with 1.101 mm. The prior rise checks and all
ten wing tip checks passed on that shell.

[WING_CROWN](../feature_checks.omg) uses the same 0.75 mm rise budget
as [the grip survey](#grip-depth-and-taper). At each even Z from 4 to 24
use the highest upper intersection at |X| = 65 as a local datum.
Subtract its height from both flank heights, on both hands. Compare the
44 signed rises separately to the mirrored means from `ee3d767e`
rounded to 0.01 mm. Revision `9d7b774b` fails the new check at the two
stations above. Keep registration and seating independent of this fit.

[The revised meridians](guides.omg) raise the inner and outer knuckles
on the cover and cavity. Adjust the cubic end slopes through the palm.
[The exterior strips](loft.omg) take three intermediate samples of the
same curve on each of meridians 29 through 55. Terminate each narrow
strip at a shared coarse vertex. Use [the smaller turn](https://github.com/CathedralOS/Fabrica/tree/main/source/geometry/solid_kernel/sections)
only on this free web and its join to the knuckle. The landing, split
and control positions retain their original construction. A trial using
just raised knuckles narrowed the displacement errors but raised
the transverse slope error from 4.08° to 4.90° on the outer half.

| Measured against the stored shell | Previous | Revised |
| --- | ---: | ---: |
| RMS rise, even Z, both flanks, mm | 0.495 | 0.142 |
| RMS rise, odd Z from 5 to 23, mm | 0.499 | 0.142 |
| RMS width, 1.5 mm below crest, mm | 2.130 | 0.369 |
| RMS slope, inner half, degrees | 3.82 | 3.87 |
| RMS slope, outer half, degrees | 4.08 | 2.24 |
| Peak turn, inner half, degrees | 35.87 | 31.21 |
| Peak turn, outer half, degrees | 21.53 | 21.94 |

Use unrounded values from both sides for the table. At each integer
Z from 3 through 31 isolate the side grip at |X| > 36 mm. Take the
distance between the two outermost crossings 1.50 mm below the
highest point of each section. Average the widths across the two
grips before comparing to the archive.

For independent slope measurements, average the highest left and
right Y values at each common |X|. Step in 0.50 mm increments with
Z starting at 3.25 and ending at 30.75. Take |X| from 50.25 through
75.75, retaining points strictly over 2 mm inside the mean archived
wing limits. This gives 1,167 points below |X| = 64 and 1,321 above.
Use the angle of a centered 2 mm chord for slope. For the peak turn use the
absolute change between adjacent 1 mm chord angles on the finished model. The inner
slope error rose slightly and the 31° turn near (51.75, 10.75)
still exceeds the 21° archived peak. These are uncalibrated section
comparisons. A better height fit can hide a local ridge.

Also retain the sign of the turn as |X| increases. A positive turn
on this convex crown indicates a dip. Across the 2,488 samples the
count over +5° fell from 90 to 71. The archive has none. The largest
remaining positive turn is 12.35° at |X| = 60.75 and Z = 30.25,
where the middle sample is 0.11 mm below the 2 mm chord. Check the
actual sections alongside the shaded images.

The upper gained 324 triangles (30,164 to 30,488) and 178 welded
vertices in the installed export with exposure (24,521 to 24,699).
A separate direct export without exposure gained 134 vertices
(25,018 to 25,152). Solid volume increased by 257.62 mm³,
about 0.27 g at 1.04 g/cm³. Take the highest Y hit at integer |X|
from 56 through 74 and integer Z from 4 through 24 on both grips.
From that face, cast along its inward geometric normal to the first
exit. The smallest of these 798 distances went from 2.135 to 2.145 mm.
One path through a fastener support still measures 12.39 mm.
Check sink and cooling at the support. This sampling cannot establish
a global wall bound or clean pull.

Check the [installed cap and shared cameras](../../../n64_mechanics/README.md#check-camera-sensitivity-independently)
alongside these sections. The near-frontal camera is particularly
sensitive to lens depth. Keep the grip lengths tied to the physical
survey. Neither grip tips nor photographs determine the web heights.

### Transverse camber between the knuckles

[The wing survey](#transverse-rise-through-the-outer-wings) and two flank
heights do not rule out a trough across the crown. On
[K5](https://github.com/CathedralOS/Nostalgia/tree/a67e9f2f), neighbouring
meridians reach the correct heights to within 0.26 mm at both flanks,
yet their slopes turn upward through 12.35° across a 2 mm span.
The fit must constrain the crown between the two flanks.

A family of circular sections uses seven scalar coefficients.
At each even Z = 2, 4, …, 32 mm, section the archived upper in
its stored frame. Isolate each wing at |X| > 36 mm and average
the left and right limits. At |X| = 54 to 76 mm in 0.25 mm steps,
retain only stations strictly more than 2.5 mm inside those
limits. Average both upper Y hits and fit a circle by minimizing
the squared vertical residuals at each Z. Fit the center X and radius
as linear functions of Z and the highest Y as a quadratic. Round
the coefficients and subtract 0.30 mm in Y to keep the existing
landings. The mean departure of K5 from the unshifted arc at
those 1,307 points is −0.324 mm.

```text
X₀ = 62.16 + 0.095 Z
Y₀ = 30.15 − 0.16 Z − 0.0052 Z²
R  = 44.2 − 0.605 Z
Y  = Y₀ − R + √(R² − (|X| − X₀)²)
```

Before the Y shift, RMS error is 0.0354 mm over the even sections
and 0.0345 mm over 1,232 additional sites on odd Z = 3, 5, …, 31.
These compare the ideal arc with the mean of the two archived
wings. At |X| = 65 the archived left and right heights differ by
3.42–3.65 mm across odd Z = 3…23. Even after subtracting that
local datum the two flank rises on each side differ from their
mean by 0.201 mm RMS. The stored triangles cannot establish
physical accuracy at the scale of the arc residuals.

[The meridian builder](section.omg) evaluates the arc only within
the free wing, blending in the original guide with cubic ramps at
the lip, the end of the grip and the tangency with the bevel.
The calculated surface does not change the key centers, split seam
or underbody.

[The camber test](../feature_checks.omg) holds out the odd Z
rows 3…23 from the rise tests. At integer |X| = 55…75 mm on
each side separately, take the top hit on the finished upper.
Use each interior point to test a 2 mm transverse chord. A
convex circular crown has no sag below this chord. Allow 0.05 mm
for faceting, corresponding to a symmetric reversal of about
5.7°. Missing rays fail. On 418 chords the worst sag in the archive
is 0.010 mm. The old shell fails at X = −60 and Z = 23 with
0.068 mm. The new shell has 0.010 mm maximum sag.

The surface still turns too sharply on the inside edge of each
grip. Keep the tangent directions at both ends of that return and
shorten the cubic control arms where the return crosses the
knuckle obliquely. [The loft](loft.omg) samples the new curve at
one and two thirds on meridians 29 through 55, keeping the
midpoint elsewhere. A trial with extra samples but unchanged
control arms retained a 39° turn. Moving the knuckle guide in plan changed
stock and did little to reduce the peak. Retain the guide.

Use the [previous rise, slope and width probes](#transverse-rise-through-the-outer-wings)
again and add longitudinal slopes and turns at the same coordinates.
Take the latter on chords along Z. A positive transverse turn is a
dip on the crown. Report the most negative turn too.

| Upper grip measurement | K5 | Circular sweep |
| --- | ---: | ---: |
| RMS flank rise, even / odd Z, mm | 0.142 / 0.142 | 0.034 / 0.031 |
| RMS width, 1.50 mm below crest, mm | 0.369 | 0.283 |
| RMS transverse slope, inner / outer, degrees | 3.87 / 2.24 | 1.40 / 1.47 |
| RMS longitudinal slope, degrees | 1.41 | 0.82 |
| Peak positive transverse turn, degrees | 12.35 | 3.23 |
| Peak negative transverse turn, degrees | −31.21 | −31.69 |
| Peak absolute longitudinal turn, degrees | 14.54 | 8.91 |

Repeat the 1 mm chord turns on an independently shifted grid.
Step by 0.25 mm at Z = 3.125…30.875 and |X| = 50.125…75.875 with
the same 2 mm margin from the archived sides. On these 9,940
sites the number of positive transverse turns over 3° falls from
643 to 0. Peak negative turn changes from −31.92° to −32.75°.
The archive peaks at −19.75°. Inspect the inner edge and section
radii before tooling. These are measurements of faceted geometry.

The installed upper grows by 110 triangles and 44 welded vertices,
to 30,598 triangles and 24,743 welded vertices. Volume increases
by 16.40 mm³, about 0.017 g at 1.04 g/cm³. Repeat the 798
normal exit probes above. The minimum is 2.166 mm and a path
through the screw support measures 12.55 mm. For a wider check,
start at |X| = 49.375, Z = 0.375 and advance by 1 mm up to
78.375 and 37.375 respectively, keeping sites strictly more than
1.50 mm inside the archived mean limits. The shortest of those
1,728 exits falls from 2.127 to 2.108 mm near |X| = 54.375
and Z = 10.375.

The lower STEP and STL are unchanged. Rebake both assets because
each half blocks light reaching the other. Projected blocked area
on the upper remains 309.74 mm². One extra submicron-altitude
triangle at the right screw support raises the count in the
faceted STEP from 272 to 273. Its extra vertex lies within 3 nm
of the former edge. The minimum altitude remains about 8 nm.
Check import tolerances and inspect the cut faces before any CAM
use.

Retain the [raw registration checks](../../qualification/shape/metrology.omg).
In the X = ±56 mm sections the two archived targets at Z = 2 mm
are Y = 31.135 and 28.128 mm. A mirrored profile cannot satisfy
both 0.45 mm budgets. The fitted Y rises from 29.095 to 29.274.
Across Z = −14…2 mm the left RMS improves from 2.245 to 2.210 mm,
while the right goes from 0.752 to 0.797 mm. Both still fail.
RMS against their mean drops from 0.835 to 0.810 mm. The
area-sampled blocked-pull count on the upper also rises from
6 to 7 out of 85 even with the same blocked area across all faces.

### Longitudinal roll at the wing tips

A plan view can conceal a flat spot in the last 16 mm. At |X| = 62 the
former upper grip dipped below the chord through Z = 26 and 40 mm by
0.14 mm. The archived upper bows 0.50 mm above that chord. A higher
knuckle alone left the original tangent ring protruding near the rim.
The [upper cage](../upper_cage.omg) moves its three end guides on each
wing by −0.85 mm in Y and −0.40 mm in Z. Keep the common split guides.
[The web](section.omg) carries a fuller crown along the outer side.
At the tip the exterior roll has constant vertical speed. Initially
the plan speed decreased linearly from 1.4 to 0.6 chord lengths per
unit parameter. The [subsequent refinement](#following-the-roll-past-the-parting-line)
changes the release and adds a station near the tangent ring.

`WING_TIPS_OK` measures each side separately. Use the same archived
upper and mirror averages as the grip depth survey. The drop is
Y(26) − Y(42). The bow is Y(34) − (3 Y(26) + 4 Y(40)) / 7.
Keep the 0.75 mm drop budget. Require bow within 0.15 mm so even the
shallowest nominal section must stay convex at this scale. These are
shape budgets subject to confirmation on real parts.

| Absolute X, mm | Archive drop | Prior drop | Revised drop | Archive bow | Prior bow | Revised bow |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 62 | 11.14 | 9.97 | 11.58 | 0.50 | −0.14 | 0.44 |
| 64 | 8.95 | 7.77 | 9.18 | 0.34 | −0.06 | 0.36 |
| 66 | 8.60 | 7.49 | 8.80 | 0.27 | 0.05 | 0.31 |
| 68 | 8.43 | 7.33 | 8.71 | 0.28 | 0.11 | 0.33 |
| 70 | 9.15 | 7.47 | 8.80 | 0.35 | 0.11 | 0.42 |

For a denser comparison sample every integer |X| from 62 to 70 and
every integer Z from 26 to 42. Compare arctangents of successive
1 mm chord slopes. At even X the RMS angular error fell from 5.00°
to 1.72°. At odd X, outside the acceptance probes, it fell from 5.15°
to 1.68°. Removing one mean vertical discrepancy per set gives RMS
height errors of 0.105 and 0.081 mm. The uncorrected Y offsets are
−0.545 and −0.522 mm. Additional loft samples alone left the flat spot.

Keep the raw plan and tool findings. Upper left 6102 worsened from
0.222 to 0.233 mm and lower left 6105 from 10.69° to 10.92°. The
other three failing turns persist. Projected blocked area rose by
0.82 mm² above and 2.30 mm² below. Neither part is tool-qualified.
The two shells together lose 34 triangles and 96 welded vertices in
this change. Check tip *positions* separately in the reference views.
This correction changes curvature and leaves controller reach nearly
unchanged.

### Lower palm sections in the first depth fit

A transverse rise and a plan silhouette can both pass when the underside
rolls the wrong way. Keep the common rim and the upper controls unchanged.
The [lower cage](../lower_cage.omg) moves the palm outward in depth near
the front screws and eases its underside upward at the rounded ends.
Rebuild both halves. The shared subdivision also affects the upper
tangent before the cut.

[PALM_ROLL](../feature_checks.omg) checks both sides at the following
absolute X positions in millimetres. Use the lowest Y crossing at fixed
X and Z. For each span take the final height minus the starting height.
The targets average the two sides of the archived lower at `ee3d767e`
in its stored frame. Each side of the finished part must stay within
the same 0.75 mm rise budget as the transverse grip checks.

| Absolute X | Z span | Archive | Before | Revised |
| ---: | ---: | ---: | ---: | ---: |
| 62 | 10–28 | 3.49 | 0.38 | 2.87 |
| 66 | 10–28 | 2.95 | −0.89 | 2.63 |
| 70 | 10–28 | 2.75 | −1.34 | 2.31 |
| 62 | 28–40 | 7.21 | 6.10 | 7.46 |
| 66 | 28–40 | 5.81 | 4.44 | 5.90 |
| 70 | 28–40 | 5.91 | 4.28 | 5.65 |

For an independent check use odd X from 59 to 71 and integer Z from
0 to 15 and 26 to 41. Average the two lower Y values before taking
differences. Keep only sites with both grips present on both models.
On these 221 sites the RMS error in rise from Z = 28 falls from
3.04 to 0.38 mm. Over the 207 adjacent pairs, RMS error in the angle
of a 1 mm chord falls from 9.53° to 2.30°.

Measure depth separately on each integer Z section. Use the average
of the highest Y in the outermost 0.8 mm on both edges of a grip,
minus its lowest Y. This cancels any constant offset between scans.
Average the left and right values. The previous grip was 5.55 mm
shallower at Z = 0 and 1.13 mm deeper at Z = 42. RMS depth error
falls from 3.294 to 0.175 mm at Z = 0…30 and from 0.838 to 0.154 mm
at Z = 31…42. The width still differs by 0.65 mm at Z = 15.

Run [the installed support check](../../../n64_mechanics/view/pak_support.omg)
with `n64_inspect pak`. A counterbore can interrupt the smooth contact
area. Each grip must carry a support point at least 1.0 mm outside
the fastener recess in plan. The trial contacts are 2.19 mm outside.
The nearest counterbore lip is only about 0.009 mm above the nominal
desk. Manufacturing variation and loaded contact area need a real
support test. See the [rest pose](../../../../consoles/n64/hardware/enclosure/controller/README.md#bench-placement)
and the [held-out cameras](../../../n64_mechanics/README.md).

## Center palm beneath the crown

The center grip has to rise toward the tip and broaden toward the screw.
The old longitudinal rise check on the **upper** and the two lower
transverse pairs near the fastener both passed on `fb595ade`. Meanwhile
the underside from Z = 51 to 71 mm rose 3.388 mm on its axis. On the
[historical lower](../../qualification/shape/metrology.omg) it rose
5.250 mm. At Z = 57 mm the underside rose 3.628 mm from the center
to |X| = 7, compared with 2.583 mm on the archive. The stem was too
pointed in cross section and too flat along its length.

Take the **lowest** Y on the finished lower at each X,Z in millimetres.
Use the raw `ee3d767e` lower frame independently. The two archival halves
do not share a verified assembled Y datum. Subtract the starting height
of each chord before comparing and average left and right reference
values. [CENTER_PALM](../feature_checks.omg) retains the 0.75 mm rise
budget from the other grips. Check both sides of the new lower
individually. This gives 16 transverse chords from X = 0, four
longitudinal chords at X = ±3, and one central chord. The screw
axis is at Z = 44.6 mm, clear of these chords.

| Z, mm | Target rise to ±5 | Target rise to ±7 |
| ---: | ---: | ---: |
| 51 | 0.982 | 2.187 |
| 57 | 1.132 | 2.583 |
| 63 | 1.351 | 3.134 |
| 69 | 1.803 | 4.462 |

For X = ±3 the targets are 1.643 mm from Z = 51 to 61 and 4.020 mm
from 61 to 71. The central chord uses 5.250 mm from 51 to 71.
To reproduce the negative control, keep the new probes and substitute
only the [lower cage](../lower_cage.omg) from `fb595ade`. The command
`n64_cad_compile controller` reports `CENTER_PALM_FAILED` while
`GRIP_PROFILES_OK` and `PALM_ROLL_OK` still hold.

The revised floor starts lower around Z = 48 and turns upward sooner.
The flanking guides broaden the low part of each section, and the end
guides return toward the common rim. The fastener, rim and upper cage
are unchanged. Regenerate **both** assets. Subdivision across the rim
can move the upper as well.

To sample between the acceptance chords, average mirrored lower
heights in each model before differencing. Take integer stations only.
For transverse runs use the rise from X = 0 to |X| = 1…8 and leave
out the 8 tested absolute X,Z pairs. Above Z = 68 stop at |X| = 7
near the steep outer wall. Skip the screw region Z = 41…49. For
longitudinal runs use |X| = 0…4. The angle uses the arctangent of the
rise over each 1 mm interval. These grids use additional sections of
the same uncalibrated mesh.

| RMS difference from archive | Samples | Prior | Revised |
| --- | ---: | ---: | ---: |
| Transverse rise, Z 24…40, mm | 136 | 0.303 | 0.167 |
| Transverse rise, Z 50…71, mm | 165 | 0.670 | 0.260 |
| Rise from Z 51 to each Z 52…70, mm | 95 | 0.981 | 0.064 |
| Angle of chords between Z 50 and 71, degrees | 105 | 5.754 | 2.640 |

The central rise reaches 5.225 mm. Maximum transverse error on the
extra sections falls from 1.17 mm at X = ±7, Z = 60 to 1.09 mm on the
steeper flank at X = ±7, Z = 71. The archived heights there differ by
0.62 mm left to right. The revised lower misses the average rise on
this chord by −1.090 mm. A trial narrowing the sidewall more closely
matched that chord but increased the lower tip outline error to
0.684 mm, beyond the 0.65 mm budget.

Of the 506 checks in `qualify`, the same 26 fail. The raw center outline
RMS (6102) moves from 0.231 to 0.239 mm on the upper and from 0.280 to
0.279 on the lower. The 6105 center turns remain above 8° at 8.48°
and 10.92°. Lower blocked pull witnesses (5104) fall from six to three.
The pair gains 66 welded vertices and 62 triangles. The bench support
pose remains 0.222 rad with 11.282 mm lift and the palm contacts lie
1.797 mm beyond the screw recesses on the installed assembly.

The archive lacks dimensional traceability.
Keep the existing 1 mm silhouette checks, the draft warnings and the
separate tooling and support reviews.

## Center grip crown

The plan outline and the axial slope both passed while the upper grip was
too flat across the palm. At Z = 29 mm the two surfaces differed in drop
at |X| = 12 mm by 0.090 mm. At Z = 61 mm the old shoulder was 0.785 mm
too narrow on each side 1 mm below the center. A width check at a
single depth would miss one of these errors.

Use the archived upper alone in its stored millimetre frame. Intersect
the outer surface at each X and Z, keeping the largest Y. Measure
`sag = Y(0) − (Y(x) + Y(−x)) / 2` on each section. This cancels constant
offset and linear tilt across X. For the fit use even Z from 24 to 68
and even X from 2 up to 12 for Z ≤ 46, 10 through Z = 54, 8 through
Z = 62, then 6. Fitting `sag = X² / (2R)` to these 117 samples gives
`R = sum(X⁴) / (2 sum(X² sag))`, approximately 349 mm. The design uses a
350 mm circular section and blends into the survey at Z = 22.5…28.5.
The axis continues the survey. Its difference from the archive along
Z = 26…72 is well described by a tilt of −0.0134 mm/mm and an offset
of 0.480 mm at Z = 49, with 0.041 mm RMS remaining. This is insufficient
evidence to change the centerline slope in the board frame.

The grip rolls into a straight return at a nominal depth of 1.58 mm.
The return widens 0.085 mm per mm of vertical drop along the crest
normal. Ease into the existing tip section to clear the cavity.
Compare widths by subtracting the local archive tilt
`X (Y(4) − Y(−4)) / 8` from each Y. At 1 and 1.5 mm below Y(0), average
the magnitudes of the outer X intersections on the two sides.
[Production checks](../feature_checks.omg) use eight odd Z stations
outside the radius fit. Each side of the finished shell must match
the nominal drop within 0.045 mm and both half-widths within 0.35 mm.
These are shape regression budgets. The archive has no calibrated
uncertainty and does not establish a tooling tolerance.

Across 45 integer Z sections from 26 to 70, the half-width errors
against the stored archive changed as follows in the isolated grip study.
The 0.25 mm cut is sensitive to rounding near the top. It cannot
determine a radius by itself.

| Depths below the centerline (mm) | Prior RMS (mm) | Revised RMS (mm) |
| --- | ---: | ---: |
| 0.25 | 2.046 | 0.286 |
| 0.5, 0.75, 1 | 0.465 | 0.130 |
| 1.5, 2 | 0.443 | 0.132 |
| 3, 4, 5 | 0.212 | 0.173 |
| 6, 7 | 0.107 | 0.107 |

## Grip tooling and stock

The outer seam is thicker than the nominal 1.80 mm skin. On a nearly
vertical flank, ending the 2.68 mm reinforcement after a short runout
formed a ledge behind the opening. In the upper grip at Z = 36 mm the
old inside half-width was 15.30 mm at Y = 27.5 and 15.97 at Y = 30.
The core needed to pull through a smaller opening. The corresponding
error in the lower grip was visible only by probing in the opposite
direction.

[Form](form.omg) now selects the three grip regions for the tapered
cavity in [Fabrica](https://github.com/CathedralOS/Fabrica/blob/main/source/platform/headless/solid/parting.omg).
The tip, parting and control datums stay fixed. Blend into the center
stem across Z = 10…22, ending the selection at |X| = 31. Blend into
the side grips across Z = −10…3 and |X| = 39…49. With full weight the
nominal offset increases 0.05 mm for every mm of draw from the inner
lip through 6.5 mm, followed by a 9.5 mm runout. The inside of the stem
keeps its taper through the shoulder return and around the end.

At Z = 6 the lower wing turns into the palm about 10 mm below the
joint. A 5 mm runout left a reverse ledge near X = 52, Y = 10…14.
Only the tall roots need the full length of that return. Blend from
full length at Z ≤ 15 to the shorter tip selection at Z ≥ 31. At the
tips and center grip weight the taper fully through 5.5 mm on either
side of the parting surface, then reduce its weight over 5 mm.

[Finished-solid checks](../feature_checks.omg) use the midpoint of the
mating surfaces at (|X|, Z) of (17, 36) and (12, 60), then subtract
the overlap to find the inner lip plane. From X = 0 cast to each side
at six depths, 1 through 6 mm from the lip into each half. The first
entry and exit must span at least the nominal skin in that direction.
Require the opening to narrow by at least tan(1°) mm per mm into the
cavity at those sections. Both sides must pass. The earlier part met
the grip and parting checks but fails `GRIP_CORE`. At Z = 36 the
upper half-width increased by 0.339 mm between depths 3 and 4 mm.
With the revised core the smallest one-step narrowing across
all eight sets of rays was 0.057 mm.

The isolated change increased the volume of the two STL shells from
105,751 to 108,918 mm³. This adds 3.29 g at an assumed solid ABS density
of 1.04 g/cm³. Sum `dot(a, cross(b, c)) / 6` over all oriented STL triangles
(a, b, c) on each shell. The visible contour stayed fixed in an
independent comparison. Decode the original and revised FCAD files,
intersect with integer Z planes from −10 to 76, then take exterior
Y at integer X from −80 to 80. The same 5,701 upper and 6,022 lower
hits agreed with section endpoints rounded to 0.001 mm.

The choice also reflects a local comparison of pull obstructions.
Take each finished STL triangle whose centroid falls in a grip
(|X| ≥ 45 and Z ≥ 0, or |X| < 24.5 and Z ≥ 28). From the centroid cast
in the Y direction facing out of that surface. Skip surfaces parallel
to the axis. Where the ray meets material ahead, accumulate the triangle
area and its projection onto XZ. These are sampled sums over both shells.
Projections may overlap. Values here apply to the isolated grip revision.

| Return | Added ABS (g) | Blocked (mm²) | Projected (mm²) |
| --- | ---: | ---: | ---: |
| Previous core | 0 | 3,348 | 647 |
| 5.5 mm reach and 5 mm runout | 3.08 | 1,163 | 105 |
| 6.5 mm reach and 9.5 mm runout throughout | 4.36 | 879 | 47 |
| Long return at wing roots | 3.29 | 904 | 47 |

The original area-stratified screen (5104) found zero blocked rays
among 81 lower-shell samples for this revision. In the same geometry,
1,040 lower-grip face centroids were blocked. The stepped return,
grip roots and portions of the lower wings still need attention.
Inspect the complete pull report, local wall thickness, mass and
shrinkage before tool design.

### Tall wing return behind the controls

The rear part of each outer wing had a reverse taper on the cavity face.
The reinforced seam dropped back to the nominal skin over a nearly upright
wall. At Z = −37 mm the upper core widened by 0.26 mm in a 0.50 mm step
away from its mouth. The lower widened by 0.15 mm. Keep the archive-based
exterior and change the runout of the reinforcement inside the shell.

[Form](form.omg) blends the side-grip taper into the wing over |X| = 64…70 mm.
The shoulder turns in sooner than the handle. Give it a 4 mm reach and
7.5 mm runout, with a slope of 0.13 on the steep upper wall and 0.05
below. Ease back to the handle profile over Z = −23…−8 mm. Cut the blend
weight by a third below the rolled deck land. Carrying the full bead
through that turn folded an offset face on the trial part.

[WING_CORE](../feature_checks.omg) tests each finished core at integer
Z = −42…−34 mm. Starting outside at X = ±85 mm, cast inwards every
0.5 mm from Y = 23.5 to 26.5 on top and 20.5 to 17.5 below. Require
all 252 first wall spans to contain the 1.8 mm nominal skin in this
direction. The exit into the cavity must retreat by at least tan(1°)
per millimetre away from the lip. The prior part passed `GRIP_CORE`
and failed this independent check. These sections leave the lap and
the curved ends of the return to the full draw survey.

Run [qualification](../../qualification/README.md) on each version.
The `shadow-*.json` areas are projected sums over opposing triangle
pairs, including overlaps. Independent shadows can cover the same point.

| Shell | Prior mm² | Revised mm² | Prior blocked centroids | Revised blocked centroids |
| --- | ---: | ---: | ---: | ---: |
| Upper | 168.962 | 111.084 | 2,748 | 2,532 |
| Lower | 155.423 | 109.142 | 3,370 | 3,214 |

Both shells gain 717 mm³ in total, about 0.75 g at 1.04 g/cm³. Keeping
the full grip length under the shoulder cost 0.98 g for a similar area.
The sampled lower PCB edge clearance bound fell from 1.095 to 1.055 mm.
The fraction below one degree rose from 15.13 to 15.23% on top and from
18.39 to 18.46% below. Sampled pull blocks changed from 7 to 4 above
and 3 to 4 below. The stratified wall samples also move. The new lower
ABS witness at X = −5.70, Z = 74.00 mm reads 1.158 mm and both witness
triangles are unchanged in the prior STL. All 506 check outcomes remain
unchanged. The brow, shoulder interface, arches and raised rear marking
still obstruct straight pull. Resolve or tool these features separately.

### Inside the brow above the cable

At X = 4 mm the inside of the old upper wall moved from Z = −74.043 to
−74.648 mm between Y = 20.5 and 23.5. The narrow mouth trapped the core
by 0.605 mm. The reinforcement ran out while the outside was nearly
vertical. Continue the taper through the tangent ring with a 5.75 mm
reach, 4 mm runout and 0.02 slope at 90% weight. Blend it in above
Y = 19.5 and out before the shoulder pivots. The same two cavity points
now read −74.007 and −73.779 mm. A shorter 4 mm reach left another
reversal just above Y = 23.

[BROW_CORE](../feature_checks.omg) casts inward along +Z from Z = −85
at integer X from −26 to 26. Sample Y = 20…25 every 0.5 mm. For |X| < 4
start at Y = 21.5 above the 3.8 mm radius cable bore. Use the same wall
span and one-degree draft limits as `WING_CORE`. All 53 columns had
reverse draft on the earlier part. All 562 rays pass on the revised one.
Verify the separate seated, axial and lift checks on the grommet.

On the isolated change, both upper first-hit profiles agreed to 0.001 mm
at 10,152 hits using the same rays over X = −39…39 in 1 mm steps and
Y = 10…35 in 0.125 mm steps. The lower STL stayed byte-identical. The
upper gained 288.2 mm³ (0.30 g at 1.04 g/cm³) and 32 welded vertices.
Its triangle count stayed at 31,734. The base wall bound changed from
1.779 to 1.800 mm. The projected pair sum dropped from 111.084 to
71.154 mm², the blocked centroid count from 2,532 to 2,210. The same
26 checks still fail. See the [side-action study](../README.md#side-action-study)
before drawing conclusions about the remaining undercuts.

## Shape the two front arches

The vertical lean checks can pass on a displaced wall. In the drawing
frame, the old cover stood proud near |X| = 30 and fell short near
|X| = 44. Changing just the roll on the cover left much of the fault.
At |X| ≈ 30 the common tangent row is above Y = 31. The lower part of
the arch comes from the shared master before the top is replaced.

Use the [historical upper](../README.md#face-and-grip-reference)
from `ee3d767e` in stored millimetres. For a pair (X,Y) take the
outermost +Z hit at (−X,Y) and (+X,Y). Average the two hits to set a
symmetric nominal depth. Keep the individual hits for review. Do not
align this survey by the button holes or move the archive in Y.

1. Fit a line in X at each height. On the inclusive 0.5 mm grid
   X = 33–41 and Y = 27–35, least squares on the 289 paired means
   gives Z = −1.57288 − 0.18261 (Y−31) − m (X−37), with
   m = 0.13911 + 0.00110 (Y−31). The small change in slope matters.
   An exactly planar trial let the precision pass remove supporting
   stations. Long diagonals crossed the wall under grazing light.
2. Take the tangent point at X = 33 on each line. For the arc toward
   the center grip, use X = 24–29 and Y = 28–36 at the same step.
   Let d be the displacement in X,Z from the tangent point to the
   measured pair, and n the unit vector along (m,1). A circle with
   center along n has radius (d·d)/(2 d·n). A linear fit in Y to the
   187 radii gives R = 12.603 + 0.06669 (Y−32) mm.
3. [survey.arch](survey.omg) projects the line along Z and the curved
   return radially. [tips.align_bends](tips.omg) registers the four
   upper side rows before forming the cavity. The influence ramps
   from zero at Y = 24.5 to full at Y = 27. Preserve the shared rim.
   [section.handle](section.omg) uses the same survey for the end
   of the fillet and its landing. Carry the roll over four chords near
   the center grip before reaching the five-chord grip section.
   A direct three-to-five transition gave a 45° turn on a trial.
4. Rebuild both shells and check [the anonymous STL](../../review/README.md#front-arch).
   Recheck parting, stock, openings and closure. Compare reflection
   stripes across both arches and inspect the exported triangles.
   The wing entrance still concentrates a highlight at the knuckle.

The table compares the upper exported at `16b6e436` to the fitted
arch in this study. The wide survey covers all 629 paired means at
|X| = 28–46, Y = 27–35 on the same grid. The last row compares each
side directly with its own historical hit. All results are in mm.

| Measurement | Previous | Fitted |
| --- | ---: | ---: |
| 6318 peak depth error | 0.852 | 0.175 |
| 6319 peak chord rise error | 0.187 | 0.134 |
| Wide survey RMS | 0.433 | 0.117 |
| Wide survey peak | 0.933 | 0.582 |
| Individual side RMS | 0.554 | 0.366 |

The wide peak is at |X| = 29, Y = 27, where the wall returns to the
parting profile. The two historical sides impose a 0.346 mm RMS floor
on a symmetric surface. The largest individual errors still reach
1.069 mm on the left and 1.044 mm on the right. These are projected
depth errors on a processed archive. Obtain independent sections before
making claims about physical fit. The gauge positions overlap the fit
region and serve as regression checks.

The upper and lower FCAD counts stay at 31,662 and 22,158 triangles.
The 17 parting samples, 35° edge limit and pre-existing form limits
remain in force. The draw problem remains open. In this comparison the
upper blocked centroid count increased from 2,060 to 2,073 even as the
other blocked pull count fell from five to four. Keep both reports.

## Follow the turn into each wing

The straight arch check ends at |X| = 46. Its last chord can pass
while the neighbouring wall curves back on itself. The upper tangent
at |X| = 46.821, Y = 24.232 stood at Z = 1.813. Its radial distance
from the centre of the 5.5 mm rim fillet was 4.97 mm. The next
station at |X| = 44.798, Y = 25.720 lay 5.72 mm from the same centre.
This reversal carried through the bevel and caught a sharp highlight.

Use +Z hits on both sides of the upper from `ee3d767e` in the
[registered drawing frame](registration.md#establish-two-frames).
At the first station the right and left hits are −0.218 and 0.092 mm.
At the second they are −1.604 and −1.731 mm. Project the paired
mean at each X onto the radius from (42.663, 4.527) in X,Z.
Subtract 5.5 mm and divide by the height above the shared rim at
Y = 20.588 and 20.015 respectively. This gives radial slopes of
0.190 and 0.185. Repeating at the same coordinates in the unregistered
file gives 0.074 and 0.072. Keep the old chord tests in that frame.
The radial slopes depend on registration and the assumed rim.

- [Survey](survey.omg) extends the fillet upward from the land.
  Use 0.073 from the initial land fit. A 0.185 trial inverted an
  offset facet before the cavity was cut. Moving the upper tangent controls
  alone made a 46.05° turn on the exposed wing. Neither trial
  satisfies the original mechanical checks.
- [Common rows](tips.omg) keep X fixed across the fillet and follow
  the flank normal on the adjacent straight. Ease in above the 0.70 mm
  lap over 2.50 mm. Bisect the same angular spans up to row one,
  sharing row zero with the deck loft. Form the cavity afterwards.
- [The outer loft](loft.omg) carries the web and bevel subdivision
  through meridian 57, the last wing section before the straight
  arch. The two final roll chords also use the smoother diagonal.
  Refining sampling alone left the tilt error at the witness above 17°.

### Check the released upper

Use the 900 × 600 arch pose in [the workbench review](../../../../apps/workbench/nus001/view_check.omg).
Take its pixel rays before distortion, with the controller at an X
rotation of 0.155539 rad and lift 16.368 mm. Undo this pose to get
assembly coordinates. Reflect each ray in X for the other side.
Transform the archived upper by the fixed mechanical registration
with 4.8 mm subtracted from Y. Keep the candidate FCAD in assembly
coordinates. For each ray use Fabrica's `ring.patch` with radius
1.10 mm and 12 points, then `ring.deviation`. Compare the outermost
crossings, fitted normals and signed centre sag. Positive offset
means the new hit is closer to the eye.

Take X = 125…341 and Y = 231…339, every 9 pixels. The same 590
of 650 rings are complete on both candidates. Exclude the 60
incomplete rings from both summaries. The arch data informed
the design, so this is a regression study on a reduced donor mesh.

| Paired views | Previous | Revised |
| --- | ---: | ---: |
| RMS offset along the ray, mm | 0.695 | 0.586 |
| Peak absolute offset, mm | 1.714 | 1.014 |
| RMS tilt error | 10.139° | 6.887° |
| Peak tilt error | 26.966° | 22.612° |
| RMS sag error, mm | 0.114 | 0.092 |
| Opposite vertical slope sign, out of 533 with absolute reference slope above 0.1 | 42 | 4 |

At (215,294) the left and mirrored tilt errors drop from 18.412°
and 21.232° to 9.420° and 7.579°. Offsets remain +0.936 and +0.743 mm.
The left 2.25 mm ring gets worse, 7.734° to 8.728°. Of the 590
complete 1.10 mm rings, 38 get more than 1° worse. The largest
increase is 1.625° to 11.797° at (215,321). Inspect the wider
blend and the far end of the arch with grazing light.

The [STL trace](../../review/trace.omg) gives another view at |X| = 48.
The largest nearest-triangle distance from the registered cross
section falls from 0.459 to 0.420 mm on the left and 0.930 to
0.547 mm on the right. At X = 48, Z = 2 the vertical discrepancy
is still 2.344 mm. The wall normal there has a vertical component
of −0.054. Check both depth and nearest surface at grazing angles.

### Compare the center grip end

The wall and crown errors have opposite signs in the arch camera.
On the uncut upper, cast +Y rays at unit drawing stations. All 99
paired points at |X| = 24…32 and Z = −14…−4 lay 0.304…0.400 mm
below the registered reference mean (average 0.351 mm). At |X| =
18…20, Z = 5…10 the 18 points were low by 0.434…0.478 mm.

The [survey](survey.omg) raises the crown table by up to 0.36 mm
and eases the correction toward the stick seat. Over Y = 34…37 the
arch rolls back 0.60 mm in Z at its junctions. This approximates
the reference departure above the old straight section. It retains
the original raw-depth and chord checks. Their worst errors move
from 0.165 to 0.207 mm against 0.30 and from 0.143 to 0.138 mm
against 0.15. The largest measured bow grows from 0.006 to 0.136 mm
against 0.25.

At the end of the circle, continue along a tangent parallel to
the center grip land. The plan slope d|X|/dZ follows the two
land points (24.15, 0.78) and (20.35, 20.80). Over meridians
65…69, blend the original two wall slopes continuously.
Previously the wall at 67 received no taper from either neighbor.

For a separate axial check cast +Z rays at |X| = 23…32 in millimetres
and Y = 34…37 every 0.25 mm. Across these 260 positions, measured
against each side of the registered upper, RMS offset drops from
0.765 to 0.478 mm. The two adjacent sections at |X| = 21 and 22
turn nearly parallel to these rays. Keep their 52 readings visible.
RMS offset there is still 1.277 mm, down from 2.806 mm.
The RMS 0.45 mm ring tilt falls from 11.966° to 4.219°.

For the same 52 stations also measure the distance from each donor
hit to the nearest triangle in the revised shell and vice versa.
The two RMS distances fall from 0.503 and 0.469 to 0.265 and 0.217 mm.
These distances include all faces, even inner walls. The adjacent
480 stations at |X| = 23…32 and Y = 28…33.75 improve a little in
depth (0.776 to 0.763 mm RMS) but get worse in tilt (3.814° to 4.141°).

Repeat the camera test at X = 480…880 and Y = 65…295 every 10 pixels.
The same 1,953 of 1,968 rings are complete. RMS offset drops from
0.858 to 0.540 mm, tilt from 10.318° to 5.498° and sag from 0.168 to
0.105 mm. At (640,95) tilt drops from 32.162° to 12.690°. At
(760,175) it falls from 12.629° to 8.162°. The peak rises from
33.524° to 35.321°. Tilt gets more than 1° worse at 605 stations.
The worst regression, 0.244° to 9.881°, is in the reflected view
at (600,135).

In plan, take the least |X| above 35 mm over both halves on each side
in assembly coordinates, with the archive's −2.616 mm lower correction
before registration. At Z = 2.125…35.875 every 0.25 mm the right edge
RMS falls from 0.301 to 0.255 mm and left from 0.201 to 0.187 mm.
The worst paired mean falls from 0.655 to 0.398 mm.

**Draw risk increased.** Upper projected obstruction area along
assembly +Y rises from 43.472 to 46.075 mm² and lower area along −Y
from 109.200 to 109.549 mm². The offset shared master changes both
halves. The upper gains 78 triangles and lower loses four. Rebuild
the D-pad, A and START from the same crown. All 609 qualification
verdicts remain unchanged, including 26 failures and 88 unknowns.
The remaining conflicts preclude a straight-pull tooling release.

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

`GRIP_PARTING_OK` requires [19 paired rays](../feature_checks.omg) through
the exterior step after Boolean operations and mesh cleanup. Compare
the midpoint of the physical air gap to the nominal reference
height within 0.65 mm and the measured separation to the design clearance
within 0.01 mm. The two [distal shoulder probes](../shoulder/README.md#parting-along-the-grip)
use both archived lips. These are design checks. They cannot establish mold
shrinkage or part tolerance. For a negative control use both cages and
the unblended inverse distance field from `74f2f884`. The projected tip
lengths alone miss the seam error. Inspect shoulder and arch tangents
in the oblique and side views too.

### Where the fingers meet the palm

A palm fit can still leave an overfilled root. At X = 45.5 and Z = −2.5 the first depth fit put the lower surface 9.51 mm too far down. Its original 12 palm measurements and 17 joint rays all passed. Probe the underside separately with [the independent lower STL review](../../review/README.md#inspect-the-grip-roots). The [measurements](../../qualification/shape/roots.omg) refer to the stored archive, with the 2.436 mm overlap and the 0.180 mm joint gap removed. The largest remaining vertical errors occur on the steep flanks. No scale, camera pose or per-grip offsets are fitted in the review.

The [lower control net](../lower_cage.omg) needs separate rows for the rising floor, inside flank and tangent guide. Adjust the rows straddling the turn together. Bring the outside of the common rim and the two tangent rows inward at the wing, retaining the joint immediately next to the arch. The [knuckle](guides.omg) follows this change up to the end of the web. Moving the crest forward at the same time formed a 65.8° turn in one trial. Another change left two unresolved faces where the first screw post entered the cover. Use the printed `WING_RETURN` and `SURFACE_SCREEN` locations to find both errors on the actual solids.

The combined fit brings 234 underside readings from 4.735 mm RMS to 0.826 mm. Peak vertical error falls from 9.513 to 1.803 mm. The close fit shares some of the measured stations, so these are regression statistics. An intermediate trial reached 0.821 mm RMS but formed a 38.7° crease. Moving the support profile toward the front also made the controller balance on a screw recess. Check the contacts and fit the accessory on the desk before accepting any change in these sections.

### Checking the inner flank after the root fit

At |X| = 55–58 mm the first root fit moved the inner limb too far toward
the center. The largest extra forward reach was 1.768 mm on the upper
and 1.905 mm on the lower. The vertical root survey missed it because its
last Z plane is −2.5 mm. Restore the width of the gap near Z = 27 mm
and adjust the two preceding meridians together to retain the root.
Only the X ordinates of the common rim and its two tangent rows change.
A larger shift on the arch failed the deck drop at |X| = 36 mm.
A separate trial that shortened the 27 mm row also failed the upper tip
profile. Keep both checks.

For a cross-check, section each finished shell and its archive at Z =
1.5 through 35 mm in 0.5 mm steps. Record the smallest |X| of the side
grip (|X| > 35 mm), separately for each side. Compute the RMS of the
differences over both sides. Use the same frame as [the original
outline test](../../qualification/shape/metrology.omg). Include both
edges of each triangle crossing a section. Ignore the center grip.

| Measurement in mm | First root fit | Revised flank |
| --- | ---: | ---: |
| Upper flank X RMS | 0.363 | 0.273 |
| Lower flank X RMS | 0.396 | 0.283 |
| Upper flank X RMS over 5 < Z ≤ 16 | 0.181 | 0.299 |
| Lower flank X RMS over 5 < Z ≤ 16 | 0.185 | 0.302 |
| Upper flank X RMS over 25 < Z ≤ 35 | 0.534 | 0.065 |
| Lower flank X RMS over 25 < Z ≤ 35 | 0.598 | 0.110 |
| Lower root Y RMS | 0.826 | 0.772 |
| Lower root peak absolute Y | 1.803 | 1.804 |

The short band behind the tip still needs attention. The change removes
13 new failures of checks 6101–6104 on the original 1 mm outline stations.
The four older turn findings remain. These are comparisons to the same
uncalibrated archive used for fitting.

The first flank revision settles at 0.221 radians with 11.332 mm of vertical translation. The palm support is 1.938 mm outside the screw entry and the installed Pak clears the bench by 0.440 mm. Recheck the resting pose and each contact after moving the flank. With the common camera the left, centre and right tips project 5.81, −0.76 and 9.48 px below the photographic observations. These are held out of the camera fit.

### Lower root curvature

The mirrored archive mean at |X| = 53.5 and Z = −10.5 is Y = 1.247 mm.
The two individual readings differ by 4.124 mm. Do not assume the
archive is a calibrated scan or copy this apparent asymmetry. Compare
the minimum Y of each finished half to the same mirrored mean.
At Z = −23.5 the first flank revision was 1.28 mm below that mean.
At −10.5 it was 1.80 mm above it. Changing the depth uniformly would
therefore move one section farther from the reference.

Fit the underside between the finger trough and the outside palm.
The revised [lower cage](../lower_cage.omg) brings the two sides of this
turn closer in plan and redistributes their elevations. Keep the rim,
the palm support row, screw stations and all upper controls fixed.
The upper triangulation can still change where the same master feeds
the joint. A trial that improved the vertical fit to 0.450 mm RMS
formed a 39.56° diagonal near |X| = 41.68 and Z = −2.31. Check the
intact master before accepting the relief.

For a second sampling grid, use integer |X| = 30…58 and Z = −32…−2 mm
inclusive, separate left and right rays, and the same −2.616 mm
registration of the archive. Use every crossing, including sloping
sections. The fit used a half-integer grid. Both evaluations share the
same reference and some regions were reviewed during fitting.

| Vertical residual, mm | First flank RMS | Revised RMS | First peak | Revised peak |
| --- | ---: | ---: | ---: | ---: |
| 234 registered readings | 0.772 | 0.369 | 1.804 | 0.869 |
| 1,798 integer readings | 0.783 | 0.342 | 1.784 | 0.975 |

The integer peak moves to |X| = 53 and Z = −24. Check the outboard
continuation too. At integer |X| = 58…70, Z = −36…−21 the RMS rises
from 0.66 to 0.76 mm. The lower projected area obstructed on a straight
pull rises from about 262 to 278 mm² in the seven-corner guide assembly.
These local improvements leave the draft and mold-access issues open.


### Under the shoulder keys

Continue the integer grid above toward the rear, keeping both the
registration and the mirrored average. Cast upward from below and use
the first material crossing of each [lower shell](../lower_cage.omg).
Use all integer points in each rectangle, including its endpoints and
both signs of X. The regions overlap. These comparisons share their
source with the fit.

| Absolute X range, mm | Z range, mm | Readings | Prior RMS, mm | New RMS, mm | Prior peak, mm | New peak, mm |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 30…58 | −32…−2 | 1798 | 0.342 | 0.322 | 0.975 | 0.878 |
| 42…58 | −52…−45 | 272 | 4.223 | 0.351 | 5.824 | 0.602 |
| 42…70 | −44…−33 | 696 | 1.647 | 0.386 | 3.396 | 1.346 |
| 58…70 | −36…−21 | 416 | 0.761 | 0.511 | 1.709 | 1.344 |
| 59…70 | −21…−17 | 120 | 1.663 | 0.627 | 2.398 | 1.068 |
| 59…75 | −9…6 | 544 | 0.518 | 0.243 | 1.423 | 0.770 |

The archived left and right heights in the 272-reading band differ
by up to 3.13 mm. Treat the mean as a shape guide. The first fit
increased the peak in the 416-reading band to 1.809 mm at |X| = 70
and Z = −25. Rolling both adjacent palm rows reduced it to 1.344 mm
while the 272-reading RMS rose from 0.336 to 0.351 mm. The 234
stored root comparisons now measure 0.365 mm RMS,
0.869 mm peak. The planes containing the screw bores and socket have
much larger differences. At |X| = 29, Z = −38 the error remains
7.41 mm. Do not move the bosses or the socket to match unregistered
holes in the archive. Recheck body pose and the [assembled accessory
bay](../README.md) independently.

Check between stations too. Start 0.25 mm inside each lower grid limit
and advance by 0.5 mm on both axes until the next step would leave
the rectangle. In the |X| = 58…70, Z = −34…−22 band this gives 1,152
readings. The second fit brings their RMS from 0.726 to 0.517 mm.
At |X| = 67…74, Z = −17…2 it falls from 0.611 to 0.334 mm. Taking
outermost |X| at Y = 4…12 and Z = −10…10 on that pitch instead,
an intermediate fit worsened RMS half-width error from 0.125 to 0.245 mm.
The chosen fit measures 0.118 mm with a peak of 0.418 mm, up from
0.323 mm. The grids still use the same uncalibrated archive.

The lower control rows now wrap below both keys and continue around the
outside palms. Keep the station row at the lip and the palm support fixed.
[The cavity](form.omg) uses the existing core taper at up to 55% in the
finger webs and 35% under the paddle sills. Full weight under the sills
folded six facets of the offset. The outside of the [Pak wall](../pak_bay.omg)
flares more gradually into the new base. The revised [journal support](../shoulder/README.md#support-under-the-journal)
reaches the skin below it.

Together these changes bring projected blocked area from 353 to 310 mm²
on the upper and from 278 to 257 mm² on the lower. Steep blocked faces
now account for more material on the lower, where the unprojected sum
rises from 1,994 to 2,194 mm². The upper sum falls from 2,050 to
1,874 mm². Straight pull still fails. Total solid volume rises from 110,373 to
114,566 mm³, or 4.36 g more at the assumed ABS density. The proposed
shoulder supports contain thick sections. Check sink, cooling, tool
access and bore alignment before considering an injection tool.

## Rounding the three grip ends

The grip meridians at the center tip were about 2 mm apart. A 1 mm
section pitch therefore picked up nearly straight runs alternating
with turns of 15–18°. Fitting the projected Z extrema alone left a
second flat near |X| = 67 mm on the outer grips.

Adjust the X,Z coordinates of the paired rim and both tangent rows
together. Keep X symmetry, the board frame, the Y profiles and the
arch landing probes. The first pass in
[tips.omg](tips.omg) used [four-point interpolation](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/solid_kernel/sections/refine.omg)
on ten angular edges at each grip on four rows around the parting cut.
The inserted 120 points brought the shared master from 7,936 to 8,176
triangles. The same surface drives the cavity and both sides of the lap.
The tangent loops retain their indices. Verify both offsets and the
final joint after changing these rows.

These are the raw [archived comparisons](../../qualification/shape/metrology.omg)
on the isolated grip change. The prior columns use the two preceding
cages without local subdivision. Use the 17 stations of each original
outline without a rigid fit. 6102 is RMS displacement in mm and 6105
is maximum absolute disagreement in signed turn in degrees.

| Shell | Grip | Prior RMS | New RMS | Prior turn | New turn |
| --- | --- | ---: | ---: | ---: | ---: |
| Upper | Left | 0.256 | 0.222 | 7.63 | 6.71 |
| Upper | Right | 0.311 | 0.284 | 15.93 | 10.43 |
| Upper | Center | 0.253 | 0.231 | 14.27 | 8.50 |
| Lower | Left | 0.251 | 0.224 | 14.99 | 10.69 |
| Lower | Right | 0.259 | 0.237 | 13.05 | 7.13 |
| Lower | Center | 0.281 | 0.280 | 16.18 | 10.90 |

Four turn checks remain above 8°. At X = −6 mm the archived upper Z
triple is (72.164, 73.267, 74.348), the lower (72.238, 73.600, 74.296).
The turns are −0.58° and −18.88°. No single common turn can lie within
8° of both. The finished projections can differ because the two halves
terminate at different elevations. At |X| = 63 mm on the upper part
alone, the two mirrored archived turns are −15.77° and 0°. Matching
both within 8° would constrain a symmetric part to about 0.23° of
angular freedom at this station. Neither scan uncertainty nor a
physical asymmetry this local has been established.

For a sensitivity study, evaluate all 17−2h triples with indices
(i−h, i, i+h), at h = 1, 2 and 3. Take the arctangent of each Z
increment divided by h in mm and subtract the first angle from the
second. Compare the same triple on the part and archive. Keep all
phases of the wider samples. Upper right peak errors are 10.43°,
6.29° and 5.11°. Lower center errors are 10.90°, 11.31° and 10.42°.
A wider baseline can explain some peaks and still leave a broad
disagreement. Keep the original 1 mm comparison and obtain independent
sections before altering the common rim to follow those peaks.

Using the upper stations in [the arch study](#parting-through-the-arches),
average the mirrored outermost plan coordinates and compare against
the same averages from the archived upper. Center half-width RMS fell
from 0.193 to 0.166 mm, inner wing from 0.463 to 0.385 mm and outer
wing from 0.118 to 0.101 mm. The arch Z RMS rose from 0.212 to 0.308 mm,
peaking at 0.615 mm at |X| = 47 mm. Retain all 17 gap probes and review
the arch from below. A closer arch outline in a separate trial increased
the lower return's inward reversal near Z = 0. These are local shape
comparisons. They do not establish positive draft or tool release.

### Following the roll past the parting line

A smooth parting section can still leave large planar faces a few
millimetres to either side. Across the three grip ends, carry the same
ten angular subdivisions through rows 1–11. Include six spans at each
rear shoulder and six on the center palm floor. These 528 interpolated
vertices bring the common master to 8,992 triangles. Row 0 of each
strip is on the original upper tangent loop. Stop before the lower
corner where two directions of refinement would meet in the same cell.
Do not continue across the arches without revisiting the offset.
An eight-row trial there folded eight cavity triangles and left seven
unresolved lower shell pairs.

On the two outer grips use the flank's 0.42 plan release all the way
around the end. Sample the final roll at 40% and 75% on the free palm.
Neither the tangent ring nor the knuckle position moves. Verify the
longitudinal drop and bow with `WING_TIPS_OK` and check the cavity
before inspecting the [assembled view](../../../n64_mechanics/README.md).

The table compares finished solids before export at `59bef6f1` and
after these changes. Select shared edges between two plain outer faces
by edge midpoint. Use the [common section rise](https://github.com/CathedralOS/Fabrica/blob/main/source/design/lint/visual_lint.omg)
at turns between 12.05° and 40.05°. All distances are in millimetres.
The maxima describe local faceting. Physical dimensional accuracy
needs independent measurements.

| Region | Midpoint test | Prior upper | Revised upper | Prior lower | Revised lower |
| --- | --- | ---: | ---: | ---: | ---: |
| Center tip | abs(X) < 16, Z ≥ 61 | 0.354 | 0.083 | 0.364 | 0.288 |
| Outer tips | abs(X) ≥ 52, Z ≥ 30 | 0.266 | 0.125 | 0.289 | 0.254 |
| Rear shoulders | abs(X) > 55, Z < −25 | 0.834 | 0.656 | 0.871 | 0.519 |
| Center floor | abs(X) < 17, 20 ≤ Z < 61 | — | — | 0.716 | 0.203 |

On the full scene replay the two controller shell meshes gain 1,824
triangles and 1,043 welded asset vertices together. The strict packet count
drops from 29,515 to 29,261. The raw upper and lower part counts include
the controls and metalwork. Their largest common rises still belong to
the interior near the arches. Keep those warnings and inspect the
actual face pair before changing the exterior. The separate raw G13
screen rose from 20,375 to 20,409 pairs.

Run [qualification](../../qualification/README.md) and read both draw
reports. None of the 506 results changed status. The estimated upper
projected blocked area fell from 309.74 to 305.70 mm² and the lower
rose from 256.95 to 260.50 mm². The lower sampled pull failures rose
from three to four. Both shells remain blocked for straight pull.
The shoulder sweep bound at part 7 remains above 0.100 mm at 0.1006 mm.
The sampled lower PCB edge clearance bound remains above 1.09 mm.

### Drawing the core through the finger arches

A line between the deck and a grip can hide a reversal on the *inside*
of the wall. The largest pairs in the upper straight-pull report at
`dadcfb21` include a pair near (44.77, 21.59, −4.60) and one near
(21.19, 24.56, 5.30). At those stations a section moves through the
exterior, solid wall, then cavity. Both overlapping faces belong to the
last boundary. Moving the visible lip would also disturb its measured
landing.

[The cavity profile](form.omg) uses the [surveyed web](survey.omg)
as the vertical datum for its upper taper. Preserve the overlap and
blend over the reinforced band. Across the two 11.875 mm survey
intervals use more taper on the tall center root. At the outer root,
ease the extra taper out between 3 and 6 mm above the web. Extending it
through the knuckle starts to invert offset faces. In a uniform trial
the minimum normal dot fell from 0.263 at 60% to 0.062 at 65%. At 70%
two faces inverted, with one near (47.87, 28.16, 2.15) in the exterior
frame. The nominal wall and the registered outside remain fixed.

Check the assembled axes on the exported binary upper. Hold X and Z at
the station, start 7 mm outward along the indicated normalized vector
and cast inward. Measure the signed change in outward position of the
second hit between the two heights. The first hit is the exterior.
Positive values indicate a reversal at these ends. Check intermediate
heights too, since a net retreat can include a local trap.

| X, Z in mm | Outward X, Z | Y range in mm | Prior mm | Revised mm |
| --- | --- | --- | ---: | ---: |
| 21.1888, 5.3046 | 0.86, 0.37 | 22.307–26.307 | +0.562 | −0.229 |
| 19.1838, 12.8395 | 0.93, 0.27 | 22.404–24.904 | +0.355 | −0.230 |
| 44.7669, −4.5995 | −0.30, 0.95 | 20.085–22.585 | +0.546 | +0.278 |
| 49.1412, −1.4620 | −0.86, 0.51 | 17.824–20.324 | +0.604 | +0.543 |

At 0.125 mm Y spacing the largest **local** increase from an earlier
minimum is 0.033, 0.008, 0.280 and 0.543 mm respectively, from 0.584,
0.355, 0.549 and 0.604 mm previously. These are differences of rounded
readings. The first two stations still have short reversals.

Run [qualification](../../qualification/README.md) on both assembled
shells. The upper sum of projected overlaps in `shadow-upper.json`
falls from 73.610 to 52.069 mm². Each obstructing pair contributes, so
one line through several intervals can contribute multiple times.
The separate centroid estimate falls from 127.035 to 84.240 mm².
The lower STEP and STL, draw and shadow reports are byte-identical.
All 597 verdicts are unchanged, including 26 failures
and 88 unknowns. Both shells still trap a straight tool. The residual
at the outer grip needs a different return design.

### Measuring remaining taper on the paired solids

Before replacing the deck, [form.relieve](form.omg) selects the
upright inner faces of the arch above the joint overlap and below
the knuckle, within 7 mm of the web in assembly Y. The pull is the
assembled +Y direction expressed in the exterior frame. Fabrica's
[Fabrica’s section operation](https://github.com/CathedralOS/Fabrica/blob/16cccf5/source/platform/headless/solid/README.md#add-stock-to-an-offset-from-measured-sections) samples the paired master and offset surfaces
at intervals up to 0.125 mm back to the web. At each active vertex
the ray direction is the local offset projected across the pull.

The trial asks for 2° along each section. It retains existing stock
and limits added stock at the terminal point to a total radial wall
of 3.5 mm. This provisional growth limit leaves thicker sections
alone. Neither a section angle nor a radial depth establishes the
true draft angle or normal wall thickness. The first unconstrained
trial inverted four faces. Limit movement against adjacent face
orientation and repeat verification on the final split parts.

Of 174 profiles, four have conflicting growth limits. The operation
moves 83 points, 12 by less than requested. The maximum move is
0.648 mm and the largest unmet request is 0.900 mm. The minimum
paired normal dot remains 0.263 with zero inverted faces.

To check the exported upper independently of the construction grid,
reuse the four stations above and their X mirrors. Intersect the
section plane with triangle edges, then test each resulting height,
the interval ends and the midpoints. Apply a 1° slope to the
second-hit depth. The maximum fall in detrended depth from a
preceding peak is the stock still needed for that section.

| Absolute X in mm | Before, +X / −X in mm | After, +X / −X in mm |
| --- | ---: | ---: |
| 21.1888 | 0.047 / 0.048 | 0.047 / 0.048 |
| 19.1838 | 0.018 / 0.019 | 0.000 / 0.000 |
| 44.7669 | 0.321 / 0.323 | 0.211 / 0.211 |
| 49.1412 | 0.586 / 0.588 | 0.157 / 0.157 |

The upper projected pair sum falls from 52.069 to 43.472 mm²,
projected blocked centroid area from 84.240 to 67.662 mm², and
area below 1° from 6025.405 to 5981.340 mm². The 96 area strata
shift with the surface change. Check 5104 now sees 4 blocked
paths among 85 tested, up from 1. Replaying all five sampled
pairs against both exports finds the same obstructions at the
same faces in each. Under check 5106 the complete blocked
centroid set shrinks from 2372 to 2319 with no additions.
Both checks still fail. The lower STEP and STL remain identical
and the 609 qualification verdicts stand. Rebuild both runtime halves to
refresh their mutual visibility. The remaining
outboard return and lap still require tooling review.
