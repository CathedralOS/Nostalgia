# NUS-005 controller shell

Run the [CAD compiler](../main.omg) with argument `controller` from the Nostalgia root. The parent [controller compiler](../controller_compile.omg) owns the build order. Runtime assets and STL exports use millimeters from the same finished solid.

| Input | Responsibility |
| --- | --- |
| [Upper cage](upper_cage.omg) and [lower cage](lower_cage.omg) | Editable controls derived from revision `d047fe99`. One 124-quad disk has 105 interior controls and a 40-point cyclic rim. The back supplies the other 105 interior stations. The source scans, metrology and license for external manufacture require independent confirmation. |
| [Switch centers](../../../consoles/n64/hardware/board/controller_buttons.omg) | CFS8120-200010-00 button placement. Controller Z is the negative of face Y. |
| [Fastener datums](../../../consoles/n64/hardware/enclosure/controller/fasteners.omg) and [fastener stack](fastener_stack.omg) with [axial probes](../axial.omg) | Seven coaxial receivers, driver recesses, bearing faces, and shank paths. H1 and H6 clamp the board. H2 and H7 locate it. |
| [Socket wall and collar](pak_bay.omg), [Pak datums](../../../consoles/n64/hardware/enclosure/controller/pak_datums.omg) | J1 tongue and socket positions, cartridge opening and cap. |
| [Stick and trigger](../../../consoles/n64/hardware/enclosure/controller/stick_mount.omg) | Upper gate counterbore, gate support, rear aperture and switch axis. |
| [D-pad](dpad.omg) | Directional rocker, thumb well and arrow tooling, swept travel bound, twelve edge checks and eight diagonal checks. |
| [L/R motion and stock](shoulder/README.md) | Moving solids, pin sockets, pocket relief and motion checks. |
| [Shoulder stations](shoulders.omg) | Joint rim alignment, tangent ordering and clearances at the board corners. |
| [Deck sections](deck/README.md) | Continuous face, curved grip returns, raised spine, matching inner surfaces and grip stations. |
| [Face wells](face_wells.omg) | Surface-following D-pad dish, START recess and interrupted C-key groove. |
| [Feature checks](feature_checks.omg) | Require each cut or addition to change volume in the expected direction by more than 1 mm³. Check each batch against its expected Euler characteristic. Inspect [reverse camber on the upper grips](deck/README.md#transverse-camber-between-the-knuckles). |

## Closing the shells

Both halves use the same curved 16 × 16 cell parting surface. [Fabrica's split](https://github.com/CathedralOS/Fabrica/blob/main/source/platform/headless/solid/parting.omg) builds the step from the unsplit stock. The nominal wall is 1.80 mm, rising to 2.68 mm within 1.40 mm of the seam and tapering back over the next 2.80 mm. The two side offsets are 1.20 and 1.42 mm. A 0.70 mm step with a 0.18 mm axial gap gives a nominal engagement of 0.52 mm. These are design values. Check the local wall and running clearances on the finished meshes.

Feature 53 must survive on both sides. The compiler tests axial closure over the last 3 mm to 0.001 mm before post contact, checking seats separately. The old butt joint exposed the main controller board from a low rear angle in the isolated `visibility` run. Verify the assembled housing, the corner behind each lever and both board reports after changing any rim station. This does not prove dust or moisture sealing.

[The blank](blank.omg) uses [paired.close](https://github.com/CathedralOS/Fabrica/blob/64479f22/source/geometry/subd/paired.omg) to share the rim and reverse the face winding on the back. The lower interior stations include the historical +2.8965 mm Y translation. The shared rim records the old midpoint once. Before merging the control nets, the two input rims differed by 3.129 mm RMS and up to 7.978 mm after translation. These are coarse control differences, not a physical seam measurement. Changing one station no longer translates the opposite grip. The [shoulder layout](shoulders.omg) still adjusts the common rim and orders the two tangent rows before subdivision.

Keep double precision through the fit. Rounding the recorded coordinates to five decimal places changed triangle ordering after downstream booleans. The original doubles reproduce all 78 outputs from [the two-disk compiler](https://github.com/CathedralOS/Nostalgia/tree/581843bb/tools/n64_cad_compile) with the same kernel. Extra digits preserve reproducibility. They do not establish measurement accuracy.

The grip cut follows [independent section fits](deck/README.md#parting-through-the-arches). The cage keeps the upper and lower tangent rows near the common rim in plan. The cut height alone cannot change where the outside of either grip rolls over. Refit the tangent rows and verify the offsets together. The rear station leaves clearance for the two extreme corners of the controller PCB. Keep the archived sections and the board frame fixed during review.

## Inspect the continuous deck

The upper uses a [shared boundary loft](deck/README.md) in place of the subdivided crown and bevel. The center panel runs continuously across the stick and rolls into the side grips. Crown, lip, wings and sidewalls meet by sharing vertices. The corresponding cavity joins the inside tangent loop. The nominal 2.16 mm plan inset and 2.02 mm crown allowance are forming inputs. Local wall thickness varies with surface slope and the remaining cuts.

The finished [surface checks](../qualification/shape/deck.omg) trace a connected upward-facing patch between the side returns. Each deck-to-grip seam must travel continuously from the wing root at 47–49 mm to within 0.30 mm of the finished rim at Z = −27, with at least 18° of dihedral. The [qualification report](../qualification/shape/README.md) also retains the fixed 75.85 mm target for historical comparison. A separate [trace](../review/README.md) measures the actual step from anonymous STL triangles, including holes and changes of slope between stations. The [front profiles](../qualification/shape/front.omg) check the straight walls between the grips and the steepest part of the lip roll. The ordinary controller and all builds stop before writing new controller assets on failure. Qualification mode retains failed candidates and measurements for diagnosis.

The [shape report](../qualification/shape/README.md) checks for non-neighbor crossings after every Boolean is complete. It also bounds the distance between selected opposing surfaces. A 1.90 mm shoulder depression introduced 18 inner wall crossings despite passing the deck and manifold checks. The r5 reduction to 0.82 mm resolved all 18. The loft supersedes this depression. Reducing the 78.8 mm outer station to 78.2 or 77.6 mm instead left the outer panel unsupported. The [new wall sections](deck/README.md#outboard-wall-and-landing) change the crest, knuckle, tangent rows and shared rim together.

### Limits of the r5 construction

The r5 panel combined product dimensions with the method that generated the surface. The last two rails were 0.36 mm apart and differed by 4.75 mm in commanded drop. A height clamp and the union with the depressed grip determined the exposed result. At X = ±52 mm the exported shell drops 5.55 mm across 4 mm. Its steepest 0.5 mm accounts for 4.35 mm of that drop. See [the section review](../review/README.md) for how to measure it. A continuous ledge can still have the wrong profile.

A disposable run changed only the crown's outer coefficient from 1.82 to 3.00. The minimum return drop went from 1.006 to 2.106 mm on both sides. All 17 reach, bend and connectivity checks still passed and both archive rim errors remained unchanged. These checks detect missing geometry and interruptions. They cannot select a transition radius or a grip contour.

Keep the revision, registered sections, intended edges and allowed error in the product. Fabrica now supplies the [section and stitching operations](https://github.com/CathedralOS/Fabrica/tree/main/source/geometry/solid_kernel/sections). Check both the exterior and interior for folds. Reserve other sections for independent inspection. Do not infer a production tolerance from the historic FCAD.

## Shape constraints

The two original fits disagree near the grip tips. After aligning the mean rim height, one corresponding pair of rows was reversed across the parting plane. At the right grip the upper tangent point sat at 10.257 mm and its lower neighbor at 10.4895 mm. The exterior appeared closed while an inward offset folded over itself. The compiler now orders those rows around the shared rim before subdivision. The 2.30 mm minimum constrains the control rows. Measure the resulting wall thickness independently.

The independently fitted shoulder surface also intersected the side edges of the 140 × 60 mm PCB. [The shoulder alignment](shoulders.omg) constrains both halves at the shoulder stations. The outer and rear stations are fitted together around the full donor outline. Check both the rear wing at X = 68.5, Z = −44.5 and the transition to the long board edge. A [common arch](deck/README.md#cord-arch) carries the lip and tangent rows across the 50 mm rear board edge. The nominal 1.80 mm cavity offset follows this profile. Check the [finished clearances](../qualification/joints/README.md#pcb-perimeter) after all cuts. These changes deliberately modify the archived fit. Recheck shape against the actual target revision before cutting tooling.

The retired shoulder buttons had a 24.5 mm inner radius. An earlier 25.4 mm pocket radius cut through the parting surface and left two detached slivers at X ≈ ±53 mm, Z ≈ −56 mm. The r5 24 mm radius pocket extended beyond the rounded ends of the buttons. Check that every finished half has a single connected surface. A closed mesh with correctly paired edges alone can still contain several detached parts.

### Rear openings

The [swinging keys](shoulder/README.md) replace the failed r5 geometry below.

In [1add206d](https://github.com/CathedralOS/Nostalgia/commit/1add206dbbfe6019289bb824074010ae467f0275) the uniform cap top dropped from 24.4 to 21.9 mm to clear the bottom of the PCB at 22.4 mm. The independent [pocket cutter](../controller_compile.omg) moved its ceiling from 24.4 to 24.8 mm. The nominal 2.9 mm difference is between tool and cap. The roof varies across the actual shell and is absent above part of the crescent. At X = +50 mm and Y = 23.2 mm a ray from the rear first hits the board at Z = −53.47 mm.

Only 9.26 of 179.57 mm² of the [static cap](https://github.com/CathedralOS/Nostalgia/blob/4459a73b/consoles/n64/hardware/enclosure/controller/n64_controller_controls.omg) top projects under the nominal PCB on each side. That overlap needs clearance. Raising the whole cap would drive it into the board. The [rear sightline test](../../../apps/workbench/nus001/README.md#investigate-a-failed-scene-check) targets the two sloping PCB edges at rest.

Continue by measuring the switch assembly, return force and hard stops against a physical donor.

## Face and grip reference

The archived scan-derived FCAD upper at `ee3d767e:consoles/n64/hardware/enclosure/assets/n64_ctrl_upper_asset.omg` supplies section heights and break lines. Its header names `N64_Controller_front_mm.stl` from Thingiverse 5859650. The archive is a processed, approximate fit with left-right differences. Only section parameters and the editable cages enter the compiler. The grip profile is symmetrized. The inner ledges are authored around the board and switches. Check both sides of any donor independently.

A smooth subdivision surface used alone spread a sharp height drop across the grips. A fixed tilted plane for the D-pad dish could skim a corner of the face, and the combined volume change from two cutters could hide a missing ring. The compiler now forms both sides of the panel before hollowing. It samples the actual upper skin for the control cutters. After the bores and final mesh cleanup it rechecks twelve diagonal recess depths against the same pre-cut positions. Eight local sections test the grip ledges at X = ±36, ±48 and ±60 and both sides of the central spine. At X = ±48, r5 dropped about 6.16 mm between Z = −6.65 and −2.65. These local sections pass on the obsolete NUS-005.r2 shell, which loses its ledges before the returns. Require the separate deck checks as well. Physical agreement with tooling is unverified.

## Prototype joints

The [qualification driver](../qualification/README.md) measures the posts and binds the two board files to the same candidate. The lower post diameter is 7.80 mm. A 6.60 mm version left only 0.714 mm between the head cut and a post flat. The current conservative section is 1.311 mm. A 7.50 mm trial left about 0.011 mm beyond the proposed print margin. Enlarging the shoulder increases potential sink in a molded version. The seven screw axes stay fixed. The two board receivers grow to Ø7.00 and end on the PCB upper face.

The nominal screw is a 2.5 × 12 mm screw with a 4.5 mm head. The lower shell includes 5.14 mm diameter counterbores and 3.20 mm diameter shank clearances. The upper receiver has a 2.1 mm pilot, ending 0.9 mm beyond the nominal tip. Pilot, head and thread dimensions require a sample screw and a pull-out test in the chosen material. H1 and H6 pass only the screws in Ø4.80 holes. The board contacts the shoulders at Y = 22.40 and 24.00 mm. Their head seats move to Y = 16.80 to maintain engagement and enclose the mouths. The other five pairs of posts contact one another directly.

H2 and H7 locate the board independently on two short pins from the lower half. The viewer and export CLI show the finished part. For the PA12 experiment, qualify the [oversize blank and machined pins](../qualification/joints/README.md) before fit testing. Printing the finished pin diameters directly can jam the board.

Each post root samples the original wall through its center and 32 radial stations, then extends into the wall before union. Rotating the triangulation of consecutive cutters prevents coincident radial edges. The finished shells must pass axial and eight-sector probes for the shaft, bearing surface, pilot and shoulder. Each face control and the Pak connector must also have a clear centerline. The volume test applies to a whole batch. Inspect each relief separately when the cutter layout changes.

If a final shell or blank fails finishing, inspect `FINISH_FAILED` in the compiler log. Multiple closed components can leave zero open edges. The [diagnostic](../qualification/shape/separation.omg) reports the smallest component's bounds in millimetres and a zero-based face number when the halfedge table is usable. Check the Boolean stock in those coordinates. An earlier sleeve left a sealed void smaller than 0.6 mm in two directions inside the rear left corner.

## Controller Pak sleeve

The [receiver](pak_bay.omg) shares the [NUS-004 insertion frame](../pak/README.md). Inspect the [empty sleeve in the rear view](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/5.jpg) for the flaring sides, finger opening and wall running into the cable seat. The cable itself was modified on that specimen. All sizes here are design proposals or measurements of our solids.

In the lower shell at revision `24c2534a`, the rear depth at X = 24 changed from 73.30 to 71.18 mm between Y = 13.49 and 13.60. A straight socket ran into the sloping skin and left a shelf. To recover the shoulder, use the existing shell at Y = 16 as a guide. At X = 5.5, 15 and 24 its depths are 75.18, 74.69 and 72.46 mm. The [formed crown](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/solid_kernel/sections/README.md) follows that section into a 63.8 mm wide root. The mouth steps down to 57.6 mm. The finished root must change less than 0.10 mm across the old shelf on each flank.

The mouth slopes 0.24 mm in Y per mm in Z. A longitudinal section at X = +27 in the archived lower mesh (`ee3d767e`) gives Y ≈ −24.06, −22.42 and −21.30 mm at Z = −54, −48 and −44 mm. At X = −28 the same readings are about −22.45, −20.88 and −19.94. The inclination is evident on both sides but registration and the exact intercept remain uncertain. Use a symmetric incline through Y = −23.60 at Z = −54.50. Ease it into the outer wall and keep the J1 floor level. At X = 0.319 ± 27.7 the finished lip must reach Y = −22.04 and −25.16 at Z = −48 and −61.

The larger straight cartridge needs more depth than that archive. At X = 22, Y = −20 the old rear reaches Z ≈ −63.09, compared with −71.07 here. The old inner wall there runs near Z = −58.81, crossing the proposed card location. Reassess the entire socket and insertion direction with a physical cartridge before reducing that depth. The archive is a comparative mesh and does not certify interchangeability.

The joint now reaches Y = 16.70. Cut the relief for the [cord retainer](controls/README.md#controller-cord-capture) on the cable centreline, 0.319 mm left of the connector. Its rear limit follows the boot’s inner stop. Fuse the receiver before boring the cord exit. The pocket behind the floor removes 9,890 mm³ before cutting the 38 × 9.2 mm J1 opening. The floor must measure 2.40 ± 0.02 mm at both probes. A conical cutter opens the finger grip through the rim. Check the centre and both cheeks on the finished shell.

Read `PAK_BAY` during a controller build. The minimum signed exterior setback is about 0.127 mm over 5.8 mm, above the 1° target. For an inclined run the draft test uses the largest endpoint separation over the projected profiles, with a further allowance for the sloping plane. The pocket also requires 1°. Before cutting the scoop, the entry lip and collar ledge measure at least 1.14 and 1.36 mm in their section planes. These checks cover discrete draw profiles. The straight internal guides, blend into the grip, cut surfaces, retained thickness near the cord and potential sinks still need process review. In the paired-shell draw survey the incline reduced low-draft area from 9,547 to 9,365 mm², while projected blocked area increased from 269.9 to 274.3 mm². The lower had 3,406 blocked face samples in that survey.

`PAK_INSERTION` compares swept sections against the completed lower shell. The carrier requires more than 0.25 mm and the tongue including contact plating requires more than 1 mm. Stop the collar 0.01 mm before seating and check for loss of clearance with 0.05 mm overtravel. Verify the stop plane independently on both sides. These checks cover a straight, aligned insertion into the sleeve. Check connector pressure, board registration and tolerance extremes separately.

### Where the sleeve meets the shoulder

Compare both halves of the joint. The flared outside of the receiver
opens toward −Y. Its continuation *inside* the shell must release
toward +Y. In the former design the continuation grew wider inside
the shell. At X = −31.301, Z = −49.391 the finished lower had two
separate bands of stock at Y = 11.497–13.410 and 16.250–16.700 mm.
The intervening 2.840 mm is the height of a trapped air gap. The
overhang only spanned about 0.20 mm in X.

This was already present before the grip update. The 96 equal-area
strata in [Fabrica](https://github.com/CathedralOS/Fabrica/blob/main/source/design/process/surface.omg)
moved with the triangulation. Replaying all seven blocked columns
from `59bef6f1` and `413a1993` in both STLs gave the same crossings
to 0.001 mm. Both had 177 blocked face centers and 15.39 mm² of
projected blockage on feature 12, despite three versus four blocked
rays in the lower shell. Other trapped columns include the shoulder
return, rear legend recess and cord bore.

[Trim each flank](pak_bay.omg) before joining the receiver to the
shell. The tools narrow by 0.27 mm per side over 10 mm of travel.
Their inside edges follow the change in shoulder height along Z.
Keep both 1° tool checks. Splitting the entire profile on one inclined
plane instead cleared the two side bands but raised total lower projected
blockage to 278.70 mm², adding an obstruction around the rear corner.

Run [controller qualification](../qualification/README.md) and look for
`PAK_FLANK filled_columns=450`. At Z = −47.2 through −55.2 in 1 mm
steps, sample both sides at 30.83 through 32.03 mm from X = 0.319
every 0.05 mm. On each column the first material interval must reach
both surface extrema within 0.005 mm. Check for the top of the sleeve
at the inboard end and the exposed shoulder floor at the outboard end.
The old lower splits 87 of these columns. To repeat the negative
control, restore the old build of the sleeve in `pak_bay.omg` while
retaining `junction` and its caller. The first failure is at
X = −31.211, Z = −47.200. The revised lower clears all 450.

The finished [draw report](../qualification/README.md) still blocks
straight pull. Feature 12 has 164 blocked face centers and 10.42 mm² of
projected blockage. On the whole lower shell the projected area falls
from 260.50 to 253.53 mm². Four orientations remain uncertain. A longer
cut brought projected blockage to 253.26 mm² but removed material beside
screw 6 and added a fifth uncertain orientation there.

Keep both qualification checks. The 96-stratum test now reports 6 of
84 oriented rays blocked, up from 4 of 81. All six columns already
showed trapped intervals in the prior shell. For a fixed-location
comparison cast along +Y from below each STL at these X,Z coordinates
in mm, rounded to 0.001. Record all entry and exit crossings.

| Region | X | Z |
| --- | ---: | ---: |
| Shoulder | 72.033 | −36.149 |
| Grip root | 51.804 | 2.917 |
| Flank | 75.777 | −11.315 |
| Center grip | 13.314 | 46.042 |
| Rear marking | 10.224 | −73.231 |
| Cord exit | 3.725 | −75.114 |

The grip returns still require a separate parting and offset study.
For the rear marking, assess a tool opening toward the rear. For the
cord exit, check a joint through the bore axis or a transverse core
against the grommet seat. Neither tool action has been qualified.

### Side-action study

At `43189045`, after the [brow return](deck/README.md#inside-the-brow-above-the-cable),
the paired Y survey still reports blocked regions. Check possible
directions from the exported shells in their common millimetre frame.
A die insert must clear both opposing walls and have room to withdraw.

1. Weld each binary STL exactly and rebuild the half-edge pairs. Run
   Fabrica's `shadow.inspect` on +Y. Join the exit and entry face indices
   to the ranges in `features.json`.
2. For each pair cast from its unrounded witness along +Y. Include in
   the direct-gap column only pairs where the predicted entry face is
   the first hit. The all-pair sum retains further overlaps. Projected
   triangle intersections can double-count a region.
3. At fractions 0.0001, 0.5 and 0.9999 of the gap cast 255 mm in each
   candidate direction. Use −Z, +Z and the outboard X direction. Require
   all three rays clear and the outward normals at **both** ends to
   have dot product at least sin(1°) with that direction. Sum projected
   areas of the corresponding direct pairs in mm².

| Feature pair | All pairs | Direct gap | Pass −Z | Pass +Z | Pass outboard X |
| --- | ---: | ---: | ---: | ---: | ---: |
| Lower rear field or legend, either face 54…56 | 42.702 | 28.738 | 28.738 | 0 | 6.597 |
| Upper shoulder exit 26 or 27 | 25.794 | 25.762 | 0 | 0 | 0 |
| Lower Pak sill 12 against base 0 | 15.420 | 15.420 | 0 | 0 | 0 |

The crowned rear marking is a candidate for a −Z slide. A midpoint
alone would also suggest +Z for 20.54 mm² at the shoulder, but access
closes near the opposing walls. Review the shoulder and Pak sill as
captured features needing a different parting surface, split insert or
redesign. The three sampled directions cannot rule out an oblique tool.
The screen leaves slide thickness, shutoffs, travel and whole-tool
interference unverified. It changes no qualification result.

The [revised shoulder return](shoulder/README.md#inspect-the-hinge-end)
reduces the sum of upper obstruction pairs from 71.154 to 45.333 mm².
The 26/27 exit pairs now round to 0.000 mm². Pairs where those
features are the entry still include small overlaps near the hinge.
On the lower half the all-pair sum goes from 109.142 to 109.153 mm².
Both halves remain blocked. The upper and lower blocked face counts
change from 2210 and 3214 to 2060 and 3216, while the sparse ray test
changes from 3 and 4 to 5 and 3. Ray and face locations move with
the tessellation. Compare fixed-location columns as well.

## Optical stick and rear Z button

The upper shell carries an annular boss under the 32.30 mm gate opening. A 27.0 mm throat lets the module barrel pass. The 31.70 mm skirt bears on the annular ledge at Y = 34.8 mm.

The [rear paddle](controls/paddle.omg) uses a 15.92 × 24.32 mm through-opening centred at Z = −7 mm, a flat inner seat at Y = 17.75 mm and 0.75 mm nominal travel. The earlier superellipse ended before the rear edge of the shell opening. Two oblique rays reached the board. [Paddle checks](controls/README.md#rear-paddle) include retention and switch stroke.

## Limits

These checks cannot establish process allowances, thread strength, draft, shrinkage, optical module travel or mold release. The printed prototype should be gauged with the chosen PCB, membranes, switches and connector before an injection-molded version is specified. Verify drill registration and board perimeter clearance whenever the board revision or cage changes.

The C-key land is cut 0.27 mm below the measured shell. A 0.40 mm tool nose forms the trough on a nominal 11.67 mm radius. Solve the moving key crowns against this finished land. The compilation uses 48 local visibility samples per corner of the stick and its housing, and 24 on the engraved rocker, without changing STL positions.

## D-pad fit

The rocker rests on the modeled membrane at Y = 25.835 mm. Its 12.64 mm half-span and 4.24 mm arm half-width leave 0.56 mm at the tips and 0.61 mm on the sides of the cross at rest. A 1.14 mm retaining flange extends to 18.20 mm at each tip and 9.20 mm either side. The underside rises 0.445 mm toward the edge to preserve board clearance at maximum tilt. The 4.90 mm tip rounds clear the nearby fastener bosses. The bore, pivot, plunge and radial stop use the [same dimensions as the rig](../../../consoles/n64/hardware/board/controller_buttons.omg).

The retaining flange stops an oblique view along the gap from a rounded tip to an adjacent side. Its clearance cutter in [dpad.omg](dpad.omg) expands the profile by 0.67 mm in plan. The expansion covers the full transverse motion bound, a 0.13 mm running clearance and the inward chord loss. The cutter extends 1.63 mm above the flange. Form it in the core before adding the bearing stock. This local clearance keeps the full upper wall outside the sweep. The previous 14.60 × 6.20 mm half-dimensions let a ray from outside reach the board. The first wider trial at 15.25 × 6.88 mm still let 66 paths reach it at rest.

Repeat [rocker and keyholes](../../n64_mechanics/README.md#inspect-key-openings) on the finished assembly, then compare checks 4200 and 4201 against the 0.13 mm requirement on the full moving and fixed solids. Under the modelled free plunge the new retainer cleared the shell by at least 0.250 mm. The displacement and wall limits need confirmation on manufactured parts.

The upper land follows the inclination of the well while the contact lands remain parallel to the board. To reproduce the fit, cast 16 vertical rays equally spaced around the D-pad at a radius of 14.50 mm, starting at +X and turning toward +Z. Use the highest surface of the finished upper. For each direction cosine, multiply the 16 heights by that cosine and divide their sum by 8 × 14.50. A constant Y displacement cancels. The gradients on the upper at `bf08a6dd` were +0.1222 along X and +0.1040 along Z, with a 0.149 mm RMS residual. For the registered upper at `ee3d767e` they were +0.1007 and +0.1285, with 0.084 mm RMS. The local inclinations agree within 0.2° in magnitude. Neither measurement establishes the shape of the original key. The rocker scan remains unverified.

The annular wall rises toward the deck. The prior 0.25 mm cutter rise over the last 0.40 mm left a sharp outer ridge. The [revised cutter](face_wells.omg) takes a steeper ramp inside the well and feathers into the deck with a final 0.021 mm rise over 0.35 mm. A steeper, deeper first trial brought the narrowest vertical section to 1.030 mm. The chosen inner floor preserves 1.131 mm or more on a polar survey of the exposed shell from 8 to 17 mm at intervals of 0.10 mm and 1.875°. Vertical samples cannot certify the shortest wall, especially beside an opening.

Repeat the 16-ray survey at radii 15.25, 16.25 and 17.00 mm. The mean heights in the registered archive at the first two stations are 0.352 and 0.110 mm below the third. Check 4204 compares these differences on the finished model. The largest discrepancy fell from approximately 0.136 to 0.004 mm. The 0.08 mm comparison limit is a design target. The archival surfaces carry no calibrated manufacturing uncertainty.

Use the local slopes rounded to 0.122 and 0.104. Project the crown and engraving stations along the mold axis, then index stock and tools together for the cuts. The center of the thumb well remains 0.64 mm below the land. A 0.20 mm draw on the stem and 0.04 mm on the retaining edge give a minimum measured draft of 1.153°. Each draft allowance applies on both sides. The retaining edge keeps its full dimensions at the widest station.

The [rocker, opening and guide](dpad.omg) share a rounded cross sketch. A 0.90 mm round carries the thumb surface to the side, with a 0.58 mm radius at each inside root. The 1.20 mm corner fillets of the rocker grow to 1.76 mm on the opening. The 1.35 mm guide wall projects down to Y = 28.885 mm, above the retainer's swept envelope. The cavity cutter preserves that stock before the final bore cut. The compiler checks each arm at its tip, both sides and both corner diagonals by casting vertical rays 0.05 mm either side of each nominal boundary. It checks wall depth and the guide's lower extent as well. It also bounds motion of the ideal profile over all commanded tilts, reserving at least 0.13 mm to the bore and 0.60 mm from the arms and flange to the contact plane. Substituting the earlier 12.85 and 4.45 mm half-dimensions fails this check. The final solid must also pass depth checks at the four engraved arrows, center well and surrounding land. The [continuous surface check](../qualification/joints/README.md) covers the housing at independent and coupled plunge. The [continuous motion analysis](https://github.com/CathedralOS/Fabrica/blob/main/source/design/assembly/rocking.omg) projects the swept triangle pairs onto the opening chords, including oblique walls. A turned spherical stop, integral with the underside, is centered at Y = 31 mm with a 6.80 mm radius. Its tip is at Y = 24.20 mm at rest, 0.20 mm above nominal substrate. At a full digital tilt an explicit ring of the working profile seats at the same nominal plunge. The tapered root clears all four webs. See the [routed patch and seat checks](../qualification/joints/README.md#rocker) for the allowed motion and limitations. The pivot profile, substrate wear, pull-out strength, switch force and tolerances still require physical trials. This solid prototype has thick sections between the thumb land and pressure faces. Before injection tooling, evaluate coring, sink and cooling with the selected material.
