# Finished controller surfaces

[Qualification](../README.md) · [Construction](../../controller/README.md) · [STL regression](../../review/README.md)

Start from the model that will be exported. Y is up and positive Z points toward the player. Use the zero-based triangle indices from the binary STL. Labels come from the manifest bound to that file.

| Question | Code | Measurement |
| --- | --- | --- |
| Did the cutter or formed panel survive? | [features.omg](features.omg) | Required operation roles per part and feature |
| Do both sides belong to one control surface? | [deck.omg](deck.omg) | Orientation, common component, continuous seam and anchor coverage |
| Where does the step disappear? | [deck_trace.omg](deck_trace.omg) | Continuous drop on front rails and curvature on side returns, independent of labels |
| Does the palm rise into each arch? | [roots.omg](roots.omg) | 234 vertical sections, worst station and bounded trial from independent variations |
| Is the receiver continuous at the cord seat? | [receiver.omg](receiver.omg) | Finished rear sections in assembly coordinates and 32 registered supports |
| Is the offset locally folded? | [separation.omg](separation.omg) | Unresolved pairs on the upper, lower, rocker and machining blank |
| How far does the model depart from the archive? | [metrology.omg](metrology.omg) | Fixed sections and projected silhouettes in the original coordinate system |

## Why a paired mesh can still fail

The earlier upper had a closed, paired surface. The 1.90 mm shoulder depression still let the inner offset cross itself at both outer grips. On NUS-005.r3, nine non-neighbor pairs on each side had strict interior crossings. For example, faces 14169 and 14181 crossed near (−76.555, 23.314, −6.810) mm. The mirrored crossing lay at positive X. NUS-005.r4 had the same problem with different face numbers. Reducing the shoulder depression before offsetting preserved the break at both returns and removed these crossings.

Assembly checks for the Joybus sockets, lead, Game Pak guide and thermal stack call `clearance` in [separation.omg](separation.omg). It reports a lower bound on surface separation, with the search capped 1 mm above each requirement. A larger separation can produce the same report. Inspect the limiting witness printed on failure. A positive result alone cannot exclude complete containment.

Check 6320 uses Fabrica's [separation query](https://github.com/CathedralOS/Fabrica/tree/main/source/geometry/solid_kernel/relations) on every pair without a common vertex index. Its value counts pairs with no positive separating bound. The sample field counts pairs needing triangle tests after spatial pruning. A near-zero bound can also mean contact or numerical uncertainty. The search cap of 0.000001 mm is a computational parameter. Pairs sharing a vertex are outside this screen. A zero count cannot certify all possible folds.

Builds of `controller` and `all` stop on incomplete deck coverage or an invalid or unresolved pair screen. Use `qualify` for a diagnostic export with the limiting faces. A successfully written diagnostic is still subject to the verdict in the report.

## Wall bounds

Checks 6321–6323 compare the exterior deck to the interior panel, the exterior deck to unlabelled cavity faces, and the interior panel to unlabelled outer faces. These three searches cap at 2.5 mm. Check 6324 compares unlabelled outer and cavity triangles of each finished shell up to 1.8 mm. It excludes the parting band that joins the two skins. The limit comes from the proposed PA12 profile. Reported XYZ locates the first face by its centroid. Inspect both triangles in the witness. The distance bounds cover selected triangle sets. They exclude other labelled features such as button wells, and do not replace a full wall, stress or process qualification.

## Shell inscriptions

[The dies](../../controller/controls/legends.omg) take opposing section pairs from the actual outer surface. The wordmark rises 0.24 mm from a 32 × 7.7 mm flat-bottomed recess. ID 50 denotes the recessed seat. ID 51 requires raised bosses and 52 requires the recessed C. Each die projects into the seat by a nominal 0.14 mm for Boolean union. Each union must preserve Euler characteristic and show both overlap and added stock. The finished upper must also pass nine independent height probes at mid-stroke and an open counter on the O. The check uses opposing end lands on the same inclined field. The expected stroke rise measured along Y is about 0.245 mm.

Check 6325 takes the lower of two separation bounds at each marking. These cover the base cavity and skin carrying the inner cavity flags, including the central spine where both sides share the same feature ID. The counts are triangle pair tests across both queries and may include repeats. In r12 the bounds were 1.524, 1.284 and 1.927 mm respectively. Omitting die identity causes a false zero on check 6322 where the deck and recess share an edge.

The unmodified archival spine comparison crosses the wordmark. The earlier recessed letters produced a 0.545 mm peak difference and failed five checks. The molded NOSTALGIA sample reduces this to 0.289 mm peak and 0.148 mm RMS. Both directed profile distances are below 0.35 mm. The 26.59° turn at the field edge still exceeds the 4° limit. The wall bound at the word increases to 1.524 mm. Neither the proposed stroke dimensions nor the archival registration establishes tooling accuracy.

## Reach the side of the finished part

At Z = −27 the archived upper extends to 75.350 mm on the left and 75.278 mm on the right. The old seam box begins at 75.850 mm. Even though the box extends to Z = −31, attaining that width can pull the terminal out past the adjacent tangent. A check can also accept a fixed endpoint after the cheek beyond it becomes wider.

