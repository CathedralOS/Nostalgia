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
