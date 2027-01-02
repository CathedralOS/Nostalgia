# Registration and terrace depth

The [raw section report](../../qualification/shape/metrology.omg)
preserves the stored pose of the archived shell. At |X| = 56 and
Z = 2 mm its left and right upper surfaces differ by 3.007 mm.
A symmetric shell cannot meet the 0.45 mm allowance on both sides.
The original 6112 RMS failures stay visible against their 0.225 mm limit. Use the paired measurements
below to decide which differences warrant changes to the part.

## Establish two frames

Start with the 17,999 triangles of the upper from `ee3d767e`.
The [source description](../README.md#face-and-grip-reference)
identifies this uncalibrated mesh. It has no certified tolerances.
The only archive inputs here are triangles in millimetres.
Photographs serve as independent visual comparisons.

1. Section the archived upper at Y = −16.13 to 35.00 mm every
   0.5 mm. Join endpoints rounded to six decimal places. For each
   connected contour use the center of its X,Z box. Around each of
   the [seven fasteners](../../../../consoles/n64/hardware/enclosure/controller/fasteners.omg)
   take a section only if it has exactly one such center within 6 mm
   with width in [4.2, 5.4) mm and absolute width-depth difference
   below 0.4 mm. In screw order the counts are 29, 28, 38, 36, 34,
   16 and 20.
2. Subtract each post's mean X,Y,Z. Regress X and Z against Y over
   all 201 centered samples. The slopes are 0.02640 and −0.12346.
   The resulting common post direction suggests a pitch of about
   7° relative to raw +Y. Fit the remaining in-plane rotation and
   translation only to the projected means at H1 and H6 on the donor
   board. This defines a candidate **mechanical frame**.

```text
X =  0.999611943 x − 0.027155842 y − 0.006206769 z + 0.753759
Y =  0.026192    x + 0.992124    y − 0.122487    z + 0.55
Z =  0.009484130 x + 0.122277070 y + 0.992450688 z − 4.803278
```

The +0.55 mm Y translation approximately places the rear posts at
the board surface. It remains uncertain. Rotating the cover alone
would displace the rear of the shell by several millimetres and
break the mating assumptions for the PCB, grip joint and cord.
A mechanical redesign would require simultaneous measurements of
both halves, post ends and board orientation.

For the **exterior frame** retain the X row above as unit vector A.
Take B = normalize(−Aᵧ, Aₓ, 0) and C = A × B. Use rows A, B, C with
translation (+0.753759, −0.30, −0.549) mm. This removes lateral
tilt and preserves the previous [crown Z registration](README.md)
and [wing height allowance](README.md#transverse-camber-between-the-knuckles).
Use this same rigid transform for all the archive sections below.
Leave the built part in its native coordinates.

### Inspect a mechanically registered part

For current builds the design coordinates above are the drawing frame.
[The assembly fixture](../fixture.omg) rotates both shells around X and
translates the result to the board datum. The Y origin below the PCB
differs from the candidate frame above. Apply the same fixture to every
drawing station that needs a physical measurement. Never determine a
second best fit from the candidate.

**Grip, arch and ledge sections** read a diagnostic copy of the finished
part through the inverse fixture. Later machining, including openings and
the shoulder pockets, remains present. Profile and core rays in this
frame are regression checks. They cannot establish tool release along
the mechanical axis. [Qualification](../../qualification/README.md)
keeps draw and shadow checks in the assembly frame.

**Parting clearance** is the upper minimum minus the lower maximum
along assembly Y at each registered station. The signed height check
uses the midpoint transformed back into the drawing. On an early
pitched shell the X = 66, Z = 43.4 station measured 0.168 mm between
intersections along drawing Y and 0.180 mm along assembly Y. Keep
the 0.010 mm gap budget along the direction of the parting cut.

## Check the actual ledge

At each |X| station intersect the upper with the plane of constant X.
Use the highest Y for each Z. On each side of the archive step Z by
0.05 mm from −15.00 to −1.00 mm and maximize Y(Z) − Y(Z+1). Average
the two corresponding midpoint positions, then round to 0.1 mm.
At that fixed center take the fall across 1 and 3 mm and average
the left and right *falls* for the reference.

| Absolute X | Center Z | Archive fall over 1 mm | Archive fall over 3 mm | Earlier 1 / 3 | Revised 1 / 3 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 49 | −4.2 | 3.17 | 6.20 | 2.17 / 5.44 | 2.84 / 5.78 |
| 51 | −4.5 | 2.72 | 5.51 | 2.19 / 5.02 | 2.79 / 5.29 |
| 53 | −4.9 | 2.21 | 4.76 | 2.06 / 4.49 | 2.50 / 4.80 |
| 55 | −5.5 | 1.98 | 3.97 | 1.82 / 4.04 | 2.24 / 4.29 |
| 57 | −6.1 | 1.67 | 3.46 | 1.56 / 3.53 | 1.82 / 3.69 |
| 59 | −6.9 | 1.27 | 2.95 | 1.32 / 3.06 | 1.46 / 3.14 |

[WING_LEDGE](../feature_checks.omg) tests all four Y readings per
station on the finished shell, independently for each hand. The
heights must decrease strictly. Both chord errors must stay within
the 0.45 mm section budget. The mean target absorbs disagreement
between the archive sides, which reaches 0.44 mm over 1 mm at X = 53.
The budget is for regression testing. For a negative control restore
[the earlier section](https://github.com/CathedralOS/Nostalgia/blob/aa9cc7f0/tools/n64_cad_compile/controller/deck/section.omg)
alone. At X = 49 that physically continuous deck passes `WING_RETURN`
but its 1 mm drop is short by about a millimetre.

## Model the return

The [exterior lip](section.omg) uses longer horizontal tangent handles
over the palm. Its crest and landing move together along Z by up to
+0.14 mm over the wing and −0.06 mm near the arch. Both changes
ease out before the neighboring sections. Keep the cavity guide
independent. A trial moving both stock and lip caused two unresolved
face pairs at the inner post near (−63.85, 24.37, 13.62) mm.
Applying that offset to the control panel would also change the
samples near A. Keep the previous panel rows up to the crest.
In the STL, all 735 triangles with at least one vertex within
7.35 mm of A in plan retain their original coordinates.

The lip and web retain the [tangent join](README.md#tangent-returns).
On the approach to the bend, distribute four chords by arc length
and tangent change using [Fabrica's section sampler](https://github.com/CathedralOS/Fabrica/tree/main/source/geometry/solid_kernel/sections)
with a 3.5 mm weight radius. Uniform parameter sampling of a steeper
trial produced a 39.62° edge despite tangent continuous cubics.
Keep the all-edge check and inspect the return in both directions.

## Interleaved comparisons

On the revised and earlier shells take |X| = 48.25…59.75 mm every
0.5 mm and Z = −16…1 mm every 0.125 mm. Both sides have hits at
all 3,288 paired locations. Compare the mean Y and the mean angle
of 1 mm forward chords wholly inside this window. Separately search
for the largest fall at each chord length on each section and side,
using a 0.05 mm step in Z. Average the sides before computing RMS.
These sections are independent of the six fixed chord checks above.
They still use the same archival source.

| RMS discrepancy | Earlier | Revised |
| --- | ---: | ---: |
| Mean Y | 0.296 mm | 0.270 mm |
| Y with sides compared separately | 0.371 mm | 0.351 mm |
| Chord slope | 3.800° | 3.107° |
| Largest fall over 1 mm | 0.530 mm | 0.177 mm |
| Largest fall over 3 mm | 0.445 mm | 0.313 mm |
| Largest fall over 6 mm | 0.428 mm | 0.393 mm |

The [recovery comparison](README.md#tangent-returns) across 39
sections in the raw frame improved in peak angle from 31.59° to
28.96°. The median increased from 23.68° to 24.33° against
20.93° in the archive. The strongest turn at the crest increased
from 27.12° to 30.18° against 33.43°. The all-edge maximum
remains 34.85° with no downward faces on 364 cheek edges.

As a wall cross-check take |X| = 48.125…65.625 and Z =
−12.125…−0.125 mm, both every 0.5 mm. From each highest hit on
the upper STL, follow the negative face normal to the first other
triangle. Across 1,800 hits including both wings the minimum distance
is 1.96 mm on both shells. Oblique rays can intersect the fastener
stock. Keep the independent wall, draft and non-neighbor checks
before considering manufacture.

## Keep the ledge and its cutter registered

Use the [paired section review](../../review/README.md#compare-an-assembled-shell-to-a-registered-archive)
on the two finished STLs before changing the rear of the deck. The
[guides](guides.omg) now hold the knuckle and the plan setback alongside
the crest and landing. A single interpolated setback locates both ends
of the outside roll relative to the cavity datum. It reaches −0.64 mm
at stations 32–33, +0.14 mm at 48–50 and −0.06 mm at 56, then runs
out before the centre grip. Keep the [surface builder](section.omg)
responsible for constructing the spans. Moving the cutter with the roll
changes the material left at the control guides.

Compare with [the previous profiles](https://github.com/CathedralOS/Nostalgia/tree/32fc1aeb/tools/n64_cad_compile/controller/deck).
The common height RMS at |X| = 56 fell from 0.277 to 0.066 mm.
At 68 mm it fell from 0.252 to 0.133 mm. An intermediate fit reduced
the RMS at 48 mm to 0.435 but drove the rise at X = ±44 to 0.220 mm.
The allowed rise is 0.150. Changing the landing and knuckle together
gave 0.143 mm rise, 0.165 mm depth and 0.482 mm RMS at 48 mm.
The steepest measured return is still 34.496°. Check the inner wings
in the [face and joint cameras](../../../n64_mechanics/README.md).

For an interleaved review, hold out |X| = 48.4…62.4 every 2 mm at
Z = −13.7…+2.3 every mm. Take the highest Y after registration of each
half. The 136 pairs give the following RMS errors in mm. For the two
fall columns, find each profile's largest fall over the specified
distance after averaging the two sides. Compare the two peak falls.

| Shell | Common | Differential | Pooled | 1 mm fall | 3 mm fall |
| --- | ---: | ---: | ---: | ---: | ---: |
| Previous | 0.261 | 0.212 | 0.336 | 0.182 | 0.286 |
| Revised | 0.113 | 0.212 | 0.240 | 0.110 | 0.125 |

The left and right source heights disagree by 1.619 mm at |X| = 50.4,
Z = −4.7. The common improvement does not transfer equally to both
sides. At |X| = 48, Z = 2 the right-hand height still differs by
2.688 mm. The closest triangle there is 0.930 mm away across the arch.
These are interpolation checks against one archive. The physical
dimensions, the steep flank and the tooling failures in the
[qualification report](../../qualification/README.md) remain open.

## Following the split through both finger arches

At the parting cut, straight spans between the original meridians
produced a visible corner near |X| = 45 mm. A 0.5 mm step on either
side gave a 30° change in the X,Z chord angle at the upper left.
Changing vertex normals cannot move that edge.

Use the two uncalibrated `ee3d767e` parts in the drawing frame.
Translate the lower by −2.616 mm in Y as in the [palm study](../../review/README.md).
For finished parts, undo the [assembly placement](../fixture.omg) before
sampling. Take the outermost +Z intersection of the opposing split
faces at |X| = 23…49 mm on both sides every 0.1 mm. Select triangles
facing down on the upper and up on the lower with signed Y component
above 0.80 in the corresponding direction. Restrict to the web, Y =
14…30 mm and Z = −20…25 mm. Average the four Z readings to reduce
roll and opening bias. Retain the four separate profiles for assessing
local turns. The Z residual near the outer arm includes the high slope
of a nearly vertical flank. It does not measure normal wall thickness.

The [plan section](survey.omg) uses the inner flank, straight inclined
land and wing flank suggested by those measurements. Round both
transitions with independent circular arcs. [Register](tips.omg) the
common rim to the closest point on that finite section before fitting
the upper arch. Carry each shift through the neighboring rows of the
shared master, easing back to zero at the upper tangent and palm.
Both the cavity and the two lips then follow the same adjustment.

The split passes through different rows at the two radii. Divide the
three curved intervals on rows 2–4 toward the wing and on rows 5–6
toward the stem on each side. The extra 30 master points continue
across the split. A broader 66-point trial put 830 extra triangles
into the final parts. It exceeded the then available exposure budget.
Inspect the actual exported edges alongside the grip, core and offset
checks. Neither the silhouette nor the width of the gap alone detects
these corners.

### Elevation across the web

The plan curve leaves a second problem in the elevation of the joint.
The parting mask connects opposite corners of each rectangle along a
fixed diagonal. On a twisted cell a mirrored pair of arches crosses
that diagonal at different points. The previous blend from the center
grip to the wing had an abrupt change of inclination near X = +26 mm.
Both halves could follow the same kink while retaining their clearance.

Use the same 261 stations and average the four **Y** readings of the
archive to estimate a nominal midpoint. The left and right midpoints
alone differ by as much as 2.408 mm. Compare the new solid on each
side separately, averaging its two opposing lip readings. For a local
inclination take atan2(ΔY, √(ΔX² + ΔZ²)) in degrees on either side
of each sample with ΔX = 0.4 mm, ascending in |X|. Subtract those
angles. Using the actual plan lengths accounts for the steep flanks.

Fit the nine mirrored [web controls](survey.omg) in the drawing frame
before [pitch registration](../fixture.omg). For the trial, hold Z at
the four-way mean on the rebuilt plan curve. Intersect the registered
parting field at those stations, following the same cell diagonal as
the split operation. Minimize the sum of squared height errors in mm
plus 0.005 times squared inclination changes in degrees and 2.5 times
the sum of squared changes to the nine initial ordinates in mm.
Try axis steps of ±0.4, 0.2, 0.1, 0.05, 0.02 and 0.01 mm, two
sweeps per step in increasing Z then increasing |X| within each row.
Round to 0.01 mm before rebuilding. The [joint](../blank.omg) blends
back to the grip and shoulder profiles over one grid interval beyond
the survey. No exterior triangles or shading normals are displaced
after the cut.

On the paired export, the elevation fit reduced RMS midpoint error
against the archive mean from 0.205 to 0.113 mm on the left and
0.195 to 0.109 mm on the right. The right stem's largest inclination
change (23 ≤ |X| ≤ 32 mm) fell from 13.58° to 8.61°. The corresponding
left change increased from 4.88° to 5.02°. A residual corner remains
on the right at |X| = 23.8 mm. Across the whole interval both maxima
occur on the outer flank, 7.42° and 9.25°. These exceed the respective
archive peaks of 5.53° and 5.32° and merit further investigation.

Verify the lip clearance independently. At each X in this series,
locate the outermost split point on the assembled upper. Move 0.5 mm
toward −Z and measure the distance along assembly Y from the highest
lower surface to the lowest upper surface. All 522 samples on these
STLs give 0.180 mm to three decimals. This checks the nominal cut.
It says nothing about shrinkage or required production tolerances.

### Refining the split outline

Use [Fabrica section guides](https://github.com/CathedralOS/Fabrica/tree/c2b849a/source/geometry/solid_kernel/sections)
and [local section samples](https://github.com/CathedralOS/Fabrica/tree/c2b849a/source/design/process).
Run `n64_cad_compile qualify` and select features 54 and 55 in
`build/qualification.json`. The first run returned 617 verdicts, retaining
the existing 26 failures and 88 unknowns. In the matched arch views the
seam turns more gradually. The silhouette below the seam still contains
long straight segments. This operation leaves the lower return alone.

The [lip refinement](tips.omg) acts on the exposed master after
forming the two mating tools and the cavity. An earlier trial refined
the offset source as well. It increased projected blocked pair area
from 46.0749 to 47.4185 mm² upper and 109.5486 to 109.9145 mm² lower.
One new strip near |X| = 48.63, Z = 0.128 mm carried a 0.0504 mm
overhang across the 0.70 mm lap. These are finished assembly
coordinates. The strip width is along the (−1, +1) direction
in |X|, Z on the +Y draw projection.

For chords crossing the web, require normal projection of both ends
within 0.25 mm of the rim land. Preserve their mean signed departure
from the land when computing a midpoint. Split for a correction above
0.05 mm or a correction over half the chord steeper than 2.5°.
Limit displacement by the MJF PA12 reserve at the 1.200 mm outer lip,
0.0488 mm. This limits the design step and does not guarantee the
finished wall. An uncapped trial retaining the original offset tools
failed the localized PA12 screen on both lower lips.

On these paired STLs, 14 new master vertices change triangle counts
from 32638 / 26358 to 32688 / 26386. The 522 nominal gaps remain
0.180 mm. Plan turns at |X| = 47.1 mm fall from 17.861° and 17.613°
to 14.031° and 14.229°. Elevation maxima change from 7.257° / 9.066°
to 6.600° / 9.126°. On the upper split outline from 45.0 through
48.5 mm in 0.1 mm steps, RMS axial Z difference to the same side
of the archive drops from 0.549 to 0.513 mm left and 0.845 to
0.818 mm right. The right peak remains 1.252 mm. Fixed-X rays
near a tangent are especially sensitive to registration error.

The [local wall survey](../../qualification/joints/films.omg)
applies checks 4260 and 4261 to the two arches of each final shell.
Select faces by centroid, 19.5 ≤ |X| ≤ 52, 13 ≤ Y ≤ 26 and
−9 ≤ Z ≤ 11 mm in assembly coordinates. Cast from the centroid
and six points near the corners and edge midpoints, each inset
by a barycentric weight of 0.02. Search the first 12 mm, accepting
opposed exits within 30° of the face normal. Report coverage
and the smallest observed PA12 lower bound on each side.

Replaying those checks on the exported meshes found 0.983626 and
0.991712 mm on the uncapped lower. With the cap, lower minima are
1.007115 and 1.006534 mm on 3225 and 3237 accepted probes. The
corresponding upper values are 1.089412 and 1.072269 mm. The worst
remaining margin to 1 mm is only 0.006534 mm. These are samples
under an assumed process window. Projected blocked pair area remains
45.9904 and 109.5365 mm². Straight-pull tooling remains unresolved.
### Sampling the underside of the arch

The capped split left long chords in a separate silhouette below it.
Use the same lower archive, alignment and drawing frame as above.
At |X| from 25 to 45 mm in 0.5 mm steps cast toward +Z from
Y = 18.5…22.0 mm, and toward −Y from Z = −4.0…−1.0 mm, both
at 0.5 mm spacing. Compare the centre hit and a twelve-point ring
of radius 0.35 mm. Keep the archived parting mismatch in the report.

Estimate cage sensitivity with 0.25 mm steps. Fit the mean of both
flanks at 149 supported odd integral X sites, scaling each residual
by the donor normal component along the ray. Include 63 positive-X
root checks from even zero-based columns of the
[underside grid](../../qualification/shape/roots.omg) at weight
1.5 and a unit diagonal penalty on the four adjustments.
Move the mirrored [cage](../lower_cage.omg) pair at |X| 23.324 by
−1.962 mm radially and +0.508 in Y. Move the pair at |X| 50.272
by −0.687 in Y and that at 39.227 by +0.898 radially.
The shoulder and upper cage inputs remain fixed.

Sample transverse and diagonal edges across columns 76–86 of rows
8–11 with one knot of tangent support on all sides. Mirror the
selection. The first saddle pass already splits several edges in this
patch. On those shared edges take the indexed grid positions before
fitting the saddle and offsetting the core. Refining the remaining
exterior edges after offsetting keeps the inner stock unchanged there.
Linear saddle midpoints left a 14.92° turn at column 657 in the
camera below. Shared samples reduce it to 10.61°. An alternative that
also refined row 7 failed the global PA12 wall check and local
check 4260 at (33.510, 19.049, −1.549) mm, 0.9838 mm minimum.

In this isolated comparison 1,168 of 1,230 ring pairs are complete
in both revisions. RMS axial error decreases from 1.620 to 1.407 mm
and RMS normal disagreement from 17.29° to 15.61°. Four rays at
Y = 22 mm and X = −43.5…−45 mm hit another level of the donor
near its split. Maximum axial error remains 20.505 mm. Restricting
a separate sensitivity study to the 1,145 rings whose donor plane
fit peak is at most one probe radius gives 1.093 to 0.763 mm and
14.66° to 12.53°. The 569 complete pairs at half-integer |X| sites
outside the arch fit improve from 1.624 to 1.422 mm including
the discontinuities. On the original underside grid RMS error
increases from 0.364 to 0.379 mm, peak from 0.869 to 0.932 mm.

Project the isolated lower arch at 900 × 600, yaw −5°, pitch −20°,
distance 80, target (−35, 38, 1) mm and its mirror. At columns
250…660 compare the lowest visible local outline with the projected
archive. RMS vertical differences decrease from 12.64 and 13.75 px
to 8.40 and 9.27 px. Peak change of slope over adjacent 10 px
runs decreases from 18.64° to 11.38°. The donor is faceted too.

The two exported STLs add 222 lower triangles and remove 8 upper.
Minimum sampled PA12 bounds are 1.086217 and 1.085811 mm upper,
1.006636 and 1.008364 mm lower. Split gap stays 0.180 mm,
plan turn rises to 14.115° and 14.313°. Projected blocked pair
area rises to 46.7049 mm² upper and falls to 103.3130 mm² lower.
These are sampled comparisons on an uncalibrated derivative.
Tool release, the full wall and physical fit remain open.
