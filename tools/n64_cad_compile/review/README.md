# Controller and console shell review

[CAD compiler](../README.md) · [Qualification](../qualification/README.md) · [Shared inspection path](../qualification/shape/deck_trace.omg) · [Standalone driver](trace.omg)

The [review program](../trace_build.omg) reads a finished shell in binary STL millimetres. For controller inspections use the local coordinate system with Y up and +Z toward the player. Its inspection inputs are the triangle coordinates in their original file order. It needs no face labels, images, board or feature manifest.

## Check the four split port openings

Build the driver as below. Pass the upper and lower case in assembly coordinates, in that order.

```sh
build/trace/n64_deck_trace --ports build/n64_cad_top.stl build/n64_cad_bot.stl
```

The [port survey](../joybus/aperture.omg) samples the rim of each opening on both finished parts. Inspect the fit to the socket and the errors at the original [measurement stations](../joybus/README.md#register-a-split-opening). Compare the complete converted opening and the reduced exterior separately. The source line reports any mutually incompatible station readings. Exit 0 requires both comparisons for every opening. Exit 1 means a comparison failed. Exit 2 indicates an unreadable, incomplete or missing survey. An assembly can pass the stock and clearance checks and still return 1 here.

## Reproduce the archived port readings

Verify the two measurement tables independently of a finished part. The [replay](port_archive.omg) reads the base64 literals of the [archived case halves](../joybus/README.md#separate-the-exterior-from-generated-wall-stock) exactly, without quotes or trailing newlines. From the Nostalgia root, after building the driver, run

```sh
dir=$(mktemp -d)
for half in top bottom
do
  git show "465c0294:consoles/n64/hardware/enclosure/assets/n64_console_${half}_asset.omg" |
    sed -n 's/^    "\([A-Za-z0-9+\/=]*\)"$/\1/p' | tr -d '\n' > "$dir/$half.b64"
done
build/trace/n64_deck_trace --verify-ports "$dir/top.b64" "$dir/bottom.b64"
```

The command checks the SHA-256 digests, preserves the quantized XYZ keys across crease splits, and verifies the supplied source, offset and stitch layout with [Fabrica](https://github.com/CathedralOS/Fabrica/blob/978c9ce/source/geometry/reference/paired_surface.omg). It reuses the [fixture and stations](../joybus/aperture.omg) twice, first with every triangle and then with the verified source range. The source sheets have 392 upper and 319 lower edges incident to more than two triangles. The layout can be verified even though neither input is a reliable solid.

Each line compares 26 positions in order. Indices 0–12 run along the lower lip and 13–25 along the upper. The maximum discrepancy in nanometres describes numerical agreement with the printed table only. Exit 0 requires all 208 readings within the rounding interval of ±0.0005 mm. Exit 1 means a discrepancy, and exit 2 means invalid arguments, input or layout. Success says nothing about the fit of a manufactured case. Run `--ports` separately against the finished STLs.

Run the [station tests](port_archive_test.omg) with `omega build --offline --compare-tests --group PortArchiveTests::run --psi-work-budget 300000000 tools/n64_cad_compile/trace_build.omg`. To check rejection of a swapped or corrupted input on the extracted files, both commands below must return 2.

```sh
build/trace/n64_deck_trace --verify-ports "$dir/bottom.b64" "$dir/top.b64"
{ cat "$dir/top.b64" && printf '\n'; } > "$dir/extra-byte.b64"
build/trace/n64_deck_trace --verify-ports "$dir/extra-byte.b64" "$dir/bottom.b64"
```

## Inspect the rear foot turns

Use [sole_rings.omg](sole_rings.omg) after a raw Gate 14 review. Both
[rear feet](../../../consoles/n64/hardware/enclosure/console/README.md)
roll up to a conical flank and meet the floor at a deliberate corner.
The [drawing](../../../consoles/n64/hardware/enclosure/console/nus001_datums.omg)
specifies the toe, roll and slope. The archived 1–5 mm contours constrain
the outside profile. They do not supply the inside radius.

Run on a fresh binary STL, or replay the unquoted base64 literal from
a packed solid asset. The second path uses the production STL writer
and checks position parity. The input limit for a packed literal is 1 MiB.

```sh
omega build --offline --build-dir build/trace tools/n64_cad_compile/trace_build.omg
build/trace/n64_deck_trace --sole-rings build/n64_cad_bot.stl
dir=$(mktemp -d)
for rev in 17b3b4a7 02e1dbe5
do
  git show "$rev:consoles/n64/hardware/enclosure/assets/n64_console_bottom_asset.omg" |
    sed -n 's/^    "\([A-Za-z0-9+\/=]*\)"$/\1/p' | tr -d '\n' > "$dir/$rev.b64"
done
build/trace/n64_deck_trace --sole-fcad "$dir/17b3b4a7.b64"
build/trace/n64_deck_trace --sole-fcad "$dir/02e1dbe5.b64"
```

The earlier flat floor at `02e1dbe5` returns 1 with all four arcs missing.
The `17b3b4a7` result matches its STL. With the 2.20 mm parallel offset,
[sole.dish](../console/sole.omg) intersects the two planes as follows.

| Surface | Plane Y | Radius | Paired chords | Peak radial departure |
|---|---:|---:|---:|---:|
| Left inside | 7.80 | 13.491 | 21 over 233.925° | 0.065 mm |
| Right inside | 7.80 | 13.491 | 32 over 360° | 0.065 mm |
| Each outside | 5.60 | 14.196 | 32 over 360° | 0.068 mm |

The power sill truncates the left inside circle at X −88.40 and Z −55.10.
Require exact connectivity, ±0.002 mm at the station plane, ≤0.030 mm
at the two trimmed ends, ≤0.075 mm radial departure and ≤0.1° error in
each face and the turn. These are drawing checks. The declared slope
of 1.4 mm radial travel per mm rise predicts 35.538°. The actual chords
project that to 35.669°. The normal separation of the two faceted flanks
is about 2.196 mm.

For the loaded `17b3b4a7` witness, subtract the lower-shell triangle
offset 133674 from scene pair 143141/145696. Lower triangles 9467/12022
share the edge from (−73.46044, 7.80, −48.46044) to (−75.50481, 7.80,
−46.78266). The opposite altitudes are 32.19177 and 7.55947 mm at
fractions 0.784960 and 0.771287 along that edge. Fabrica's raw chord
rise is 3.67747 mm, with 3.66634 mm on a common section. It spans
the plane and the cone. The maximum departure from the circular rim
is a separate reading and may occur on another chord.

Keep both results. Moving the second triangle's opposite point from
Y 3.392106 to 3.000 mm leaves the entire arc paired but fails by a
2.342° angular error. Omitting the first triangle leaves only 20 of
21 chords paired. Neither test exempts other edges from raw review.

## Inspect the console grille on an exported STL

Run these checks from the Nostalgia root with the upper shell in assembly
coordinates. Supply the shell alone. Every triangle participates, including
any material hidden behind a visible lip.

```sh
omega build --offline --build-dir build/trace tools/n64_cad_compile/trace_build.omg
build/trace/n64_deck_trace --grille build/n64_cad_top.stl
build/trace/n64_deck_trace --rims build/n64_cad_top.stl
build/trace/n64_deck_trace --shelf build/n64_cad_top.stl
build/trace/n64_deck_trace --rear-roll build/n64_cad_top.stl
```

For each [archive reading](../console/grille_reference.omg), the first
command looks along −Y at Z = −5 mm and measures the connected interval
of air around that point. Read both limits in `GRILLE_SPAN`. A covered
witness, a missing lip, a rear error of 0.10 mm or more, a front error of
0.80 mm or more or a front RMS of 0.35 mm or more fails the comparison.

The [measurements](../../../consoles/n64/hardware/enclosure/console/README.md)
give nine estimates per side. Both include the central outlet. The last
outer outlet on each side lacks a reliable archive endpoint. The compiler
checks all nineteen apertures against the drawing, gauges their clearance
and inspects the remaining webs, turns and stock separately. Use `--rims` for the
control openings and `--shelf` for the front shelf. Use `--rear-roll` to
measure the [40 rear witnesses](../console/rear/README.md#roll-over-the-rear-corners)
and [72 wall patches](../console/rear/README.md#rear-saddle) on the full STL.
Keep `REAR_ROLL` in the compiler log for angular
coverage on paired edges.

Run `n64_deck_trace --chute build/n64_cad_top.stl` for the
[cartridge opening](../cartridge/opening.omg). It reports the minimum
error shared by the two archives before inspecting the shell. The full
comparison returns nonzero on either failed group, missing observations
or [incompatible references](../../../consoles/n64/hardware/enclosure/console/README.md#game-pak-assumptions).
Replaying both the prior and revised STL exposes opposite failures.

## Compare an assembled shell to a registered archive

Use the two base64 inputs from the `--datums` extraction below. Run
the [paired section review](paired.omg) on each exported half. The
archive hash identifies the half before the STL is opened.

```sh
build/trace/n64_deck_trace --registered "$dir/upper.b64" build/n64_ctrl_upper.stl
build/trace/n64_deck_trace --registered "$dir/lower.b64" build/n64_ctrl_lower.stl
```

1. Decode the 17,999 archive triangles. Apply the lower shell's
   −2.616 mm Y shift first, then the fixed [exterior registration](../controller/deck/registration.md#establish-two-frames)
   for either half. Section the transformed mesh. Applying a roll
   correction to already sampled heights misses lateral movement
   of the step.
2. Read the assembly STL. Probe the seven nominal screw axes and
   the land 1.90 mm to the right of each in board coordinates.
   The upper has a blind pilot above its entrance. The lower has an
   open bore and a seat at the specified Y within 0.01 mm. Without
   this check the upper STL can masquerade as a lower because both
   have very similar outlines.
3. Undo the fixture transformation on the exported vertices. No pose
   or scale is fitted to the candidate. Project maximum Z at |X| =
   55…71 and X = −8…8, one reading per mm. For the upper also measure
   maximum Y at X = ±48…68 every 2 mm, Z = −14…2 every mm. Keep both
   hands. The 48 mm section includes a steep arm of the arch. Height
   error there can amplify a small plan displacement.
4. Read [common and differential error](https://github.com/CathedralOS/Fabrica/tree/06afa88/source/geometry/reference#compare-two-fitted-profiles)
   in mm. Each `at` follows its signed peak and reports the station
   coordinate. Left is first, right second. The centre outline compares
   the same half to its reflection at each signed X. In R42 the upper
   at X = ±56 has 0.277 mm common RMS and 0.213 mm differential RMS.
   At ±48 the common peak reaches +1.989 mm at Z = +2.
5. Read the two `SURFACE` rows below each `DECK` row. For each
   registered source point, [Fabrica](https://github.com/CathedralOS/Fabrica/tree/main/source/geometry/solid_kernel/relations#measure-a-point-against-a-surface)
   finds the nearest point on any triangle of the candidate. These
   distances are unsigned because the STL reader keeps independent
   vertices. Each must be at most the absolute vertical residual plus
   0.00001 mm for numerical error. At the largest distance on each side,
   inspect the returned point, its normal and the zero-based triangle
   index. A nearest point can belong to another feature or to the inner
   skin. Check the location before editing a profile.

On the [revised shell](https://github.com/CathedralOS/Nostalgia/tree/381d310f/tools/n64_cad_compile/controller/deck),
X = 48 and Z = 2 give a +2.688 mm vertical residual but the nearest
triangle is only 0.930 mm away at (47.135, 23.258, 2.327) mm. Its
normal is (−0.929, −0.115, 0.351). The corresponding R42 distance was
also 0.930 mm despite its larger vertical discrepancy of 2.948 mm.
Examine the flank and both parts of the joint before lowering the face.
The 374 distances apply only to these sampled points on the archive.
They do not bound the opposite direction or the rest of the surface.

A final `REGISTERED` line and exit 0 signify a complete comparison.
Ignore partial output on exit 2. Try swapped shells, truncated files,
a missing STL and an extra argument. Each must give 2. This is a
diagnostic. Keep the independent raw frame tests and physical
uncertainty in [qualification](../qualification/README.md).

## Inspect a pair of mating lips

Run the [paired survey](joint.omg) on the exported assembly. It reuses one triangle buffer for both files. Keep the board pose fixed.

```sh
omega build --offline --build-dir build/trace tools/n64_cad_compile/trace_build.omg
build/trace/n64_deck_trace --joint build/n64_ctrl_upper.stl build/n64_ctrl_lower.stl
```

For each hand, find the front edge of the downward land in the grip region at 261 stations from |X| = 23 to 49 mm in 0.1 mm steps. Move 0.5 mm in −Z and cast opposing rays through the full parts to measure the two Y heights. Both probes must hit. [Fabrica](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/reference/joint.omg) measures signed gap, plan turn over a 0.5 mm half-span, and changes of inclination on the two lips and their midpoint over a 0.4 mm half-span. Exit 1 for a gap outside 0.17–0.19 mm, a plan turn above 20° or a change of inclination above 10°. Exit 2 for incomplete input or a missing section.

A trial before the [elevation fit](../controller/deck/registration.md#elevation-across-the-web) held 0.180 mm everywhere. It still failed at X = +25.9 mm with a 13.275° change at the midpoint. The revised right joint peaks at 9.066° at X = +23.8 mm. These readings follow the assembled upper land. The independent drawing-frame study uses the mean outline of both lips and reports slightly different positions. These are local design checks. They do not establish a physically measured tolerance.

## Inspect the joint along each grip

```sh
build/trace/n64_deck_trace --grip-joint build/n64_ctrl_upper.stl build/n64_ctrl_lower.stl
```

Use complete assembled exports. The [same survey](joint.omg) now travels
in +Z along the sides. Find the outer edge of the downward land on the
upper half, then move 0.5 mm toward the center and cast both vertical
probes. The 871 stations per hand span Z = −52 to +35 mm in steps of
0.1 mm. This interval covers the grip from the free end of the shoulder
to the start of the fingertip turn. Apply the gap, angle and exit rules
above to all stations.

`LEFT` and `RIGHT` cover the full interval. `TIP_LEFT` and `TIP_RIGHT`
repeat the calculation over the first 191 stations through Z = −33 mm.
In revision 42 both grips had a 0.180 mm gap throughout. The peak
inclination changes near the shoulder were 6.274° and 5.594°. The higher
peaks of 7.027° and 7.042° at Z = −22.5 mm hid them in the full report.
Read `at_z` in the assembly frame. An exterior survey in the drawing
frame follows a different path along the actual edge of each lip.

As a negative check, pair shells from before and after a change to the
joint height. The surveys must reject the resulting excessive clearance
or overlap even if the two outer profiles agree in plan.

## Inspect the outer bend of a shoulder

Use the same trace executable on each finished shell. For an archived STL already in the exterior frame, select `--drawing-shoulder-rims` instead of undoing the controller pitch twice.

```sh
build/trace/n64_deck_trace --shoulder-rims build/n64_ctrl_upper.stl
build/trace/n64_deck_trace --shoulder-rims build/n64_ctrl_lower.stl
```

The 56 `SIDE` rows sample drawing Z from −18 to −73 mm inclusive. Read Z, left and right outward distances from the centre, left and right Y, then the two zero-based triangle indices. An extreme can jump between faces along an almost vertical wall. Inspect the triangles before attributing a jump in Y to a change in width. Exit 2 on a bad STL or a missing side. Zero indicates a complete survey.

Compare the bend at Z = −38 through −55 mm with the two sides of the same archived half. Preserve the individual measurements and report the RMS difference from the mean half-width. Check both at-rest and held key views separately. Improving this silhouette once opened a line of sight past the outer end of the lever.

The controller form and the [console vent](../../../consoles/n64/hardware/enclosure/console/README.md) both use [Fabrica’s fixed columns](https://github.com/CathedralOS/Fabrica/blob/f49ab74/source/geometry/reference/README.md#sample-a-column-once). Each hit keeps its source triangle. Missing expected material makes the column incomplete.

## Register archived shells against the controller board

This read-only mode uses the [archived FCAD reductions](../controller/README.md#face-and-grip-reference) and the [drill datums](../../../consoles/n64/hardware/board/controller_profile.omg). It does not load a current generated part. Use a checkout with the history of `ee3d767e`. Keep each file as a single base64 string without whitespace. The driver checks SHA-256 before decoding each file.

```sh
omega build --offline --build-dir build/trace tools/n64_cad_compile/trace_build.omg
dir=$(mktemp -d)
for half in upper lower
do
  git show "ee3d767e:consoles/n64/hardware/enclosure/assets/n64_ctrl_${half}_asset.omg" |
    sed -n 's/^    "\([A-Za-z0-9+\/=]*\)"$/\1/p' | tr -d '\n' > "$dir/$half.b64"
done
status=0
build/trace/n64_deck_trace --datums "$dir/upper.b64" "$dir/lower.b64" || status=$?
test "$status" -eq 1
```

The current archive is a negative control. Exit 1 means incomplete evidence for a secondary fit. Missing, swapped, edited or extra inputs and a missing primary registration exit 2. Exit 0 would establish coverage only. [Registration](registration.omg) prints the raw post fit first, then independent features in mechanical X,Y,Z. The two drift terms are millimetres per metre of Y. See [the registration study](../controller/deck/registration.md#check-the-mechanical-frame) for limits, feature order and rejected evidence.

## Controller assembly coordinates

Controller exports use the **mechanical assembly frame**. The driver
checks file identity on the original bytes, then projects each vertex
once through the [fixed inverse registration](../controller/fixture.omg)
before measuring the drawing sections. Face numbers and winding stay
unchanged. The printed `FRAME` identifies the input. No shape fitting
or frame selection based on test results is permitted.

Pinned r2 and r5 controls already use the drawing frame, including
when supplied as candidates. Candidate limits still apply. Use
`--drawing-form upper.stl` or `--drawing-roots lower.stl` for other
pre-registration archives. The console commands `--grille`, `--rims`, `--shelf` and `--rear-roll`
do not apply the controller transform.

## Inspect the grip roots

```sh
omega build --offline --build-dir build/trace tools/n64_cad_compile/trace_build.omg
build/trace/n64_deck_trace --roots build/n64_ctrl_lower.stl
build/trace/n64_deck_trace --adjust base.stl trial-a.stl trial-b.stl
```

The [root survey](../qualification/shape/roots.omg) compares the minimum Y at each of 13 X × 9 Z positions on both sides with the mirrored archive mean. Move the archived lower down 2.616 mm to register its rim to the upper with the planned parting gap. The mean removes first-order roll. These are vertical discrepancies even on steep flanks. A missing section or invalid STL exits 2. A complete survey above 1 mm RMS or 2 mm maximum exits 1. This screen alone cannot qualify the housing.

For a negative control, compile the lower at `b1b58a7c` and pass it to `--drawing-roots`. Its palm test passes. The independent survey returns 4.735 mm RMS and 9.513 mm peak near X = 45.5 and Z = −2.5.

For a trial, begin with a baseline and produce two further lower STLs, each with one independent parameter or group changed by its full permitted step. Keep all other dimensions and the assembly frame fixed. Use the baseline first, then the two variants. The [bounded fit](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/reference/adjustment.omg) reports the fraction of each step to add to the original controls and the predicted RMS. The fractions may be negative. Duplicate or missing directions exit 2. Always rebuild and run the complete assembly. The solver only sees these samples. A trial here reached 0.821 mm RMS yet formed a 38.7° crease and was rejected.

## Run the regression

Run from the Nostalgia root with the [project toolchain](../README.md#toolchain). Use the original `n64_ctrl_upper.stl` from the NUS-005.r2 package or reproduce the historical file as follows. These commands isolate both historical source trees in a fresh temporary directory.

```sh
base=$(mktemp -d)
mkdir "$base/Nostalgia" "$base/Fabrica"
git archive 56ea6663 -- tools/n64_cad_compile consoles/n64/core consoles/n64/hardware | tar -x -C "$base/Nostalgia"
git -C ../Fabrica archive fe6e231 -- source | tar -x -C "$base/Fabrica"
ln -s "$PWD/../Silicon" "$base/Silicon"
(
  cd "$base/Nostalgia" &&
  omega build --offline --build-dir build/compiler tools/n64_cad_compile/build.omg &&
  build/compiler/n64_cad_compile controller
)
old="$base/Nostalgia/build/n64_ctrl_upper.stl"
```

Build the [current controller](../README.md#regenerate-and-inspect) into `build/n64_ctrl_upper.stl`, or supply an existing candidate. The review tool is independent of the generator.

```sh
omega build --offline --build-dir build/trace tools/n64_cad_compile/trace_build.omg
status=0
build/trace/n64_deck_trace "$old" || status=$?
test "$status" -eq 1
build/trace/n64_deck_trace "$old" build/n64_ctrl_upper.stl
```

Two files select regression mode. The first must match SHA-256 `097d8102787d27d37c5b156ff50652f4d00dc37cf6074acaf1192df6398cf9c7`. The program requires that its ledge pass 60 mm on each side, then fail before reaching the rim. Both returns must also fail the drop and change-in-slope requirements. The second file must pass all four traces. With only one argument the program checks that file as a candidate. Consequently the historical file alone must exit 1. A malformed input, a different control digest or an invalid evaluation exits 2. The capacity is 65,536 triangles.

## Check the complete form

Use the [sampled screen](../qualification/shape/front.omg) on the same anonymous triangles. The two negative controls deliberately have different reach outcomes. Keep `old` from above and supply the r5 STL, or rebuild r5 in a second directory.

```sh
base5=$(mktemp -d)
mkdir "$base5/Nostalgia" "$base5/Fabrica"
git archive 4459a73b -- tools/n64_cad_compile consoles/n64/core consoles/n64/hardware | tar -x -C "$base5/Nostalgia"
git -C ../Fabrica archive 07ebe4b -- source | tar -x -C "$base5/Fabrica"
ln -s "$PWD/../Silicon" "$base5/Silicon"
(
  cd "$base5/Nostalgia" &&
  omega build --offline --build-dir build/compiler tools/n64_cad_compile/build.omg &&
  build/compiler/n64_cad_compile controller
)
r5="$base5/Nostalgia/build/n64_ctrl_upper.stl"

trace=build/trace/n64_deck_trace
"$trace" --reject-r2 "$old" &&
"$trace" --reject-r5 "$r5" &&
"$trace" --form build/n64_ctrl_upper.stl
```

The negative tests pin the original file digests, including SHA-256 `b4d2e5798b2c5be763746b5231c26240160bd70642616c0c8cb4a230a630d462` for r5. Both require peak and arch failures on **each** side. r2 must also lose both ledges and both returns. r5 must keep all four. Invalid or missing measurements cannot satisfy a negative test.

`--form` requires reach and shape. It exits 1 on either negative control. It also rejects the connected section loft in Nostalgia `8fca3c17`, which passes the lip profile but still has bowed arch walls. Exit 2 indicates invalid input or an incomplete measurement. The bare one- and two-path commands retain the reach-only behaviour.

## Front ledges

The [Fabrica inspector](https://github.com/CathedralOS/Fabrica/blob/main/source/design/metrology/README.md#continuous-step-reach) measures the continuous vertical drop between two rails 4 mm apart in Z, from |X| = 36 to 74.25 mm. Both follow the bend, with the deck toward the cord and foot toward the player. The minimum drop tapers from 3.00 to 0.11 mm as the deck turns. At Z = −24 mm the outermost side can lie at most 4.00 mm beyond the uninterrupted reach. These engineering limits allow a corner radius. They require independent physical validation.

[Report](../qualification/README.md) check 6300 records the least margin's actual and required drop, with deck and foot faces. Check 6301 measures the longest interruption along |X|. Check 6302 measures the remaining distance to the rim and identifies its supporting triangle. All three apply to left and right features 22 and 23. Values below are rounded after evaluation.

| NUS-005.r2 | Uninterrupted | Rim | Shortfall | Interruption | Terminal drop |
| --- | ---: | ---: | ---: | ---: | ---: |
| Left | 67.022 | 77.990 | 10.968 | 7.228 | −0.266 |
| Right | 66.923 | 77.991 | 11.068 | 7.327 | −0.266 |

For the labelled counterexample, use Nostalgia `656974ed` with only `controller/terraces.omg` restored from `56ea6663`. This pairs the last independent pads with the continuous-face checks while retaining the r2 fasteners. `controller` must stop at `DECK_INCOMPLETE` with exit 2 before writing the upper shell. `qualify` reproduces the r2 upper digest above. In that report 15 of the 17 checks in 6300–6306 and 6310–6311 fail. Only the two terminal side-to-rim distances pass because the probe paths are near the rim even where the actual step has vanished. All 17 pass on r5. The independent archival comparisons in 6307 still fail.

The historical solid satisfied the local height checks at 36, 48 and 60 mm. Its outer drop reverses sign before the end. Keep the [geometry checks](../controller/README.md) and full qualification alongside this review. The rail test alone cannot establish a connected sharp edge or physical fidelity.

## Section shape

`SCOPE reach only` identifies what a passing exit status establishes. Each `ADVISORY` row reports the shape across one fixed X section on the left or right. In that mode the readings do not affect exit status. In `--form` mode and the production compiler these sections screen out a cliff. No 0.5 mm interval may carry more than half the 4 mm drop. All distances are in millimetres.

The driver takes the greatest Y on the finished mesh every 0.125 mm along Z from `center_z − 2` to `center_z + 2`. The four centers lie on that sampling grid near the front break. [Fabrica](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/reference/README.md#measure-a-local-drop) compares the initial and final heights (`drop_4mm`) to the largest fall across any four intervals (`peak_0.5mm`). The output includes the midpoint of that steepest span and its share of the full drop. A missing or invalid section has no measurement. A nonpositive total has no percentage.

| Absolute X | Center Z | r2 peak share L / R | r5 peak share L / R |
| ---: | ---: | ---: | ---: |
| 48 | −4.625 | 80.07% / 80.07% | 79.95% / 79.95% |
| 52 | −5.125 | 78.46% / 78.46% | 78.34% / 78.34% |
| 56 | −5.875 | 74.31% / 74.31% | 73.48% / 73.48% |
| 60 | −7.250 | 69.03% / 69.03% | 70.73% / 70.70% |

The r5 return passes the reach regression. Its front lip remains almost as abrupt as r2. At X = ±52 the r5 shell drops 5.55 mm in total, including 4.35 mm in one 0.5 mm span. A separate comparison to the [historical upper](../controller/README.md) at `ee3d767e` found total drops of 5.40 and 5.34 mm with local peaks of 1.44 and 1.50 mm. The endpoint drops alone hide that difference.

For that experiment the archive was aligned in X and Z by a least-squares rigid fit of the eight projected openings for the D-pad, Start, A, B and four C buttons. Opening centroids used a 0.5 mm X by 0.125 mm Z grid, with an RMS fit residual of 0.253 mm. This alignment applies only to that comparison. The CLI uses the supplied coordinates directly. The archive is uncalibrated, the two sides differ and the sample grid can miss narrow features. Measure independent donor sections before specifying tolerances.

## Front arch

The `BEND` lines in `--form` report the maximum depth and signed-rise
errors from [27 transverse chords per side](../qualification/shape/README.md#measure-the-front-arches).
To test the old shape, build `controller` in a separate checkout at
`16b6e436`. Keep the resulting `build/n64_ctrl_upper.stl` outside the
current build tree. Its SHA-256 is
`66b8d60a51ef0c9d1bf9fbda1c09620d08cfdceefeb1e1627c1e08ad3fc4f342`.
Run the current trace executable with `--form` on that file. Expect
exit 1 and `BEND depth_mm=0.852 rise_mm=0.187 FAIL` on both sides
even though the older peak and arch checks pass. Run again on the
current upper and require exit 0. A missing measurement exits 2.

The sharp return at the grip and the near-straight front wall between the grips are different joins. An earlier 18° crease requirement all the way to X = ±35 mm encouraged a second visible ridge on the wall. In a registered section at X = 40 the archival front edge runs from about Z = −2.0 at Y = 28 to −3.1 at Y = 34. The r5 wall spans about −1.1 to −3.7 there. The revised tagged crease test starts where each wing joins that wall at |X| = 47–49. The uninterrupted drop check still begins at 36.

At |X| = 33, 37.5 and 41.5, take the largest Z at 0.5 mm steps from Y = 28 through 34. Measure the backward lean of the end-to-end chord from vertical, and the largest absolute difference in Z from that chord. All six profiles must be present. The design calls for 5–18° of lean and at most 0.25 mm of bow. These are shape choices. They do not estimate a process tolerance or bound unsampled structure.

| Surface | Lean across both sides | Maximum bow |
| --- | ---: | ---: |
| Registered historic upper, no Y correction | 9.78–11.15° | 0.027 mm |
| r2 | 18.74–27.15° | 1.071 mm |
| r5 | 18.72–27.14° | 1.072 mm |
| Section loft at `8fca3c17` | 14.44–18.06° | 0.475 mm |
| First loft with a straight front wall | 7.89–13.07° | 0.137 mm |

The historical fit has a left-to-right height bias. Repeating the experiment after shifting the Y windows by approximately −0.024 X gives 9.88–11.15° lean and 0.037 mm maximum bow. Both are comparisons to a processed, uncalibrated archive.

## Side returns

From Z = −21 to −29 mm the direction of the ledge changes. The [return check](https://github.com/CathedralOS/Fabrica/blob/main/source/design/metrology/README.md#trace-a-return-along-a-side-wall) now follows the corner toward the cord. At each Z it compares the heights on three rails 1 mm apart along X. It requires a drop of at least 0.72 mm between deck and foot and at least 0.22 mm more drop than in the preceding millimetre on the deck. A sloped grip alone can give a large drop while showing little change in slope.

The [path](../qualification/shape/deck_trace.omg) declares five centre positions. At a narrower station the path moves inward to leave at least 0.15 mm from the foot to the projected rim. The inspector interpolates the three rails between knots and tests all intervals of the mesh. At Z = −29 the centre must end within 1.8 mm of the side.

| Side check | Inspection |
| --- | --- |
| 6303 | Minimum transverse drop, with deck and foot faces |
| 6304 | Longest interruption of drop, excess or support along Z |
| 6305 | Remaining lateral distance to the outer rim at the terminal station |
| 6306 | Minimum excess drop, with deck and inboard faces |
| 6307 | Worst absolute rim displacement across the five historical stations |

| Mesh | Minimum drop L / R | Minimum excess L / R | Interruption L / R | Terminal gap L / R |
| --- | ---: | ---: | ---: | ---: |
| Archive at `ee3d767e` | 0.825 / 0.991 | 0.286 / 0.539 | 0 / 0 | 0.650 / 0.650 |
| NUS-005.r2 | 0.356 / 0.356 | 0.031 / 0.031 | 6.469 / 6.469 | 1.553 / 1.555 |
| NUS-005.r3 `703b1d39` | 2.097 / 2.097 | 1.570 / 1.571 | 0 / 0 | 1.520 / 1.529 |
| NUS-005.r5 `b4d2e579` | 1.006 / 1.006 | 0.480 / 0.480 | 0 / 0 | 1.598 / 1.605 |

The SHA-256 prefix identifies the reviewed STL. The revised upper also reaches 74.25 mm on both front traces with zero interruption. Reducing the shoulder depression from 1.90 to 0.82 mm brought the return closer to the archived slope and eliminated two regions of [internal crossing](../qualification/shape/README.md). This test enforces a minimum and cannot establish that the slope is an accurate match.

## Historical rim comparison

For the five stations, measure the archived upper as in [metrology.omg](../qualification/shape/metrology.omg). At each fixed Z take the largest outward X over all Y, separately for the left and right. Preserve the original asymmetry. The historical scan derivative supplied some design inputs and has no calibrated uncertainty.

The default standalone exit code covers the front and return traces. It prints the archived rim residuals separately. Full qualification records them under code 6307 with a 0.65 mm regression limit. The revised upper still exceeds that limit by a wide margin. At Z = −27 the left and right rims project 2.387 and 2.466 mm farther out than the archived profiles. Verify these widths and corner sections on independently registered hardware.

## Inspect the accessory wall on the finished lower

Supply only the NUS-005 lower housing in its assembly frame. Keep the
controller in millimetres. This check has no adjustable alignment.

```sh
omega build --offline --build-dir build/trace tools/n64_cad_compile/trace_build.omg
build/trace/n64_deck_trace --receiver build/n64_ctrl_lower.stl
```

The [same section test](../qualification/shape/receiver.omg) also runs
in the CAD compiler. Read the worst absolute error, RMS error, reverse step
and maximum half-millimetre fall in `RECEIVER_WALL`. An incomplete section
or an out-of-bounds measurement exits 1. A malformed STL exits 2.
