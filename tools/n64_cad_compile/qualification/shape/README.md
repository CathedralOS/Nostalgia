# Finished controller surfaces

[Qualification](../README.md) · [Construction](../../controller/README.md) · [STL regression](../../review/README.md)

Start from the model that will be exported. Y is up and positive Z points toward the player. Use the zero-based triangle indices from the binary STL. Labels come from the manifest bound to that file.

| Question | Code | Measurement |
| --- | --- | --- |
| Did the cutter or formed panel survive? | [features.omg](features.omg) | Required operation roles per part and feature |
| Do both sides belong to one control surface? | [deck.omg](deck.omg) | Orientation, common component, continuous seam and anchor coverage |
| Where does the step disappear? | [deck_trace.omg](deck_trace.omg) | Continuous drop on front rails and curvature on side returns, independent of labels |
| Is the offset locally folded? | [separation.omg](separation.omg) | Unresolved pairs on the upper, lower, rocker and machining blank |
| How far does the model depart from the archive? | [metrology.omg](metrology.omg) | Fixed sections and projected silhouettes in the original coordinate system |

## Why a paired mesh can still fail

The earlier upper had a closed, paired surface. The 1.90 mm shoulder depression still let the inner offset cross itself at both outer grips. On NUS-005.r3, nine non-neighbor pairs on each side had strict interior crossings. For example, faces 14169 and 14181 crossed near (−76.555, 23.314, −6.810) mm. The mirrored crossing lay at positive X. NUS-005.r4 had the same problem with different face numbers. Reducing the shoulder depression before offsetting preserved the break at both returns and removed these crossings.

Check 6320 uses Fabrica's [separation query](https://github.com/CathedralOS/Fabrica/tree/main/source/geometry/solid_kernel/relations) on every pair without a common vertex index. Its value counts pairs with no positive separating bound. The sample field counts pairs needing triangle tests after spatial pruning. A near-zero bound can also mean contact or numerical uncertainty. The search cap of 0.000001 mm is a computational parameter. Pairs sharing a vertex are outside this screen. A zero count cannot certify all possible folds.

Builds of `controller` and `all` stop on incomplete deck coverage or an invalid or unresolved pair screen. Use `qualify` for a diagnostic export with the limiting faces. A successfully written diagnostic is still subject to the verdict in the report.

## Wall bounds

Checks 6321–6323 compare the exterior deck to the interior panel, the exterior deck to unlabelled cavity faces, and the interior panel to unlabelled outer faces. These three searches cap at 2.5 mm. Check 6324 compares unlabelled outer and cavity triangles of each finished shell up to 1.8 mm. It excludes the parting band that joins the two skins. The limit comes from the proposed PA12 profile. Reported XYZ locates the first face by its centroid. Inspect both triangles in the witness. The distance bounds cover selected triangle sets. They exclude other labelled features such as button wells, and do not replace a full wall, stress or process qualification.