Use [reach.rim](https://github.com/CathedralOS/Fabrica/tree/main/source/geometry/solid_kernel/relations#reach-a-moving-edge) on the finished upper. Intersect **all** triangles at Z = −27 and project separately toward −X and +X. Require support in the 74–77 mm band. Keep the independent five-station contour limit of 0.65 mm in 6307. The new budgets below are design limits. They describe the largest permitted interruption at the outside, independently of the archive registration error.

| Checks | Requirement |
| --- | --- |
| 6316 | One upward-facing deck component reaches within 0.45 mm of both projections at Y = 26.7–31.0 mm. |
| 6317 | The boundary between deck and exterior stays connected from the grip root to within 0.30 mm of each projection at Y = 22.0–30.5 mm. Keep the 18° minimum and the same corridor. |

The production compiler requires these checks. The full report also evaluates 6310 and 6311 against the original absolute boxes, preserving failure results in the totals. Do not infer surface quality from connectivity. The r18 solid passes all six relational checks despite an excessive local turn. Check the normals, reversed faces and grip sections before accepting a change.

## Measure the front arches

[front.omg](front.omg) reads the finished triangles in the drawing
frame. Use the largest +Z hit at |X| = 26–46 in 2 mm steps and Y = 28,
31 and 34. The stored Z values are the mirrored means from the
[arch study](../../controller/deck/README.md#shape-the-two-front-arches)
rounded to 0.001 mm. Evaluate each side separately. For the nine
interior stations on each row use [Fabrica's chord measurement](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/reference/chord.omg)
with 2 mm half-span.

| Code | Design limit for each side |
| --- | --- |
| 6318 | Maximum absolute error in the center Z over 27 stations ≤ 0.30 mm |
| 6319 | Maximum absolute error in center Z minus the average endpoint Z ≤ 0.15 mm |

Both checks retain the worst station and face. An incomplete chord
makes the result unknown and blocks acceptance. The limits are design
assumptions for this model. The separate vertical lean and bow checks
still apply.

## Check the targets before fitting a symmetric part

Run `n64_cad_compile references` before changing the shell. The
[adapter](metrology.omg) supplies two registered archive targets to
[Fabrica's common profile check](https://github.com/CathedralOS/Fabrica/tree/fb59b6e/source/design/metrology#check-two-targets-before-fitting-a-shared-profile).
No candidate geometry enters this comparison. The shared shape is a
design assumption. A physical donor may have intentional asymmetry.

Each row has 17 pairs at 1 mm pitch. Read the projected side outlines
at |X| = 55…71 and the centre at X = −8…8. Mirror the latter about X = 0,
including the unchanged centre. Keep the upper and lower projections
independent. Height sections use X = ±56 at identical Z = −14…2. The
printed positions use these X or Z coordinates. Heights in the log are
in µm to distinguish the 0.5 µm steps introduced by halving the stored
gaps. The archive has no such certified accuracy.

| Raw pair | Disjoint height bands | Peak floor, mm | RMS floor, mm | Turn bound, degrees |
| --- | ---: | ---: | ---: | ---: |
| Upper side grips | 0 | 0.4605 | 0.2349 | 7.887 |
| Lower side grips | 0 | 0.2790 | 0.1587 | 6.115 |
| Upper centre | 0 | 0.4150 | 0.2207 | 5.685 |
| Lower centre | 0 | 0.4950 | 0.2667 | 7.228 |
| Upper deck | 17 | 1.6435 | 1.4505 | 9.529 |

At Z = −4 the original deck heights are 32.778 and 29.491 mm.
The half-gap of 1.6435 mm exceeds the 0.45 mm peak allowance. Even
the best unconstrained worst-side RMS exceeds 0.225 mm. At Z = −6 the
turns differ by about 19.058°, exceeding twice the allowed 6°.
The independent outline limits are 0.65 mm, 0.325 mm and 8°.
An absence of detected conflicts gives no guarantee of a feasible surface.

Keep 6100–6115 in the original archive frame for reproducible
regressions. Inspect [registration](../../controller/deck/registration.md)
before interpreting those failures. In R42 the left deck peak is
3.198 mm and its RMS is 2.193 mm. The inconsistency alone cannot
explain those errors. Retain the separate checks of the finished
edges, gaps, thickness and motion.

## Receiver wall at the cord seat

Use the [screw registration](../../pak/README.md#register-the-opening) on the archived
`ee3d767e` lower. At X = −26, −23, −16, −8, 8, 16, 23 and 26 mm, keep the
outermost depth D = −Z at Y = 15, 16.75, 19 and 20.5 mm. These 32 supports
avoid the central cord and both end pockets of the identification field.
Keep both hands. The archive is an uncalibrated shape comparison.

On the **finished** lower, `RECEIVER_WALL` checks every half millimetre
from |X| = 6 through 26. Continue to |X| = 31.25 in 0.125 mm steps
on both corner rolls, stopping before the shoulder openings. Read
the outermost D at 45 stations on each of these 166 rails from
Y = 20.5 down to 15 in eighth-millimetre steps. Missing hits fail.
Limit the 32 absolute residuals to 0.80 mm maximum and 0.60 mm RMS.
Separately limit the drop over any 0.5 mm to 0.30 mm and recovery
from any prior minimum to 0.005 mm. These are local design limits for
the transition into the cord seat. The archive itself has a small
0.119 mm reversal near X = 6 that would trap a straight tool.

The original Y = 16.70 cut-off passed the flank and accessory checks.
Replaying its binary STL gives 3.474 mm peak error at X = 8, 1.724 mm
RMS, 1.702 mm recovery at X = 17 and 0.935 mm drop. The continued
wall gives 0.667 mm peak, 0.451 mm RMS, zero recovery and 0.260 mm
drop. The end rolls matter. A flat inner tool left a 0.930 mm reverse
step at X = 30.125. Following the crown left 0.592 mm at X = 31.125,
Y = 20.375. Increasing the corner radii through the complete upper
run carries the end section inside the shell. Changing only the
last three radii left −0.064 mm of signed clearance and failed the
full-contour draft check. Inspect the [Pak and cord views](../../../n64_mechanics/README.md)
as well. This local test does not certify release at the grommet,
the recessed lettering or the rest of the housing.
