# NUS-001 mechanical model

This is a dimensional prototype based on the original project’s Wesk section measurements. The outer shape is an approximation. The fastener sizes, mounting adaptations and PCB artwork are design proposals. No original scan or manufacturer drawing is required to regenerate the shells.

The [material proposal](n64_console_details.omg) uses a single graphite ABS pigment for the lid, shell halves and actuators. The shell finish is matte and the actuator surfaces are satin. The previous blue-black lower swatch suppressed the front seam. Compare `n64_inspect shared` and `trace-shared` under the two studio passes. The uncalibrated set photograph can guide a contrast review. Check a molded coupon under controlled lighting before specifying resin or pigment.

## Find a dimension

| Part | Authoring source | What to change |
|---|---|---|
| Assembly | [nus001_datums.omg](nus001_datums.omg) | Board position, case bolt axes, drill pattern, connector axes, insertion and hinge datums |
| Profile | [n64_console_surface.omg](n64_console_surface.omg) | Roof sections, shoulder blend and perimeter stations |
| Identification plate and indicator | [Front plate, polished guide and diffuser](../../../../../tools/n64_cad_compile/console/apron/README.md) | Recess, film, 1:1 SVG and assembly datum |
| Memory cover | [cover.omg](../../../../../tools/n64_cad_compile/console/expansion/cover.omg) | Roof sampling, cavity stock, finger recess, tactile grip and ledge |
| Shell | [console_compile.omg](../../../../../tools/n64_cad_compile/console_compile.omg) | Wall offset, parting, vents, panel cutouts and export checks |
| Heat and shielding | [thermal.omg](thermal.omg), [shields.omg](../../../../../tools/n64_cad_compile/console/shields.omg) | Formed tray and cap, mounting pads, adhesive film, aluminium spreader and vent paths |
| Floor | [base.omg](base.omg), [sole.omg](../../../../../tools/n64_cad_compile/console/sole.omg), [underbody.omg](../../../../../tools/n64_cad_compile/console/underbody.omg), [ext_bay.omg](../../../../../tools/n64_cad_compile/console/ext_bay.omg) | Cooling pattern, front shoes, removable cover and EXT socket envelope |
| Fasteners | [fastener_stack.omg](../../../../../tools/n64_cad_compile/console/fastener_stack.omg) | Unions, counterbores, pilots and final section tests |
| Board | [nus_fabrica_pcb.omg](../../board/nus_fabrica_pcb.omg) | Footprints, holes, reliefs, routing and Game Pak contacts |
| Integration | [motherboard.omg](motherboard.omg), [port_fit.omg](port_fit.omg), [n64_mesh.omg](../n64_mesh.omg) | Substrate, connector envelopes, package and shield positions |
| Game Pak | [cartridge.omg](../../board/layout/cartridge.omg), [nus01_board.omg](../peripherals/nus01_board.omg), [nus01_shield.omg](../peripherals/nus01_shield.omg), [n64_cartridge_mesh.omg](../peripherals/n64_cartridge_mesh.omg) | Board, guide, RF sheets and [two case halves](../../../../../tools/n64_cad_compile/cartridge/README.md) |
| Game Pak guide and dust doors | [cartridge_guide.omg](../../../../../tools/n64_cad_compile/console/cartridge_guide.omg), [nus01_door.omg](../peripherals/nus01_door.omg) | Stepped nest on J1, through pins and hinged leaves |

The board origin is its front-left corner. Convert micrometres to console millimetres with X = (board X − 109000) / 1000 and Z = (72500 − board Y) / 1000. Y points up. The board fits in a 218 × 137 × 1.6 mm envelope and rests at Y = 15.2. The [stepped rear edge](../../board/nus_fabrica_pcb.omg) stops at Z = −52.50 and −64.50 under the connectors. Hold the front at Z = 72.50 when changing the depth. Scene vertices use centimetres. The compiler emits millimetre solids and the viewer scales them once.

## Mounting design

* Six 3.2 mm PCB holes register with 5.8 mm diameter supports. Proposed M2.5 × 8 screws enter 2.2 mm pilot bores 7.2 mm deep. With a 1.60 mm board they penetrate 6.4 mm and leave 0.8 mm to the blind end. Raising the floor would leave just 0.4 mm under the old 10 mm screw pilot. Use the [board hole centres](nus001_datums.omg), stop the pilots at Y = 8.00 and require at least 2.20 mm below each. Check thread formation, tolerance, bottom clearance and pull-out on the chosen material.
* Six M3 × 30 case screws load separate towers outside the board perimeter. A 6.7 mm counterbore seats each head at Y = 8. A 3.6 mm passage reaches the joint at Y = 30.65. A 2.6 mm pilot ends at Y = 39, leaving 1 mm beyond the screw. The tower faces touch while the two returns retain their [axial and lateral clearances](#front-corner-shoulders).
* The rear power-side tower moved from (−88.5, −75) to (−94, −80) in X,Z to clear the power header and removable brick. The front middle tower moved from (12, 75.7) to (12, 78.0) to clear the PCB and meet the [expansion ledge](#front-skirt-and-driver-land). These axes are specific to this design.
* The preview represents a screw by its head, plain shank and thread root. Validate the tap, screw material, print shrinkage, counterbore access, post strength and tightening torque with the intended fabricator before use.

## Front corner shoulders

The case drawing calls for a 260 × 190 mm plan and a 71.40 mm crown in the assembly frame. These are nominal surface targets inherited from the envelope tests. They do not establish overall height on the feet or original manufacturing tolerances. Carry the transverse crown through the grille roll and blend back into the memory door station by Z = 37.2. Offset the rear centre by the available skirt expansion before rounding. On the revision introducing these datums the compiled envelope measures 259.981 × 189.927 mm, with the crown at 71.399 mm. The same 60 withheld sections give 0.211 mm RMS and 0.760 mm peak error.

The [decoded-mesh regression](../../tests_audit.omg) measures six contacts separately with opposed vertical rays 2.90 mm from the screw axes. Each must close within 0.005 mm. The upper tongue reaches 0.865 mm below the seat plane. Earlier bounding-box subtraction mistook that intentional overlap for an interference. Keep the finished-solid separation test and section probes as well.

The [case joint](../../../../../tools/n64_cad_compile/console/apron/joint.omg) uses Fabrica’s stepped parting operation. Split at Y = 30.725 mm. Machine two 1.00 mm returns with 0.20 mm lateral play, 0.48 mm axial clearance and 0.70 mm overlap. The six screw seats at Y = 30.65 mm still set the closed position. The compiler measures separation on both finished shells and allows planar contact only at these seats.

Keep the outer groove 0.34 mm deep on the blank. The 0.10 mm × 45° break on each lip leaves 0.90 mm of flat after parting. The offset cutters use a square reference to preserve the locating surfaces. `CASE_JOINT` checks the machined edges on all four sides. Sections 0.265 and 0.315 mm from the split must show setbacks of 0.075 and 0.025 mm relative to the uninterrupted wall at 0.360 mm. A 0.005 mm allowance covers section angle and mesh precision.

`CASE_LAP` takes the proposed injection ABS profile and sums the worst dimensional errors over each half’s full height. This allows 0.225 mm of opposing axial error. After 0.005 mm for sampling, the old 0.24 mm gap left only 0.010 mm against the proposed 0.10 mm minimum. The revised gap leaves 0.250 mm. These are proposed fit dimensions. The reference photographs do not resolve that clearance.

Seventeen sections across the front webs and indicator check both returns. At each narrow web take its centre between the two socket axes, then move 1.5 mm either way. The previous fixed X of ±47 intersects the new port cut. At each, measure the two axial gaps through the finished solids at three positions and three azimuths. Each path travels 0.36 mm inward with 0 or ±0.24 mm tangential drift. At pitches up to ±45°, the maximum vertical travel is 0.433 mm. The measured overlap leaves 0.037 mm of screening after that travel, axial error and sampling allowance. This checks 153 paths at nominal lateral registration. Check remaining sightlines separately with [the board visibility survey](../../../../../tools/n64_mechanics/README.md#find-a-board-opening).

The lateral fit remains unqualified. Two independent errors over the 130 mm half-width could approach 0.60 mm in total, exceeding the nominal play. Validate registration at the screw seats, warp, shrinkage and edge stock on molded parts before release.

The [pedestal profile](../../../../../tools/n64_cad_compile/console/shoulder.omg) sweeps around each front corner. A rising shelf leads into a small root fillet and a continuous wall up to the roof. The former 5.8 mm channel was a modelling error. The earlier checks required the wall to project back out 4.8 mm at the front and 4.6 mm on the side, so even a smoothly rendered channel passed those checks.

Use the interval between the two ledges as a check against [the 1600 × 859 three-quarter photograph](../../../../../tools/n64_cad_compile/console/controls/README.md). Across columns 1260, 1275, 1290, 1305 and 1320 the top of the right pedestal sits about 26 pixels above the housing seam. The lower return lies 54–55 pixels below it. Locate the upper edge by the steep intensity fall from the bright shelf to the vertical face, then the two dark lines. These are proportions on one near-vertical face. Perspective, lighting and corner radii prevent this comparison from determining original dimensions.

The compiler locates the lower step in a section at X = ±101, bisecting the change in Z between Y = 9.16 and 13.25. For the upper shelf take the highest Y at X = ±122 and Z = 65. Divide the height above the seam by the distance from seam to step. The 0.43–0.53 design interval allows for several pixels of edge ambiguity about the observed 0.48. The previous 35.6 mm shelf gave 0.26. A second check comes from the uncalibrated archive. At Z = 65 and X = 121.5, 123 and 124.5 the archived top reaches Y = 39.97, 39.44 and 38.82. The earlier model reached only Y = 35.68, 35.67 and 35.65. The sloped land gives a ratio of 0.459.

Section the upper casing in the console frame from Y = 43 to 48 mm. In the direct conversion of the Wesk archive at `465c0294`, the straight sections at |X| = 82, 85, 96 mm and Z = 48.6 mm taper inward about 0.065 to 0.073 mm per millimetre of rise. The reduction at `ee3d767e` has a steeper taper but agrees on the direction. These are two reductions of the same source. The wall retreats 0.070 mm per millimetre of rise between the fillet and the roof roll.

Check the incline on the [direct upper](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg). From X = ±102.5, Z = 67.5 take seven radial cuts per side in 15° steps from forward to outboard. Between radii 18 and 25 mm, Y falls by 0.394 to 0.420 mm per millimetre of outward travel. The mean is 0.405. At 45° and radius 21 mm the bilateral mean is Y = 39.37. Extending the slope out to radius 27.50 gives Y ≈ 36.74.

Use [Fabrica's tangent profile](https://github.com/CathedralOS/Fabrica/blob/5997f4385038b5679ab85ec909cb3e4a01eab84b/source/geometry/solid_kernel/sections/README.md) in a section with positive X inward. Projecting the 45° estimate around the entire corner gave a peak error of 1.455 mm against the front sections. Retain the measured slope and fit the intercept and fillets across the full sector. Intersect Y = 36.98 + 0.405 X with the drafted wall. Use a 1.45 mm nose and 1.60 mm root on the outside. Extend the virtual guide walls to at least 4.25 mm separation as the shelf narrows, then taper the section into the apron. Reject consumed lands and invalid arc samples. The two curves in plan have different normals. Verify the slope on the finished surface independently over all fourteen radial cuts. The design interval is 0.380 to 0.435 mm/mm and the exported part measures 0.395 to 0.409. These are design choices pending physical verification.

For the cavity reference use a 3.45 mm nose. As the guide curves converge between |X| = 100 and 88.5 mm, lower the start by 0.62 mm and reduce the root from 1.60 to 0.40 mm with the same smooth taper. Keeping the full root and the original intercept produced a 0.570 mm reverse step inside at |X| = 82.1 between Y = 35.875 and 37.175 even with zero inverted triangles. The original four exterior height checks passed on that trial.

The [wall survey](../../../../../tools/n64_cad_compile/console/apron/survey.omg) measures the finished part in 68 sections. Sweep from Y = 39.7 to 48.0 in 0.1 mm intervals. Read the outermost Z at each front station and outward X on each flank. At every sample compare the reading with the smallest earlier value. Missing coverage or a recovery over 0.05 mm fails the design check. Run `n64_deck_trace --shelf build/n64_cad_top.stl` to repeat this on the anonymous export. Both the old release and the smoothed channel reached 7.530 mm near |X| = 109. The continuous wall measures 0.000 mm to three decimals. This checks for an unintended undercut. A flat shelf can still pass.

The independent `SHELF_Z` check compares outer Z at five heights with the two sides of the same archived upper, using 23 cuts per side from X = 82 to 109 mm in absolute value. Retain the original sides separately. Require all 230 observations, at most 0.50 mm RMS and peak below 1 mm in each row as design targets. The intermediate flat ledge passed the recovery test but failed all five rows. Replay with `n64_deck_trace --shelf` on either export. The root location and the lower foot seat need separate inspection. No scan tolerance or global accuracy follows from these limits.

| Y in mm | Flat R26 RMS in mm | Revised RMS in mm | Revised peak in mm |
| ---: | ---: | ---: | ---: |
| 35.0 | 0.818 | 0.279 | 0.625 |
| 38.5 | 3.006 | 0.352 | 0.852 |
| 39.5 | 2.180 | 0.358 | 0.977 |
| 42.5 | 0.726 | 0.168 | 0.347 |
| 45.0 | 0.698 | 0.147 | 0.330 |

The [reference columns](../../../../../tools/n64_cad_compile/console/apron/pedestal_reference.omg) also cover the slopes between those five heights. Reproduce the 46 columns by taking the greatest Z on the archived upper at the listed signed X coordinates for every half millimetre of Y between 34.5 and 48.0. Retain three decimal places. The `SHELF_PROFILE` report uses all 1,288 readings. At each X, compare the sampled YZ curves in both directions by measuring the distance from each point to the closest segment on the other curve. Require complete profiles, at most 0.50 mm RMS in Z and both directed distances below 1 mm. The five equal-height checks above still apply independently.

The maximum distance from the archive to the shell is 0.800 mm and from the shell to the archive is 0.797 mm. Equal-height Z discrepancies are 0.300 mm RMS with a **1.647 mm peak** at X = −109, Y = 41 where the shelf turns into the wall. A sub-millimetre distance to a nearby segment does not imply a sub-millimetre depth error on that slope. At [the earlier angle](https://github.com/CathedralOS/Nostalgia/commit/8d8cd83c) the respective directed distances were 1.628 and 1.666 mm.

The [oriented column query](https://github.com/CathedralOS/Fabrica/blob/72f908eff6f7258ae760949e509f9bd39e046473/source/geometry/reference/README.md#trace-a-surface-through-a-column) measures both faces. The `SHELF_PULL` test takes 72,842 paired readings in the narrowing region, |X| = 77…89 every 0.1 mm and Y = 34.5…42 every 0.025 mm. From the front, take the first entering and leaving faces separately in Z = 75…102. Require complete coverage, positive stock and at most 0.05 mm of outward recovery on either face. The revised shell measures 0.024 mm outside and 0.000 mm inside to three decimals. This catches local reversals. A full draw, mould parting and ejection study is still required.

In plan, the [lower perimeter](n64_console_surface.omg) follows a 27.50 mm radius about X = ±102.50 mm and Z = 67.50 mm. The axis is 0.50 mm outboard of the foot and the nominal width stays 260 mm. The arc spans −32 to 91.5° from the front, with 11° chords to the diagonal and 7.75° chords from there to the flank. Keep the short transition from the port web outside the socket opening.

To estimate the radius, pick the dark housing joint on the right plinth of the same photograph from image columns 1205 through 1385. Intersect [the loaded camera’s](../../../../../tools/n64_mechanics/landmarks.omg) rays with the Y = 30.725 plane. A free circle fit gives roughly 27.4 mm. The landmark fit has about 9 px RMS error, so this only constrains the general shape. The earlier fairing gave an effective radius of about 25.7 mm and drifted as much as 0.80 mm from the proposed arc. The archive falls to roughly 22 mm radius at Y = 39 as the shelf slopes up to the wall. Keep that smaller radius separate from the full-radius joint.

[Finished-shell tests](../../../../../tools/n64_cad_compile/console/shoulder.omg) cast 25 radial sections per half on each plinth from −30 to 90°. At Y = 20 and 33 the wall must measure 2.15–2.25 mm with no more than 0.135 mm inward deviation. An 11° chord contributes 0.127 mm of that allowance. Nineteen more samples per side check for a radial setback of 3.40–5.30 mm and a sloping face at Y = 38.70. These are design checks on the exported triangles. The fitted radius and camera residual are not manufacturing tolerances.

A straight flank leaves the plinth tangent to the arc. It gains 7.05 mm in X over 30 mm in Z and blends into the wall ahead of the side vents. At Y = 18 and Z = 45 the former side bulge reached X = 127.4 mm. The two archive flanks reach approximately 125.7 and 125.2 mm in absolute X. The new tangent reaches 125.46 mm. The finished-shell check measures the line at Z = 30, 45 and 60 on both sides and both halves.

The 28-ring loft uses three chords on each shelf fillet and on the roof roll. The wall turns around a 23.2 mm plan radius and rolls into the deck with a 1.60 mm outside radius. The [outer wings](n64_console_surface.omg) use one sloping plane per side with a tangent blend into the saddle and controls. The cap crowns follow the same deck. The guide seats, switch links and PCB remain at their assembly datums.

### Front rise and nose roll

Use `n64_cad_compile console` to inspect both `FRONT_RISE` lines. The [deck](n64_console_surface.omg) follows a fall of 0.0293 mm per millimetre toward the front. On the [direct Wesk conversion](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg), the mean of the two outer Y readings at X = ±32 goes from 66.27 at Z = 50 to 65.51 at Z = 78. A second drop of 2.65 mm had been spread over the length of the lid. Register the deck to the vent band with 0.37 mm of additional fall ending at Z = 36.80, before the lid seat.

The previous roof also rounded off twice, first in the height field and again over the last four loft intervals. The [perimeter](../../../../../tools/n64_cad_compile/console/shoulder.omg) now carries the same nominal 1.60 mm sectional roll from the flanks across the nose. Its start follows the drafted plate above the central panel. Keep the 3.10 mm guide before the interior offset. The original tower diameters, seated plane, pilot depth, shelf and socket positions all remain fixed.

To reproduce the review, intersect Y-parallel lines with the finished triangles. Use the greatest Y separately on each side. Start at |X| = 20, Z = 81, then at |X| = 36, 44 and 48 take Z = 46, 64, 82 and 86. Require all 13 per side, RMS below 0.25 mm and peak below 0.50 mm against the independent reference readings. The last row of each column catches a premature rollover even when the pitch is correct.

| Design | Left RMS, peak in mm | Right RMS, peak in mm |
| --- | --- | --- |
| [Earlier shell](https://github.com/CathedralOS/Nostalgia/tree/fb595ade/consoles/n64/hardware/enclosure/assets) | 2.637, 4.261 | 2.853, 4.419 |
| Pitch correction only | 0.936, 2.217 | 1.065, 2.375 |
| Pitch, continuous roll and deeper plate seat | 0.136, 0.253 | 0.157, 0.270 |
| Re-registered control wings | 0.160, 0.253 | 0.139, 0.270 |

These readings compare two models in the same assembly frame. They do not establish mould or part tolerances. The centreline is a separate check near the plate. At X = 0, Z = 81 the revised shell reaches Y = 69.28 against 69.73 on the archive. At Z = 88 the [revised panel and plate seat](../../../../../tools/n64_cad_compile/console/apron/README.md#panel-and-registration) bring the height from 67.469 to 69.061 mm against 69.224. At Z = 89 the height is 68.573 against 68.590. Review [the fitted frontal and oblique views](../../../../../tools/n64_mechanics/README.md#front-cameras) together with the [lid travel](../../../../../tools/n64_cad_compile/console/expansion/README.md) and both switch strokes.

### Inner end of the shelf

In the three-quarter photograph the inner shelf tips are near (1200,602) and (673,395). The joint below each is near (1200,625) and (673,420). Back-project the joint picks to Y = 30.725 with the loaded camera to get |X| ≈ 81.7 and 81.4 mm. A [second view](../../../../../tools/n64_cad_compile/console/controls/README.md#rear-approach-to-each-control) supports the same general location. Fit the same seven landmarks in the 800 × 800 image at (442,444), (576,443), (629,440), (390,356), (622,357), (393,247), (593,248). Starting from the centre (0,30,0), direction (−0.1,0.85,1) and 1000 mm distance gives 4.3 px RMS. The right tip at (666,428) intersects the nominal Y = 39.3 plane at X ≈ 81.5 mm. Shifting the last four picks by two pixels can move that estimate by 0.5 mm. These observations constrain placement only approximately.

The original 27 mm taper from the plinth axis to the apron left only 17 and 16 projected pixels between joint and shelf top near the right and left tips. The approach reaches |X| = 82.0 and Z = 88.25, down from Z = 89.10. The previous position left a dark scallop ahead of the shelf and a 1.644 mm peak at Y = 35. The shelf now tapers over 8.90 mm from X = 79.50 in absolute value. Retain the socket seats on the inboard face. The 27 mm transition still controls the roof.

Check the lip independently of station positions. Cast forward sections at X = ±85 mm. Require 1.25–2.50 mm of inward travel over Y = 34.5 to 38.0, then 0.20–1.50 mm to Y = 41.5. The sloping shelf gives 1.858 and 0.625 mm respectively.

Keep the shelf rails close through the last apron station, where the shelf runs out. Without this transition the inboard end folded visually into a thin triangular strip, with a 52.3° change in face normals at |X| = 79.5 mm. Bringing the rail heights toward Y = 37.0 mm at that station keeps the measured turn below 35°.

The `shelf turn` check casts from the front at |X| = 79.5, 82.25 and 85 mm and from each side at Z = 28.50 mm. It compares successive outer face normals from Y = 35 through 39.50 in 0.125 mm steps. Allow up to 36°, the 30° sampling interval plus 6° for turning in plan. The refined surfaces measure 21.11°, 19.30°, 12.97° and 9.27°. The earlier surface passed too, yet a 50.29° turn at Y = 39.505 lay just beyond the last sample.

Check [the entire return](../../../../../tools/n64_cad_compile/console/apron/returns.omg) independently of those sections. The `APRON_RETURN` survey visits paired edges, including triangulation diagonals, centred within |X| = 75…92, Y = 31.75…44.5, Z ≥ 79 mm on the formed exterior before cutting. Require a peak below 36°. The original 248 edges fail. The first refinement still reaches 39.62°. Splitting the two ledges separately leaves a 51.06° ridge between them. Starting the finer split one rail higher left an 80.43° sliver at |X| = 83.49, Y = 34.48. The previous survey started at Y = 34.75 and missed all three edges. Starting both windows on the same rail gives 29.37° across 3,196 edges, with the peak at |X| = 82, Y = 32.14. The underlying guide stations stay fixed. Moving the inboard approach to X = 85.4 alone produced six folds in the offset and a 50.77° return.

The compiler also runs [Fabrica’s refinement audit](https://github.com/CathedralOS/Fabrica/blob/b4e8db7621a1d6db809275ad7b803d7f0fb18a80/source/geometry/solid_kernel/sections/README.md#audit-the-refined-boundary). `REFINED_RETURN` uses the vertex count recorded before the first pass. Check all three edges of every face containing a new vertex, including an edge that still has two original endpoints. This covers 2,956 faces and 4,507 edges. The maximum turn is 29.37°. A replay with the old Y window and the mismatched first rows gives 26.39° in the spatial check and 80.43° in this audit. Keep the spatial check as well, since the original guide can contain faults outside the refined area.

Use `n64_inspect four-fascia` for low views of the upper lip and shelf and `four-loaded` to check the whole pedestal against the registered photograph. A turn limit checks the discretization. It cannot verify the plan profile or the radius on a physical part.

The [lower return](../../../../../tools/n64_cad_compile/console/shoulder.omg) steps out beneath the apron at Y = 10.26–10.88 and rolls out around the front supports near Y = 12. The Evan-Amos three-quarter view shows this line around both front feet. The return fades into the skirt before the side vents. An early all-around tuck blocked the centre screw land and hit the RF tray near X = 109.3, Y = 11.3, Z = −74.5. The revised draw retains room around the centre boss and the full rear skirt.

The `CASE_BLANK` check compares all triangles of the uncut exterior and cavity before applying tools. The nominal 2.20 mm offset is taken from the rounded reference. The exposed profile can differ, so the compiler requires a conservative separation bound of at least 1.80 mm. The locally refined profile gives a 1.825 mm bound. Check local stock again after machining. Applying the same test indiscriminately to all face tags on the finished case would include adjoining faces at openings and screw posts.

Each `SURFACE_SCREEN` checks the finished shell for unresolved triangle pairs using the [same separation query](../../../../../tools/n64_cad_compile/qualification/shape/README.md) as the controller. It skips faces sharing a vertex and cannot exclude local folds on those faces. Inspect the witness face IDs and location on failure. Invalid or incomplete queries block publication.

Use the `cheek Z` lines in the `console` log to review the final solids. The compiler checks corresponding triangle orientation before cutting and tests finished profiles on both sides. The figures below are right-side measurements in mm using the same assembly frame for all three FCAD pairs. Take the outermost section intersection along the reported axis. The [archived upper](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) and [lower](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/assets/n64_console_bottom_asset.omg) are uncalibrated shape references. They fail the stock checks on the new manufactured section.

| Measurement | Archive ee3d767e | Prior d8a17f59 | Revised |
|---|---:|---:|---:|
| Front Z at X = 110 and Y = 45.125 | 79.50 | 84.71 | 79.94 |
| Side X at Y = 48.125 and Z = 65 | 117.85 | 116.89 | 118.53 |
| Y fall at X = 95 from Z = −20 to +60 | 2.80 | 5.13 | 2.70 |
| Minimum forward step under the apron | 2.07 | 0.35 | 1.50 |

For the last row, measure the Z advance over 1.30 mm of height starting at Y = 10.70, 11.50 and 12.30. Keep the largest advance at each of X = 0, 48 and 110, then take the minimum across those stations. A uniform taper fails this check. The [mechanics tests](../../../../../tools/n64_mechanics/mechanics_tests.omg) also check the surface transition beside both caps. Rebuild both shells and both cap assets together. These checks distinguish profile regressions. They do not establish original molding tolerances or a global minimum wall thickness.

## Power and reset

The [guide pockets](../../../../../tools/n64_cad_compile/console/controls/guides.omg) merge into the sampled underside of the roof before the compiler cuts stepped openings. Their bases sit at Y = 48.00 mm. The floors sit at Y = 50.15 mm. Both crowns have a nominal 16.50 × 29.50 mm footprint and a 0.50 mm edge radius. Only the neck passes through the floor.

| Control | Recess in mm | Through slot in mm | Motion |
| --- | --- | --- | --- |
| SW1 power | 17.40 × 34.60 | 4.90 × 9.10 | Slide ±2.10 mm along Z |
| SW2 reset | 17.40 × 30.40 | 4.90 × 4.90 | Plunge 0.40 mm |

The two [thumb recesses](../../../../../tools/n64_cad_compile/console/controls/README.md#rear-approach-to-each-control) start at different Z stations. The axial guide centres are (X, Z) = (−63.45, 55.95) for POWER and (+63.60, 58.10) for RESET. Their front edges align to 0.05 mm. The [aperture survey](../../../../../tools/n64_cad_compile/console/controls/README.md#opening-registration) explains the change from 4° guides centred at (−63.0, 57.8) and (+63.2, 57.8). The compiler shares a coarse track through the offset check, then samples the exterior roll separately.

At either power detent the cap covers the far edge of the through slot by a nominal 8.10 mm on the centreline. The other 4.65 mm of visible recess ends on a solid floor. The exposed end faces the cartridge in OFF and the player in ON. These are [proposed dimensions](../../../../../tools/n64_cad_compile/console/controls/README.md) before tessellation and process allowances.

Each [actuator](../../../../../tools/n64_cad_compile/console/controls/actuators.omg) has two printed parts. Insert the 4.00 mm diameter cap stem through the guide from above. With the shell still open, align the separate link from below in a fixture pointing its tip at SW1 or SW2. Fit the 4.30 mm socket over the stem. The nominal 2.35 mm engagement leaves 0.20 mm at the bottom of the socket and 0.15 mm radial allowance for adhesive. Maintain the 0.35 mm gap between the flange and guide base while the adhesive cures. Keep adhesive out of the guide. Check free motion before fitting the upper shell over the board.

With both controls at rest, lower the shell over the board with SW1 and its cap at matching detents. The underside of the SW1 link now has a transverse 4.50 × 3.40 mm socket. A 3 mm round post enters by 2.40 mm with 0.25 mm headroom. The parallel faces transfer the Z stroke after 0.20 mm take-up per side. SW1 and SW2 remain at board coordinates (27, 44) and (191, 44) mm. Their proposed centre positions in assembly X and Z remain (−82, 28.5) and (+82, 28.5) mm. The 4° guide used to move 0.244 mm in X at each end. The axial guide retains the lateral allowance and drives the post by 1.90 mm either way in Z. The SW2 tip rests on its plunger and descends with it. Check the [loaded link contacts](../../../../../tools/n64_mechanics/supply_tests.omg) and detents together. The post locations and stroke remain proposed until verified on parts.

The compiler probes guide openings and floor thickness at 32 radial locations per control. It also sections each end wall, both finger ramps, the cap edges and the link sockets. The mechanical tests check both slider detents and reset travel. The [PCB switch models](motherboard.omg) are proposed envelopes with moving posts. Verify the actual switch dimensions, return force, adhesive and tolerance stack before fabrication. The [engraving tools](../../../../../tools/n64_cad_compile/console/controls/legends.omg) cut POWER and RESET into the moving caps. ON, OFF and the two index points belong to the fixed upper case. The detents put the thumb ridge on the corresponding index axis. The [motion check](../../../../../tools/n64_cad_compile/console/controls/actuators.omg) sweeps each finished cap against that case. It limits each translation by the separation measured on the preceding pose and reserves 0.10 mm of running clearance. This is a nominal surface check and does not include actuator tilt, wear or process variation.

## Interface checks and limits

Joybus sockets use a common 48-point section and a 0.50 mm nominal cutter expansion. The aperture audit compares six connector envelopes against cutout dimensions. The Game Pak edge seats at Z = −35.5. Its 1.20 mm card enters a 2.10 mm funnel that closes to 1.36 mm over unplated rails. The separate expansion slot follows the access opening at Z = 57. The card has eight representative contact nets. Full connector pinouts, spring forces, RF-shield retention, LED light routing and component sourcing remain unverified. A passing DRC checks the authored subset only.

### Rear corner return

The earlier upper perimeter clipped the circular return where it met the side. Check the tangent roll and its offset on the finished part with [rear.bends](../../../../../tools/n64_cad_compile/console/rear.omg). Fit circles to the [archived upper](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) at eight fixed heights. Take the outer skin on each side at 3° intervals about (|X|, Z) = (90, −70) mm, fold X about the centreline and fit one circle per height. The gauge uses those independent centres and radii. Require all 496 sections, 2–3 mm radial spans and peak deviation below 1 mm above the flange transition at Y ≥ 40. The span is along the probe direction.

On the [previous shell](https://github.com/CathedralOS/Nostalgia/blob/7db73b31/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg), a second comparison used the original fixed rays directly against both sets of triangles. Over the 372 readings from Y = 40 to 52 the largest discrepancy fell from 2.973 to 0.469 mm. At Y = 32 and 36 the lower transition still misses by 1.739 and 1.357 mm respectively. The case needs room for the folded tray and side passages here. Keep these figures separate from a dimensional claim against physical hardware.

The [revised return](../../../../../tools/n64_cad_compile/console/rear/README.md#roll-over-the-rear-corners) preserves those circle checks and adds vertical, radial and angular checks through the crest. The reconstructed and direct reductions of Top.stl differ here. Compare them separately.

### Rear connectors

The [pocket cutters](../../../../../tools/n64_cad_compile/console/rear.omg) reserve a 2.20 mm web before hollowing. The split follows each setback with two 1.00 mm lands separated by 0.20 mm. Leave 0.60 mm to the jack for board installation. The [assembly](rear_io.omg) uses the same insulating solids as the [rear CAD and fit tests](../../../../../tools/n64_cad_compile/console/rear/README.md) with [separate insert stock](rear_contacts.omg). Use only as an unpowered fit trial.

| Opening | Width | Ceiling Y | Back wall Z | Window | Nose |
|---|---:|---:|---:|---:|---:|
| Power bay | 111.40 | 40.60 | −57.30 | 20.70 × 16.00 | 18.80 × 14.10 |
| A/V | 40.40 | 37.50 | −74.30 | 19.80 × 10.00 | 17.10 × 6.00 |

Dimensions in mm. The window and nose exclude the raised A/V key. The A/V recess opens below the lower edge. Ten power guides end at Y = 35.75. The outer sill drops from Y = 8.00 to 4.00 at the centre. The stepped gauge runs 0.50 mm above it. Check the [evidence and limitations](../../../../../tools/n64_cad_compile/console/rear/README.md#evidence) before changing the package datums.

### Cooling slots and EXT cover

[The underside photograph](https://github.com/borti4938/n64adv2_pcb/blob/fbdcbedef0db11190e296cecda44dcd484c24a69/doc/img/Screws_bot.jpg) shows the banked intake slots, central service lid, two large front feet and two smaller rear supports. The [interior photograph](https://github.com/borti4938/n64adv2_pcb/blob/fbdcbedef0db11190e296cecda44dcd484c24a69/doc/img/Screws_inside.jpg) shows the heat spreader and upper shield. These photographs establish the arrangement. Spacing, dimensions, fasteners and attachment methods here belong to the prototype.

The floor has 111 obround through slots on 5.00 × 16.00 mm pitch within each bank. Full slots measure 2.60 × 13.00 mm. Eight shorter slots follow the curved EXT skirt. Use lengths 3.25, 5.25, 8.25 and 11.25 mm at |X| = 32.50, 37.50, 42.50 and 47.50 mm, all ending at Z = 8.50. The compiler subtracts up to sixteen slots at a time and checks each batch for the expected change in Euler characteristic. After final mesh simplification it probes both ends and the centre of each opening plus its adjoining web. The four rows in the archived mesh span roughly −4 to +8, 12–24, 28–40 and 44–56 mm in Z. The first row follows the curved skirt in both the archived mesh and underside photograph.

Widening the slots from 2.50 to 2.60 mm keeps the projected open area despite the shorter ends. With two chords per quadrant an obround of length L and width W encloses `W(L − W) + W²/√2`. The old pattern gave 3,404.31 mm². Dividing actual punched volume by the nominal 2.20 mm stock gives 3,407.23 mm² for this pattern, within the 3,404–3,412 mm² design check. This measures opening area only. Airflow also depends on the narrower gap beneath the tray.

Two [rubber shoes](#front-foot-and-lower-band) with Ø45 × Ø23 mm contact annuli carry the front. The two rear feet continue the shell down to the same table plane. The compiler samples all four contact perimeters. At the front it also checks the annular bore, the 0.30 mm outer land and the nominal 6.70 mm driver passage across the vertices of the 32-sided cut. Allow for the 6.668 mm minimum across flats.

The [side detail](https://github.com/jeffqchen/N64Digital-Mini-To-Full-HDMI-Adapter/blob/1119e0bb3b786951b3f6c67af747b8e6b5791376/Pics/16.jpg) shows the rear foot as a broad dome under a raised sill. The [oblique view](https://github.com/jeffqchen/N64Digital-Mini-To-Full-HDMI-Adapter/blob/1119e0bb3b786951b3f6c67af747b8e6b5791376/Pics/17.jpg) shows the contrasting front shoe. This modified gold unit gives qualitative support to the underside view. It cannot establish the material or the exact dimensions.

Measure the [archived lower shell](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_bottom_asset.omg) in assembly coordinates, taking the lowest Y at X = −129.997 + i and Z = −100 + 0.4j mm. For each side keep 66 < |X| < 99 and −73.2 ≤ Z ≤ −40.8. Count samples below each height and convert the projected area to an equivalent radius `sqrt(count × 0.4 / π)`. The centroids below Y = 5 were (−82.82, −57.72) and (82.95, −58.20) in X,Z. The mesh is uncalibrated. Grid alignment, wear and left/right asymmetry limit this comparison.

| Height (mm) | Archive left radius | Archive right radius | Proposed radius, both sides |
| ---: | ---: | ---: | ---: |
| 1 | 7.64 | 6.96 | 7.61 |
| 2 | 9.56 | 8.99 | 9.15 |
| 3 | 10.98 | 10.71 | 10.57 |
| 4 | 12.27 | 12.01 | 11.90 |
| 5 | 13.52 | 13.35 | 13.32 |

[The earlier floor](https://github.com/CathedralOS/Nostalgia/tree/02e1dbe5/consoles/n64/hardware/enclosure) sat at Y = 1.60 throughout this area, with separate Ø11 pads at (±87, −36). Within 15 mm of (±83, −58) the lower-shell RMS difference fell from 2.29 to 0.23 mm over 3,516 stations. Compare only common returns between Y = −0.5 and +9. The 2.26 mm peak at (−88, −72) falls inside the shifted case counterbore. This comparison covers the rear footprints only.

[Form both walls](../../../../../tools/n64_cad_compile/console/sole.omg) before hollowing. Retain the EXT bed at Y = 1.60 and taper the two front lands up to the ventilated floor at Y = 5.60. Roll each rear foot from a 3.60 mm table radius through an 8.60 mm circular fillet into a tangent flank with 1.40 mm radial growth per mm rise. Use the same roll centre for the core with a radius reduced by the wall stock. [Section the finished shell](../../../../../tools/n64_cad_compile/console/sole_gauge.omg) on both axes and 32 rays per ring through the three height bands at 1, 3 and 5 mm and out onto the floor. Check the 2.20 mm contact web and both label beds. The old floor fails both the desk contact and the outer ring checks. Confirm actual stability and wear under load.

Offset the plinth along the planar normal of a half ellipse with semiaxes 52 and 29 mm. Place its forward extreme at Z = 3.90. The tapered sides continue tangent to the curve past the rear edge. Sample the finished return against the archived Y = 3.50 crossing at four X stations on each side. These checks reject the previous straight return at Z ≈ −14.5. The section check allows 0.85 mm variation in height, accounting for the 0.40 mm sampling step and observed left/right differences.

Over |X| < 52 and −20 ≤ Z ≤ 10 use the same grid and filter as the foot comparison. At 6,053 common stations the lower-shell RMS difference from the archive fell from 3.11 mm with the straight return (109.2 mm wide with R17 corners and 0.17 mm draft per mm rise) to 0.86 mm. The 6.54 mm peak near (7, −20) is at the different release detail. This prototype uses a shallow fingernail relief and adhesive strips for the removable lid. Check access with a physical sample.

### Front skirt and driver land

Check the returned skirt under the ports separately from the feet. At X = ±35, ±50 and ±63.2 mm take the greatest Z on each [finished section](../../../../../tools/n64_cad_compile/console/underbody.omg) at Y = 7.125, 10.125 and 13.125 mm. The setback between the last and first cuts is 7.09–7.72 mm on the [direct reduction](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_bottom_asset.omg) and 8.13–8.85 mm on the [reconstruction](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/assets/n64_console_bottom_asset.omg). Both derive from one uncalibrated scan. Use the range to check form. Neither reduction establishes a tooling tolerance or an accurate lip radius.

The [front skirt](../../../../../tools/n64_cad_compile/console/shoulder.omg) follows a common bow between the foot lands. On the exposed profile, advance from the 0.9055 scale station at Y = 3.40 to 0.9265 at Y = 10.26 and then return to the wall by Y = 10.88. Add 0.00024 X² mm of setback to the stock profile, plus 0.88 mm at the knee and 1.52 mm at the lip. X here is the unscaled perimeter station. Fade the setback and the change in height over the 17 mm before |X| = 79. The floor trim removes the low station at the centre. At each of the six skirt checks keep 6–10 mm of return and 0.20–1.85 mm of positive draft across the lower interval.

To reproduce `SKIRT_PROFILE`, take the greatest Z in the same frame at |X| = 4, 13, 21, 29, 37, 45, 53 and 61, at Y = 7.625, 9.375 and 12.875. Compare both sides separately with the direct reduction. [The previous screw land](https://github.com/CathedralOS/Nostalgia/tree/5d447280/tools/n64_cad_compile/console) produced 1.667 and 3.447 mm RMS error, peaking at 4.380 and 6.545 mm. The new bow gives 0.213 and 0.175 mm RMS with 0.708 and 0.455 mm peaks. The check requires RMS below 0.50 and peak below 0.90 mm. The intervening edge still needs radius and height measurements. For example, at X = 13, Y = 10.625 the direct reduction reaches Z = 89.26 while this part reaches 87.93. Shift the same cut down by 0.50 mm and the readings are 84.24 and 84.29. The near-horizontal return makes fixed-height depth readings sensitive to small vertical registration errors.

Locate the [middle case screw](nus001_datums.omg) at X = +12, Z = 78 mm. The previous Z = 82.30 required a protruding strip under the front panel. The underside photograph supports an off-centre bore but the reduction does not preserve its axis. The new 4.80 mm radius tower clears the board front by 0.70 mm. Form the upper receiver against the uncut expansion ledge, then machine the pocket across the joined material. [Fastener checks](../../../../../tools/n64_cad_compile/console/fastener_stack.omg) require a full first material span near the outer surface of each tower in 32 directions. The lower spans join the floor to the joint and the upper spans reach the lid seat or roof. Recheck the lid release, adhesive strips, light guide travel and PCB head access whenever this post moves.

Keep a 2.20 mm wall around the 3.35 mm radius counterbore. At 17 points on its forward 5.55 mm radius the floor must be continuous from Y = 5.60 to 7.80 mm. A 2.00 mm head in a 2.40 mm recess sits 0.40 mm below the opening. A 5.60 mm head across corners leaves 0.534 mm radially for the driver wall and clearance. Verify bit availability, access, tightening loads, mould access, local sink and wall thickness on a physical sample.

### Front foot and lower band

The dark band beneath each front ledge in the three-quarter photo has appreciable depth. With the camera from [loaded](../../../../../tools/n64_mechanics/landmarks.omg), image column 1290 on the 1600 × 859 comparison shows the housing joint around row 675 and the ledge around 729 in the photo. The previous model matched these within about three pixels but ran out of material at row 735. The photo shows the foot to about row 752. The underside photo places a wide ring around each screw. These images establish the arrangement and apparent proportions. The figures above are prototype dimensions.

At Y = 7.125 mm take the largest Z for each integer |X| from 79 through 125 mm on both sides of the direct reduction. Search for the centre that minimises the variance of the 94 radii. At 0.10 mm steps over X = 100–103.5 and Z = 66–69, the best centre is (102, 67.2) mm, mean radius 23.42 mm and RMS radial residual 0.225 mm. Align the shoes with X = ±102 and retain Z = 67.5 to share the perimeter centreline. The two driver axes remain independent.

The [drafted return](../../../../../tools/n64_cad_compile/console/sole.omg) starts under the outer ports. It follows the shoe around to the side, leaving a channel between the skirt and the circular support. Turn the section at Y = 7.18 with draft rising from 0.05 to 0.405 mm per mm of height. Intersect parallel offsets for the cavity. Cut to Y = 10.22 in front and Y = 8.15 beneath the tray, preserving nominal clearance of 0.65 mm to the steel. The [tray check](../../../../../tools/n64_cad_compile/console/louvers.omg) tests the entire finished shell.

At Y = 7.125, `CHANNEL_PROFILE` samples every integer |X| from 64 to 96 mm independently on the left and right. The [previous skirt](https://github.com/CathedralOS/Nostalgia/tree/69151894/consoles/n64/hardware/enclosure) failed at 8.97 and 8.99 mm RMS with peaks above 29 mm. The new return measures 0.705 and 0.670 mm RMS with peaks of 2.914 and 3.026 mm. Keep both raw RMS errors below 0.85 mm and peaks below 3.50 mm. At the tangent |X| = 75 the measured Z values differ by 5.94 mm, so a symmetric return has a peak of at least 2.97 mm. These are form checks against a reduction of a single scan.

The [lower wall](../../../../../tools/n64_cad_compile/console/shoulder.omg) below the ledge follows the shoe axis. On the circular portion the nominal outside radii are 22.94, 23.68, 24.02 and 26.25 mm at Y = 5.56, 6.64, 9.24 and 11.13 mm. The last station meets the side wall below the wider joint at Y = 30. Leave the circular section on the two straight approaches. A uniform inset from the joint puts the lower wall too far out at the tangent.

At |X| = 110 and Y = 9.375 through 10.625 the [direct reduction](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_bottom_asset.omg) advances by 2.003 mm on the left and 2.030 mm on the right. The [prior return](https://github.com/CathedralOS/Nostalgia/tree/0a93aa0a/consoles/n64/hardware/enclosure) only began at Y = 10.56. Check the 1.30 mm rise from Y = 9.375 at both feet and keep the three higher windows at the middle and outer ports. Require over 1.25 mm of advance in each of these sections.

[Inspection data](../../../../../tools/n64_cad_compile/console/apron/lower_reference.omg) cover every integer |X| from 97 to 125 mm on both sides of each horizontal cut. Each entry gives RMS and peak errors in projected Z, in mm. Check each side separately.

| Cut | Y | Prior left | Prior right | Left | Right | Limits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `TOE_PROFILE` | 7.125 | 1.612 / 4.088 | 1.474 / 2.578 | 0.676 / 1.352 | 0.663 / 0.991 | 0.75 / 1.50 |
| `STEP_PROFILE` | 10.125 | 0.873 / 2.290 | 0.252 / 0.562 | 0.591 / 2.138 | 0.346 / 0.761 | 0.75 / 2.50 |
| `LIP_PROFILE` | 13.125 | 1.531 / 2.591 | 1.588 / 2.138 | 0.306 / 0.522 | 0.396 / 0.638 | 0.50 / 0.85 |

The step at X = −125 remains the largest miss. The measured left and right depths there differ by 1.877 mm, and the right step alone was closer on the prior return. Above the ledge, Y = 18.125 gives 1.02 and 1.03 mm RMS over the same widths. A registration and draft survey of real parts is still needed before tooling.

At each [front shoe centre](nus001_datums.omg) (±102, 67.5) mm in X,Z the rubber bears on a conical land. Start at radius 11.50 and Y = 4.00, then rise 0.132 mm per radial millimetre to Y = 5.452 at radius 22.50. The rubber flares to radius 23.35 just above the table. The [two-chord shell toe](../../../../../tools/n64_cad_compile/console/shoulder.omg) turns into the drafted band above the shoe. Between Y = 5.61 and 9.23, require 64–76% of its run by Y = 6.67, near a quarter ellipse at 45°. A straight bevel would advance only 29%. The [section checks](../../../../../tools/n64_cad_compile/console/underbody.omg) require positive draft below 0.60 mm between Y = 6.95 and 9.16, then a step exceeding 1.25 mm by Y = 13.25.

Sample the lowest shell Y at absolute X = 71 + 0.5i and Z = −85 + 0.5j mm. Keep radii 11.50–22.50 and common returns between Y = 0 and 16 mm. Against the direct reduction above, replacing the flat Y = 1.60 seats reduced the left and right RMS differences from 3.52 and 3.68 to 0.43 and 0.55 mm (4,634 and 4,578 samples). The largest differences are 2.31 mm at (−121, 67) and 2.33 mm at (83, 66). Against the alternate reconstruction the new errors are 0.43 and 0.60 mm RMS. The prototype retains continuous stock around the driver opening. The local reliefs and additional small holes visible in the underside photograph need measurements before duplicating the attachment.

Make two copies of [the exported shoe](../../../../../tools/n64_cad_compile/console/sole.omg) and translate each from its bench origin as recorded in `parts.json`. At every vertex and chord midpoint the compiler checks three radii on the bearing and two on the flared edge, across both feet. It checks bench contact, seat height, continuous stock and clearance outside the bearing. The [assembly test](../../tests_audit.omg) sections both installed copies against the delivered lower shell. This is unloaded contact with no adhesive allowance. Determine hardness, attachment, bond thickness, wear and creep from physical parts before production.

### EXT lid and access

The 97.00 × 24.60 × 1.10 mm lid fits a 97.50 × 25.10 mm recess. Attach two replaceable 7 × 15 × 0.20 mm pressure-sensitive strips to the wings centered at X = ±42.50 mm, Z = −35.50 mm. The half-round finger relief gives access for peeling the lid. Replace the strips after removal and qualify peel strength and any residue on the chosen polymer.

[An independent EXT adapter project](https://github.com/bigbass1997/n64-ext-adapter/blob/4134b8366b73d6ba7cdbce10a60f24ef8c36532e/README.md) reports an approximately 65.2 × 2.6 mm female opening on 2.50 mm pitch. The former 61 mm case opening could not accommodate that width. The 73.20 × 21.00 mm opening clears a proposed 68 × 10 mm body below the board. The former 71 mm body occluded 0.80 mm of each unoccupied Ø2.60 [J1 collar drill](edge/README.md#routed-mating-edge). The body now clears each bore by 0.70 mm and has 1.00 mm walls at the ends of the rim. A centered Ø3.80 collar below the board would have 0.10 mm nominal radial clearance. Keep these drills empty. No collar is fitted or qualified. The adapter is explicitly untested. Its listed 1.2 and 1.6 mm PCBs sum to 2.8 mm, exceeding its stated 2.6 mm target. Check the hardware directly before choosing a connector. The EXT body is a mechanical envelope without contacts, artwork, retention or a verified interface to J1.

### Cooling and shielding

The [formed tray](../../../../../tools/n64_cad_compile/console/shields.omg) spans 221.00 mm in 0.50 mm stock with 0.60 mm inside bends. Its web runs forward to Z = +60.50. The rear trim follows the power cutback at Z = −54.10, then steps between X = 35 and 38 to reach Z = −65.50 under A/V. Two integral side tabs extend to Z = −71.00 beside the rear corner posts, making the full length 131.50 mm. They extend 2.00 mm beyond the last side intake. Leaving the old tabs at −74.50 mm dropped the measured case clearance to 0.145 mm. The shortened flanges clear by 0.620 mm. Verify both ends at Y = 16.40 mm on sections 0.05 mm either side of the termination. Set the web at Y = 11.00 mm on four 10 × 10 × 3.20 mm compressed adhesive-backed insulating pads centered at X = ±74.50, Z = ±38. Three round reliefs clear the rear PCB bosses. A 74.80 × 13.50 mm punch clears the downward-facing EXT body. The folded sides rise to Y = 25.60, above the side openings and 1 mm clear of the PCB edges. Leave the ends open.

The [package stacks](thermal_stock.omg) use fixed cuts for the aluminium blocks. U1 takes 19 × 19 × 12.50 mm, U2 takes 23 × 23 × 12.10 mm and U3 and U4 each take 9 × 15 × 13.10 mm, in X × Z × height order. Set the top face at Y = 32.70. Bond to the underside of the 0.60 mm steel bridge at Y = 32.80 with a 0.10 mm conductive adhesive film. Each package bears on a 1.20 mm insulating thermal pad compressed to 1.00 mm, cut to the same footprint as its block.

[Heat fit](../../../../../tools/n64_cad_compile/console/heat_fit.omg) checks the closed block, pad and bond volumes, confirms the sheet covers each centre and four corners and measures block clearance to the formed steel. It checks clearance to every populated top package envelope. Allow 10–25% pad compression and 0.50 mm minimum inset from each package edge. A change of package height or plan dimensions can fail this check. The `console` build emits `n64_slug_u1` through `n64_slug_u4` in STL and faceted STEP at assembly position. Package envelopes, adhesive thickness and pad compliance need verification against real parts.

The 44 mm deep bridge spans Z = −23 to +21. Move the rear bend only. An earlier centred 44 mm part interfered with the power linkage at the rearward end of the slider stroke. A proposed 176 × 36 × 0.10 mm thermally conductive adhesive layer joins the bridge to the 2.00 mm aluminium spreader at Y = 33.50. Both spreader bends follow straight lines along X. The rear return ends at Y = 46.50 beside the Game Pak guide. The previous 49.00 mm fin would foul the new roof clearance envelope. Removing 2.50 mm from this edge leaves 2.55 mm between the spreader and roof. Recheck thermal resistance on hardware. The front return follows the fall of the roof under each shoulder. The cutting outline rises from Y = 48.00 at X = ±60 to Y = 62.00 at X = ±32 and stays level across the centre. Round the four changes of slope to R8 in the flat blank before bending. A vertical probe at the original corners on the generated mesh reads Y = 61.77 at X = ±32 and Y = 48.23 at X = ±60. The opposing arcs preserve the volume of the linear taper. This is a prototype edge profile. The interior photograph does not establish the shape along the hidden face of the spreader.

#### Upper shield retention

Use the [five existing Ø2.60 mm PCB holes](nus001_datums.omg) at the four clamp stations and the RF station near RA8. The latter serves as an insulated support. It cannot serve as an electrical shield bond. The [thermal stock model](thermal_stock.omg) uses the Fabrica M2 socket cap screw dimensions.

1. Turn five steel posts Ø3.80 × 15.60 mm. The `console` export includes one `n64_clamp_post` master at the first mounting site. The Ø1.60 × 5.60 mm blind bore represents the drill size. Allow for the drill point and tap runout and tap M2 × 0.4 from the board side.
2. Fixture the post ends to the underside of the steel cap and weld before bonding the aluminium blocks or spreader. Control the 15.60 mm finished height. The compiler samples the flat sheet land at the centre and four corners of a 4.10 mm square at each post. Weld penetration, heat distortion and any flash require process trials.
3. Fit Ø4.20 × 0.40 mm insulating washers with Ø2.20 bores to both faces of the PCB. Insert the five fully threaded M2 × 6 socket screws upward from below before installing the tray. Allow 3.60 mm nominal engagement with 2.00 mm drill depth remaining. Use a 1.50 mm hex drive. The solid shows the thread root. The board and washer checks use the major diameter.
4. Verify that the pads compress evenly under the chosen preload. Confirm screw and insulator grades, creep, thread class, board flex and electrical clearances before fabrication. The compiler screens the full washer radius against other holes, packages, pads and via annuli. The routing and insulation need separate electrical review.

The [exploded assembly](../n64_mesh.omg) opens the tray, retracts the screws with the lower insulators, then lifts the cap, bonded blocks, upper insulators and spreader together. It illustrates clearance. Thread rotation and pad recovery are omitted.

The formed RF tray and aluminium [spreader](../../../../../tools/n64_cad_compile/console/shields.omg) each have separate FCAD v4 exposure channels for free and installed positions. The [workbench](../n64_mesh.omg) pairs the tray with the lower housing and the spreader with the upper. The 330 mm sample radius encloses the housing diagonal. The seated channel includes the corresponding housing and all its openings, with 128 cosine-weighted rays per corner before area averaging. Moving either part out of registration, hiding the cover, making it translucent or using a cutaway selects the free-part channel. This is a two-pose approximation to local illumination. It excludes reflections and other blockers such as the inserted cartridge.

The [teardown view](https://github.com/borti4938/n64adv2_pcb/blob/fbdcbedef0db11190e296cecda44dcd484c24a69/doc/img/Screws_inside.jpg) shows a bright metal span across the board and a folded rear edge. It also shows fasteners through the plate and a central interruption on the front edge. The proposed bonded stack has a continuous raised front return instead. Check the folded blank and the memory bay against the chosen board revision. They are not interchangeable with the photographed assembly.

#### Vent paths

Count the openings independently of the roof profile. The [Evan-Amos three-quarter view](../../../../../tools/n64_cad_compile/console/controls/README.md) and [Céréales Killer’s loaded console](https://commons.wikimedia.org/wiki/File:Nintendo_64_with_Mario_Kart_64_cartridge_20040725.jpg) each show 19, including a short opening at each end. The [archived reconstruction](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) has 17 at 6.20 mm pitch in a section at Z = −7. Its 2.90 mm width, outer station at |X| = 49.60 and roof heights remain secondary dimensional references. At 1600 × 859 the central photo openings are about 17 pixels apart. Most project about 29–35 pixels long, with the two outside openings about 10–13 pixels long.

Use the [direct Wesk conversion](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) to resolve the conflict. Keep the archived assembly coordinates. It has both filled triangles and incomplete sidewalls, so measure the pitch, back edge and front ends independently.

1. In each half, sample the highest Y at |X| = 0…55.875 in 0.125 mm steps, Z = −9…8 in 0.50 mm steps. Over points without material at or above Y = 50, sum `cos(2π X / p)` for each trial pitch p = 4.60…6.50, step 0.01 mm. The largest sum occurs at 5.38 on the left and 5.27 on the right. A 5.50 mm pitch also projects too wide in both photographs. The [design](nus001_datums.omg) uses 5.32 mm pitch, 2.65 mm width and 2.67 mm nominal webs. Keep the 5.30 mm measurement stations below fixed when evaluating a pitch change.
2. Check where the rear land ends. At X = 0 the direct conversion drops from Y = 55.638 at Z = −9.875 to 52.830 at −9.750. At X = −0.50 the opening is through by −9.50. At X = ±16.8 it begins near −10. Set the common rear edge to −9.50. The centreline change of slope alone cannot prove an opening.
3. Estimate where the front walls meet the trough. Sample the uppermost Y at Z = −10…17 every 0.125 mm. At each centre X below, compare 19 points from X − 1.125 to X + 1.125 at 0.125 mm pitch to the mean of the adjacent lands at X ± 2.65. Round X to the nearest 0.125 mm and reflect across X = 0 within each half. Count an opening when at least ten heights are missing or more than 1.00 mm below that mean. Add half a step to the last such Z. The half-step precision identifies grid cells. Repeat with a 2.00 mm drop and the last estimate at |X| = 42.40 moves from 0.4375 to 0.0625. Keep both half-centre estimates. At |X| = 47.70 the archive is too fragmented to locate either endpoint reliably.

```text
 |X|    0       5.30    10.60   15.90   21.20   26.50   31.80   37.10   42.40
−X Z   14.9375 14.6875 13.8125 13.3125 11.9375  9.9375  7.6875  5.0625  0.4375
+X Z   15.0625 14.6875 13.5625 13.1875 11.9375 10.0625  7.6875  5.0625  0.4375
```

Fit a common front boundary to these 18 estimates by least squares. For a straight centre of half-width T and transverse radius Rx use `u = max(0, abs(X) − T) / Rx` and `Z = apex + Rz × (sqrt(1 − u²) − 1)`. Search Rx + T from 49 to 199 mm in 0.05 mm steps. For circles fix Rz = Rx and test T from 0 to 10 mm in 0.20 mm steps. For ellipses set T = 0 and solve for Rz and apex. For the first clearance fit impose Z ≥ −5.65 at |X| = 48.95. The revised fit requires Z ≥ −5.53 at |X| = 49.19. The new outer gauge centres are at |X| = 47.88. With 0.05 mm placement error and 0.25 mm minimum clearance in each axis the limiting front corner reaches (49.18, −5.55). This fit reserves another 0.01 in X and 0.02 in Z. Solve on that boundary if the unconstrained fit violates it. Verify clearance again in 3D.

| Front profile | T mm | Rx / Rz mm | Apex mm | RMS / peak mm | End at 47.70 mm |
| --- | ---: | ---: | ---: | ---: | ---: |
| Circle | 0 | 71.100 / 71.100 | 14.987 | 0.323 / 0.630 | −3.388 |
| Short straight and circle | 2.60 | 63.850 / 63.850 | 14.693 | 0.287 / 0.627 | −3.960 |
| Ellipse | 0 | 49.950 / 30.197 | 14.751 | 0.207 / 0.500 | −6.485 |
| Ellipse with clearance | 0 | 57.400 / 42.913 | 14.851 | 0.254 / 0.551 | −4.191 |
| Ellipse with placement allowance | 0 | 59.700 / 47.072 | 14.868 | 0.270 / 0.558 | −3.898 |

Use the last fit. The unconstrained ellipse leaves only 3.015 mm at the outer centreline for a 3 mm gauge and both clearances. [Fabrica's slot sketch](https://github.com/CathedralOS/Fabrica/blob/da795ee/source/geometry/solid_kernel/core/sketch2d.omg) follows the ellipse across each opening and rolls into the straight sides with 0.45 mm tangent corners. Lengths along the centrelines vary from 24.368 to 5.413 mm at the new pitch. The end length and corner radius remain design choices pending a physical section.

Check `GRILLE_ENDS` on the finished upper at all 18 estimates. Require the opening to end within 0.80 mm of each target and RMS below 0.35 mm. Use [Fabrica’s projected interval](https://github.com/CathedralOS/Fabrica/tree/e666731c/source/geometry/reference#measure-a-clear-opening-through-a-part) through the entire part and require the rear edge within 0.10 mm of Z = −9.50. Repeating the [check on the STL](../../../../../tools/n64_cad_compile/review/README.md#inspect-the-console-grille-on-an-exported-stl) gave the same 0.271 mm front RMS and 0.552 mm peak as the solid. The previous fit measured 0.253 and 0.548 mm respectively. The wider ends trade 0.018 mm of RMS for through-clearance under placement error. The preceding 5.30 mm pattern with a flat middle failed at X = 0 despite passing all 60 historical heights.

##### Crest and returns

Follow the break from the centre at Z ≈ 18.5 to the wings at Z ≈ −1.5, in front of the through slots. The two photographs show a narrow edge around the vent. Neither determines its radius. In the [direct Wesk conversion](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg), a section at X = 35.5 reaches the crown near Z = 13. In the [previous design](https://github.com/CathedralOS/Nostalgia/tree/581843bb/consoles/n64/hardware/enclosure/console) that turn drifted towards Z = 16. Its grille passed every sampled height and local dihedral check. The previous fit had excluded heights more than 0.65 mm from its predecessor. This could discard the very edge it was meant to recover.

[Register the sections](n64_console_surface.omg) in the assembly frame, X right, Y up and Z towards the sockets. Each measured column has nine (Z,Y) stations running from the trough to the front land. [Fabrica's section registration](https://github.com/CathedralOS/Fabrica/blob/f856baf/source/geometry/solid_kernel/sections/rails.omg) maps corresponding stations across the width. Use a twelfth exterior column at |X| = 56.2 to return the edge to the surrounding deck. The core retains eleven columns before the offset. A normal offset of the tight exterior folded back through itself in trials. Both skins share the same subdivision addresses. Split the entire transition between the slot ends and the crest, including diagonals. Quarter the central return where the tangent turns fastest.

To inspect the inputs and repeat the profile checks, use the assembly frame without re-scaling any archive.

1. Take the uppermost Y hit on each side of the direct conversion. Sample Z = −9 to +25 in 0.125 mm steps. Separate the slots from the outer lands. Follow the rapid loss of slope, then take a 4 mm chord across it. In [the grille check](../../../../../tools/n64_cad_compile/console/grille_reference.omg), `y` is the average of the two crest heights and `sag` is the average height above that chord. Compare the finished part against both quantities on **each** side. For example at |X| = 3.1, Z = 18.5, the two heights above the chord measure 2.402 and 2.219 mm. At |X| = 49, Z = 3.0 they measure 0.339 and 0.390 mm. These are registration targets from a triangulation. They do not establish the original radius.
2. Fit the station coordinates with the subdivided surface in place. Preserve the measured arc and transverse crown. The first refit moved only the fourth through eighth (Z,Y) pairs at fixed |X| ≤ 40.5. The end refit extends through |X| = 56.2 and allows movement from the third pair. At |X| = 40.5, 45, 49 and 52.7, also fit the mean direct heights from 4 mm before to 3 mm after the nominal break at 1 mm intervals. Compare chord rise at the paired bend position and 0.625 mm to each side to limit drift. Evaluate the bend on the resulting triangles, including the shoulder at Z − 4. Penalize errors in crest height and signed rise, large individual dihedrals and excursions from the legacy lands. At this stage keep the same core, openings and 562 subdivisions per skin. Three decimals preserve the resulting triangulation. They do not imply scan accuracy.
3. Compile with `n64_cad_compile console` and compare `GRILLE_OUTLETS`, `GRILLE_ENDS`, `GRILLE_CRESCENT`, `GRILLE_TURN`, `GRILLE_HOLDOUT`, `GRILLE_SHEET` and `CASE_BLANK`. Inspect a fresh `four-vents` and `loaded` capture in [the mechanical inspector](../../../../../tools/n64_mechanics/README.md). Check the outer end as well as the centre. A short shadow or a low dihedral peak cannot identify a misplaced edge.

| Finished upper, same X and Z | Crest RMS / peak mm | Height above chord RMS error mm | Smallest fraction of reference rise | Legacy land RMS / peak mm |
|---|---:|---:|---:|---:|
| 581843bb | 0.649 / 0.780 | 0.782 | 0.029 | 0.127 / 0.521 |
| 7febbb15 | 0.144 / 0.218 | 0.494 | 0.385 | 0.414 / 0.960 |
| Shoulder refit | 0.141 / 0.218 | 0.394 | 0.410 | 0.423 / 0.950 |
| End refit | 0.152 / 0.313 | 0.382 | 0.421 | 0.424 / 0.954 |
| Full ellipse | 0.152 / 0.313 | 0.382 | 0.421 | 0.425 / 0.954 |
| Steeper approach | 0.159 / 0.313 | 0.332 | 0.421 | 0.427 / 0.951 |
| Outer return | 0.159 / 0.312 | 0.332 | 0.421 | 0.427 / 0.951 |

The 7febbb15 upper passed the previous 0.50 mm rise RMS and 20% minimum fraction limits. At |X| = 9.3 the crest height was within 0.02 mm of the direct target, yet the shoulder at Z = 14 stood 1.83 mm above the two-side mean. The first shoulder refit reduced this to 1.46 mm. Its rise across the 4 mm chord is 1.654 mm against a target of 2.119 mm. The steeper approach leaves 1.22 mm of excess height at Z = 14 and delivers 1.692 mm of rise. Some loss of curvature remains. Require all 20 signed readings, crest height RMS below 0.30 mm and peak below 0.50 mm. Require rise RMS below 0.43 mm and more than 40% of the reference rise in **every** section. These are regression limits on the design. A chord cannot establish the true fillet radius.

For the steeper approach change only the fourth through eighth exterior pairs at |X| ≤ 40.5. Include the two-side mean height at Z − 4 as well as the crest and 4 mm rise. In order of increasing |X| = 3.1, 9.3, 18, 24, 30, 35.5 and 40.5, use 62.48, 61.88, 62.35, 62.55, 62.58, 62.23 and 61.71 mm. Check both the subdivided blank and the punched part. Even after resolving the core conflicts below, two trial surfaces left 10.09° and 10.20° breaks near the centre. Penalize large changes of normal more strongly within |X| < 14 and Z > 15.5. Keep the slot sketch and 607 local subdivisions per skin.

Track position separately in `GRILLE_LOCATION`. Call [Fabrica’s bend locator](https://github.com/CathedralOS/Fabrica/blob/97a1eb6/source/geometry/reference/README.md#locate-a-moving-ridge-or-hollow) on 57 consecutive vertical hits at 0.125 mm pitch. Compare the largest positive rise over a 4 mm chord at 25 centres spanning Z ± 1.5 mm. Require complete coverage, an interior maximum and a positive lead over the next sample. Keep the two sides of 465c0294 separate. Their strongest bends can occur at different Z even when the mean height looks right.

The 20 offsets have 0.435 mm RMS error on the first refit, 0.377 mm on the end refit and 0.383 mm after steepening the approach. The largest drops from 1.250 to 1.000 mm on the left at X = −30.0. That peak lies 1.125 mm before the nominal station in the reference and 0.125 mm before it on the current part. The central dihedral and crest height errors increased while the end dihedrals and the chord errors decreased. These are discrete estimates, sensitive to ties and the triangulation of the archive. Report displacement for review and avoid inferring a physical tolerance from these samples.

Before cutting, keep the sixty land heights at X = ±9.3, ±21.7, ±35.5 and ±41.0 as regression constraints. A trial improving rise RMS to 0.456 mm missed the legacy peak limit at 1.017 mm. Another reached 0.446 mm but left essentially zero reserve at X = 21.7, Z = 7. The first refit left 0.050 mm there. The end refit leaves 0.046 mm to the worst of these regression limits. The direct and reduced conversions share a source and neither is calibrated to a particular mold.

##### Between-station checks

For an additional check between fitted columns, sample the uppermost Y on both sides of 465c0294 and each exported upper. Use the paired (|X|, Z) stations below, in mm. These stations were excluded from the fit.

```text
|X|   2.1    4.5     7.5    10.5    13.5  16.5    19.5   22.5   25.5    28.5    31.5  34.5    36.8    38.0   39.5
 Z   18.5   18.375  18.125  17.875  17.5  17.125  16.75  16.25  15.625  14.875  14.0  12.875  11.875  11.25  10.5
```

From Z − 4 to Z + 2 at 0.125 mm pitch, measure each direct hit to the nearest segment of the exported YZ section within ±2 mm in Z, sampled at the same pitch. Never connect across missing hits. Repeating these 1,470 point comparisons at full decoded precision gives 0.362 mm RMS and 2.436 mm peak on the first refit. The end refit gives 0.344 and 2.409 mm. With the initial revised openings those values worsen to 0.405 and 4.076 mm. With the clearance allowance they measure 0.408 and 4.076 mm. Steepening the approach gives **0.345 and 3.888 mm**. Keep this result. At X = −4.5 and Z = 14.375 the archive has Y = 59.895. The new opening is through there. Its first subsequent top sample at Z = 14.750 has Y = 63.953 before steepening and Y = 63.764 afterwards. A vertical wall can be absent from an upper envelope.

Also intersect each triangle of each finished part with the same X plane. Measure the shortest distance from every one of the same 1,470 archive points to these YZ segments, including vertical walls and the underside. This broader search gives 0.333 / 1.061 mm on the first refit, 0.315 / 0.986 on the end refit and 0.304 / 0.906 on the initial revised openings (peak at X = 13.5, Z = 13.5) and 0.304 / 0.949 with the clearance allowance (peak at X = −4.5, Z = 14.375). After steepening, RMS / peak are 0.242 / 0.821 mm. The peak returns to X = 13.5 and Z = 13.5. A nearby inner face can satisfy this distance test. It cannot resolve the difference in opening coverage. Confirm wall position and through depth on physical sections before tooling.

Also compare the same 1,470 direct points to the closest triangle anywhere on the upper STL without part identifiers. Use [Fabrica’s unsigned surface distance](https://github.com/CathedralOS/Fabrica/blob/745b0d43/source/geometry/solid_kernel/relations/proximity.omg) without assuming equal X. The RMS / peak fall from 0.300 / 0.905 to 0.239 / 0.820 mm. Both peaks are at X = 13.5 and Z = 13.5. On the 480 points from Z − 4 inclusive to Z − 2 exclusive, RMS drops from 0.455 to 0.345 mm. Twelve archive points still fall into an opening on the new part. The low error near a vertical wall can hide that difference.

The surface remains shallower than the conversion at **all 30 sections**. On each vertical YZ section, centre a 1 mm chord every 0.125 mm from Z − 2.5 to Z + 0.5 and take the largest uphill angle. Using readings rounded to 0.001 mm, the RMS difference from 465c0294 falls from 7.51° to 6.53°. The largest remaining difference is at X = +38.0. The conversion reaches 52.69° there and the STL only 40.10°. The matched `four-vents` captures show a narrower highlight along the central approach in `vent-crest` and a broad, soft return in `vent-end`. Check these angles even when distance limits pass.

Extend this independent comparison along the two returns using the same pitch and bounds at the following additional paired stations. Each side contributes 980 points. The left RMS / peak falls from 0.218 / 0.533 mm to 0.204 / 0.451 mm. The right RMS falls from 0.230 to 0.228 mm and its peak rises from 0.459 to 0.468 mm. With the steeper approach the left and right RMS / peak read 0.198 / 0.455 and 0.226 / 0.468 mm respectively. With the revised outer return they read 0.198 / 0.455 and 0.226 / 0.462 mm. All 3,430 reference heights and corresponding segments were present. These are directed distances to sampled polylines. They do not bound the surface error between sections.

```text
|X|  41.25 42.0 42.75 43.5 44.25 45.15 45.75 46.5 47.25 48.0 48.75 49.5 50.25 51.0 51.75  52.5  53.25 54.0  54.75  55.5
 Z    9.5   9.0  8.5   8.0  7.5   6.875 6.25  5.5  4.75  4.0  3.25  2.5  1.5   0.5 −0.375 −1.25 −2.0 −2.5  −3.125 −3.5
```

##### Outer return

In the `vent-crest` view, the small rise behind the last slot near pixel (725, 218) on [53c64393](https://github.com/CathedralOS/Nostalgia/tree/53c64393) falls near X = −52, Z = −6. There the uphill angle over a centred 1 mm span was 5.82°. At the same station in 465c0294 it was 12.24° on the left and 10.15° on the right. The surface also stood 0.405 and 0.223 mm above those references at Z = −8. The revised part gives 8.81°, with offsets of 0.266 and 0.084 mm at Z = −8.

Adjust only Y on the outer four columns at |X| = 45, 49, 52.7 and 56.2. A trial extending the changes to the seventh pair produced a 14.22° break near |X| = 50.85, Z = 0.84. Extending the lateral subdivision by one column added 14 points per skin and failed to reduce the peak. Keep the 607 points and restrict correction to the first five pairs. The largest change lowers the station at |X| = 52.7, Z = −7.456 by 0.152 mm.

For an additional independent check, take 20 sections per side at |X| = 51.125…55.875 every 0.25 mm. At Z = −9.875…−4.125 every 0.25 mm, compare the uppermost direct sample to the nearest triangle of each exported upper STL, including the slot walls. On those 960 samples the RMS / peak change from 0.225 / 0.447 mm to 0.189 / 0.449 mm. Compare the uphill angle of a 1 mm chord centred at each station separately. Its RMS difference changes from 4.73° to 3.78°. At |X| < 53 the 384 directed distances improve from 0.254 / 0.442 to 0.158 / 0.312 mm. Farther out they worsen from 0.204 / 0.447 to 0.207 / 0.449 mm. The largest remaining distance occurs at X = 55.875 and Z = −8.625, where the outer wing is still too low.

##### Photographic review

Compare fresh `loaded` captures in both registered views. Fit P2–P4, the centres of both switch caps and the two cartridge ends at deck level. Keep the outlets out of the camera fit. For an image check, threshold grayscale at 32/255 and inspect eight-connected dark components. Coordinates start at the upper left.

| View and crop (x, y, width, height) | Landmark RMS / worst px | Centre dark region in photo | Centre in capture |
| --- | ---: | ---: | ---: |
| Evan-Amos 1600 × 859 (940, 175, 365, 144) | 9.37 / 15.40 | 32 × 22 at (1112, 264) | 24 × 22 at (1121, 253) |
| [Second view](https://github.com/KevinDaCruz/antunes-front/blob/c87df4c2bfb15190f00d478a599d624f963086c3/public/products/nintendo-64.webp) 800 × 800 (390, 263, 200, 36) | 2.39 / 3.98 | 7 × 15 at (496, 280) | 5 × 11 at (495, 284) |

The second row spans 171 pixels in the photograph and 172 in the capture, down from roughly 180 at 5.50 mm pitch. The model still looks narrower and shorter at the centre. The projected geometric centreline in the first camera is about 52 px, the next-to-last openings 24 px and the ends 13 px. This estimate uses heights beside the apertures and ignores occlusion. At 20/255 the dark centre shrinks to 30 × 21 and 20 × 15 respectively in the first photograph and capture. Shadow, perspective and the visibility of the end walls affect the result. Avoid using a dark pixel run as the physical length.

Inspect both returns with `four-vents`. In plan the former long straight middle ends well short of the archive. The ellipse follows the crest through the whole bank. In low views the left lip still flattens briefly near the tangent and the inside corners on the right look angular at high magnification. Neither photograph resolves the outer radius or that small change in slope.

##### Through openings and stock

The 17-slot reconstruction places land at X = ±21.70 and Z = −9, 7 and 11. The new 19-slot pattern cuts all six positions. Preserve all 60 legacy samples on the blank and require the change of state at all six positions after cutting. Check four more positions at (−0.50, −9.375), (±16.8, −9) and (0, 14.50). Every one of these ten must have 1.80–3.20 mm of vertical stock before cutting and through air afterwards. On the finished upper retain the other 54 legacy samples and add six neighbouring lands from 465c0294. At Z = −10.50 use Y = 56.297 and 56.371 for X = +21.70 and −21.70 respectively. At Z = 7 and 11 use Y = 58.461 and 60.535 for X = +18.50, and 58.720 and 60.552 for X = −18.50.

`GRILLE_HOLDOUT` requires less than 0.50 mm RMS and 1.00 mm peak with more than 1.80 mm vertical stock on both sets. The blank reads 0.448 / 0.951 mm and the punched part 0.427 / 0.951 mm with 2.165 mm minimum stock in both. Compare the change in Euler characteristic after opening all 19 paths. Require air 0.10 mm inside and 1.80–3.20 mm stock 0.10 mm outside four edge midpoints per slot. Repeat at the front 0.70 mm outboard and at the forward extreme of the inboard corner. Locate that extreme by fitting a 0.70 mm disk under the curve using 129 chords, independently of the sketch solver. An earlier centre-only cutter failed the outboard test at X = −50.20 and Z = −4.693 with its original 18 mm radius.

The first full-depth trial left 3.365 mm of axial stock 0.10 mm ahead of the opening at X = −5.30. Raise the core at the fourth and fifth stations by 0.09 and 0.15 mm at |X| = 0, by 0.15 and 0.23 mm at |X| = 6, and by 0.06 and 0.09 mm at |X| = 12. Preserve the exterior in this step.

Steepening the exterior without moving the core left only 1.749 mm of stock at (5.000, 62.194, 13.526). Extending the correction into the upper bend produced two folds and eight unresolved triangle pairs. Advance the third, fourth and fifth core stations in Z by 0.03, 0.14 and 0.14 mm respectively through |X| = 18, then by half as much at |X| = 24. Hold Y and the upper bend fixed. The whole uncut blank has 1.825 mm minimum separation. On the punched part `GRILLE_RETURN` follows normals at selected centroids between Z = 8 and 24. Extend the search from 8 mm to the shell diagonal because normals on the new end walls can follow a web. The shorter search lost eight hits. Report exits more than 30° from opposed as grazing and keep them out of the measured thickness. Of 2,703 probes, 2,207 have opposing exits with a 1.931 mm minimum, 496 graze and none miss or remain ambiguous.

`GRILLE_TURN` compares the geometric normals on both sides of each edge at Y = 45…72. Include diagonals and require both normals to have a +Y component of at least 0.01, excluding vertical punch walls and the underside. These local design budgets catch a steep, irregular break between apparently acceptable height samples. The right and left shoulders are tested separately. Compare the full upper after punching. Extending the slots rearwards exposed an 8.46° edge near X = −35.69, Z = −9. Extend local subdivision from columns 18…28, rows 19…21 to columns 16…30, rows 19…22. This changes 562 additional stations per skin to 607. Relative to 2cf93239 the upper grows from 38,974 to 39,804 triangles and from 903,676 to 926,848 encoded bytes.

| Finished part check | Earlier grid (5df9c30b) | Shoulder refit | Full ellipse | Outer return | Limit |
| --- | ---: | ---: | ---: | ---: | ---: |
| Land heights after cutting, RMS / peak mm | 0.211 / 0.760 | 0.423 / 0.950 | 0.425 / 0.954 | 0.427 / 0.951 | 0.50 / 1.00 |
| Trough, abs(X) ≤ 57 and Z = −15…6 | 14.26° | 9.27° | 8.92° | 9.83° | 10° |
| Crest, abs(X) ≤ 37 and Z = 6…24 | 43.75° | 9.29° | 9.59° | 9.63° | 10° |
| Each shoulder, abs(X) = 37…57 and Z = 6…24 | 31.90° | 9.39° | 9.23° | 9.47° | 10° |
| Long slots, abs(X) ≤ 36 and Z = −10…6 (formerly −9…6) | 11.19° | 7.65° | 7.44° | 7.53° | 8° |

The grille also has a local sheet inspection. Within |X| ≤ 54, Y = 45…70 and Z = −11…8, test every triangle centroid whose normal is within 45° of either vertical direction. Each probe must see air outwards and one opposing skin 1.80–3.20 mm away inwards along Y. The mean uses projected area. Straight slot walls can acquire tiny slopes when quantized. Limit the total projection of excluded faces to a 0.001 mm strip around the bounding rectangles of the 19 full-size punches. The 1,884 probes cover 2,732.776 mm² in projection, with no stacked or ambiguous hits. Minimum, mean and maximum axial stock are 2.072, 2.437 and 2.928 mm. Check wall thickness normal to the surface separately.

The compiler checks the following passages and clearances on finished nominal meshes.

- The 111 floor intakes open into the 3.20 mm space below the tray. Locate the four tray pads between the punches, plinth and rear dishes. Check actual contact and at least 3.00 mm headroom on each 3 × 3 footprint grid. Each of 28 side vents admits two disjoint gauges from the exterior to X = ±108. A 2 × 2 mm gauge fits below the tray. A second turns up behind the opening through a 1 × 2 mm throat and over the raised edge. Their combined minimum sections total 168 mm² across the two sides.
- The middle 17 roof exhausts admit a 2 × 6 mm gauge at Z = −5.00. Each short outer opening admits a 2 × 3 mm gauge at Z = −7.35. All gauges span Y = 36.50 to 74.00, for 216 mm² of checked sections. The gauges moved from −4 and −6 to fit the common rear edge and shorter outer openings. The first pattern left 0.258 mm nominal clearance to the case. Moving an outer gauge 0.05 mm laterally reduced this to 0.209 mm. Test each gauge both at nominal and enlarged by 0.10 mm in width and depth, covering all independent translations up to ±0.05 mm in both axes. The revised pattern leaves 0.325 mm nominal and 0.275 mm swept clearance to the case. Both tests leave 1.000 mm to the spreader. This is a placement sensitivity study. It excludes tilt, tool error and shell deformation. The spreader clears the roof by 2.524 mm against a 2.00 mm requirement. Both gauge sets check for collisions with the relevant case and formed metal. Check tolerance accumulation and pressure drop separately before making any cooling claim. The projected area of an opening can differ from the section normal to the air path.
- The tray must clear the case by 0.35 mm and a conservative rectangular envelope of the board and footprint stack by 0.75 mm. The spreader must clear the Game Pak guide by 0.35 mm. The switch linkage checks add maximum excursion to the 0.35 mm static requirement. The lower bound on the adhesive space between steel and aluminium is 0.100 mm.

#### Side intake pattern

The [core and passage gauges](../../../../../tools/n64_cad_compile/console/louvers.omg) share 14 stations per side. Start at Z = −0.20 mm and step rearwards 5.20 mm. A 2.40 mm core leaves a nominal 2.80 mm web between apertures and 0.20 mm either side of the 2 mm gauges. The inclined inner cut rises from Y = 7.95 at |X| = 111.34 to Y = 11.80. The upper edge is at Y = 24.45. The rear three pairs meet the tapered wall earlier, at approximately 10.94, 11.52 and 11.74 mm on the slot centrelines. Probe for stock at Y = 9.50 and a clear opening at Y = 12.25 across every pair. Verify core withdrawal and draft before molding.

[The archived lower shell](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_bottom_asset.omg) retains all 28 slots in a section at Y = 18.13. Sweep both sides in Z from −77 to +7 mm in 0.05 mm steps. At each step classify the outermost intersection beyond |X| = 103 mm on each side. Fit a straight line through the 14 gap midpoints against their indices. The left pitch is 5.19 mm and the right 5.20 mm. The first centres are −0.03 and −0.29 mm. The 2.40 mm width is a clearance choice. Individual archived widths range from 1.55 to 3.00 mm. The [earlier reduction](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/assets/n64_console_bottom_asset.omg) closes many slots. Both derive from the same uncalibrated Wesk scan. Their differences are reconstruction uncertainty.

The [lower perimeter](n64_console_surface.omg) retains the rear width for the RF tray. The side returns towards the upper wall through an eased linear taper between Z = −74 and −25 mm and rejoins the existing front shoulder before the foot. A single quintic blend over the full run produced a 0.07 mm reversal near the middle. The linear run with rounded ends preserves increasing width along the 14 upper edges.

For a holdout comparison, recover the [previous pair](https://github.com/CathedralOS/Nostalgia/tree/a2e8a056/consoles/n64/hardware/enclosure/assets) and the new case at the same assembly datums. Measure centres in separate Y = 15.63, 17.63, 19.63 and 21.63 sections. Scan Z = −78 to +24 in 0.20 mm steps and exclude |X| below 109 to clear the former rear opening’s nearby post. For the walls compare outermost X on both sides at Z = −68 through +19.5 in 0.50 mm steps. Take four heights 1 mm apart starting at 25.63 on the lower and 31.63 on the upper.

| Measurement | Reference | Count | Previous RMS, mm | Revised RMS, mm |
| --- | --- | ---: | ---: | ---: |
| Side opening centres | 465c0294 lower | 112 | 2.483 | 0.285 |
| Lower wall X | 465c0294 lower | 1,408 | 1.856 | 0.829 |
| Upper wall X | [ee3d767e upper](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) | 1,408 | 1.371 | 0.586 |

The largest remaining lower-wall discrepancy is 1.93 mm near the rear. The rear tray and the turned air passages limit the available setback. In the fitted Evan-Amos view, the Y = 500 px silhouette moves from X = 1525 to 1518 px while the observed edge is near 1507 px. That view has 6.8 px landmark RMS. Neither the photograph nor the reductions establish production tolerances.

Run `n64_cad_compile console` and check all four `LOUVERS` records. The compiler samples the finished shell independently of the cutter locations at Y = 15.63 and 21.63 mm from Z = 7.463 down to −77.537 in 0.10 mm steps. Fabrica brackets every gap with material and air samples. Require 14 per side, widths within 2.20–2.60 mm, at least 2.60 mm between them and centre brackets within 0.15 mm of the nominal pattern. The previous 5.80 mm pitch also gave 14 openings, but its first centre bracket missed by up to 3.663 mm. The new bound is 0.063 mm. These are sampled opening checks. The separate elbow and ramp gauges test the paths behind the wall.

Use `n64_deck_trace --grille build/n64_cad_top.stl` to check the
[finished case](../../../../../tools/n64_cad_compile/console/grille.omg).
The nineteen cutter polygons total **896.973 mm²**. For the STL, read
`GRILLE_AREA` only after all 608 strips have cleared. The inscribed
rectangles total **888.439 mm²**. The earlier 714 mm² estimate referred
to a different slot bank.

Each slot uses 32 [closed strips](https://github.com/CathedralOS/Fabrica/blob/6944f18/source/geometry/reference/README.md#measure-a-clear-opening-through-a-part)
with 0.01 mm reserved at each outer side. Each rectangle spans the
common Z interval through the full shell around the nominal mid-depth.
A hidden web at X = 0.227…0.233, Z = 2.64…2.86 mm in a trial mesh
cleared all 18 centreline checks. The strip at X = 0.164…0.247 caught
it. Look up `blocked_face` in the original triangle order. A blocked
or unbounded strip stops the measurement. The shell projection
excludes the cartridge doors, shielding and boards.

The [electrical thermal model](../../electrical/power_tree.omg) uses assumed thermal resistances. Recheck cooling under sustained load, especially with an Expansion Pak. The gauges test local paths. Neither these areas nor the clearance checks establish airflow, cooling, strength or RF performance. Verify package sourcing, thermal contact, preload, tab relief, springback, bend allowances, grounding, isolation and heat flux on a physical assembly. The exports are formed shapes without a flat-pattern development.

### Board scale and evidence

The authored board is a 218 × 137 mm design. The independent [OpeN64 revision 03 layout](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/OpeN64/OpeN64.kicad_pcb) has Edge.Cuts extrema X = 58.68 to 217.61, Y = 31.14 to 157.47 mm. Its 158.93 × 126.33 mm envelope is 59.07 mm narrower and 10.67 mm shorter. The [drill and interface comparison](../../board/motherboard_reference.md) checks these units against cartridge pitch, Joybus spacing and the hole pattern. Neither file establishes factory CPU-04 dimensions. Verify a single board revision, including its connector axes, shield tabs and fastener stack, before attempting a donor fit or manufacturing release.

### Game Pak assumptions

The routed nine-footprint variant models nonvolatile storage without a coin cell. The simulator still supports separate battery-backed SRAM cartridges. A battery variant would require a different PCB and an isolated backup supply.

J1 and EDGE1 share eight representative axes, spaced 4 mm apart from X = −28 to 0. These sample positions do not specify the full 50-way connector pitch. The [J1 trial socket](edge/README.md) seats eight continuous formed strips on motherboard pads. Each engages a 35 µm finger. The workbench stores the centered, seated shape. The [compiler](../../../../../tools/n64_cad_compile/cartridge/terminals.omg) checks free, seated and partially engaged shapes. The hardware audit compares the transformed pad positions independently of the electrical pin map and rejects a 1 mm lateral error. Both 0.4 mm RF shields have 3.4 mm square punched openings centered on the two 3 mm board drills. Two [fastener stacks](../peripherals/nus01_fasteners.omg) pass through the punches. Check clamp load, grounding and terminal compliance on physical hardware.

The proposed [stepped guide](../../../../../tools/n64_cad_compile/console/cartridge_guide.omg) seats on the J1 body at Y = 24.10 mm and around the raised receiver at Y = 33.30 mm. A 65.50 × 2.10 mm entry narrows to 64.74 × 2.10 mm over a 0.38 mm chamfer. The [64.50 mm card tongue](edge/README.md#routed-mating-edge) has 0.12 mm of nominal play on each side. The guide floor ends at Y = 25.05 mm, leaving 0.25 mm under the seated shell. The 114.70 × 18.20 mm lower nest opens up to 115.60 × 20.70 mm at Y = 37.05 mm, where the doors fold down.

The [cartridge entrance](../../../../../tools/n64_cad_compile/cartridge/chute.omg) sweeps eleven cross sections. The front wall turns sharply onto the deck while the rear wall flares outward. The [bowed profiles](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/solid_kernel/sections/formed.omg) share the J1 axis. Independent bows set the two depths. The flare widens the rear of each section and pulls the front corners in. A second loft reserves material inside the roof. Check at least 1° withdrawal between stations. The 114.00 × 17.20 mm capsule fits the throat with 0.371 mm clearance before tolerances.

Compare the same 114 vertical sections to two archived reductions of Wesk’s `Top.stl`. Both archives use millimetres in the assembly frame. At each (|X|, Z), take the greatest Y on the left and right. Use the mean rounded to 0.01 mm as the target for both finished sides. The [direct conversion](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) has 36,276 triangles. The [original rebuild](https://github.com/CathedralOS/Nostalgia/pull/751) records exterior filtering and hollow thickening. [Fabrica’s import pipeline](https://github.com/CathedralOS/Fabrica/pull/122) tested visibility with 320 × 320 depth buffers before clustering and quadric reduction. The [importer](https://github.com/CathedralOS/Fabrica/blob/dd81c94/source/platform/headless/reference/compile_cad_cli.omg) also supported optional denoising. The precise settings, raw archive and physical tolerances remain unverified.

The [16,000-triangle reconstruction](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) used `reconstruct-cad`. At |X| = 9 and Z = −25.65 its front lip was 49.79 high, compared with 54.18 in the direct conversion. By Z = −23.80 the two heights were within 0.53. The reconstruction spread the turn over a longer ramp. Both [installed views](../../../../../tools/n64_cad_compile/cartridge/README.md#check-the-exposed-height) show the value of testing the steeper turn. Neither photograph fixes a depth in millimetres.

| Comparison | Previous RMS / peak (mm) | Revised RMS / peak (mm) |
|---|---:|---:|
| `CHUTE` direct archive at 114 locations | 2.151 / 4.523 | 0.190 / 0.533 |
| `CHUTE_RECONSTRUCTED` at the same 114 locations | 0.204 / 0.555 | 2.087 / 4.449 |
| `CHUTE_INTERMEDIATE` direct archive at 70 additional locations | Missing 10 intersections | 0.262 / 0.609 |

Run `n64_deck_trace --chute build/n64_cad_top.stl` on the anonymous export. It **fails** full reference agreement. The [registered comparison](../../../../../tools/n64_cad_compile/cartridge/opening.omg) applies strict 0.35 RMS and 0.95 peak limits to each group. Before inspecting the part, [Fabrica](https://github.com/CathedralOS/Fabrica/blob/c3964cc/source/geometry/reference/agreement.omg) finds 23 of 57 distinct pairs incompatible. The minimum simultaneous RMS is 1.068 mm and the minimum peak is 2.250 mm at |X| = 21 and Z = −25.65. A trial export requires complete readings and both direct groups within tolerance. The reconstruction stays in the output as a failed comparison. Recover the original mesh or measure the actual lip before treating the discrepancy as resolved.

The extra stations exposed a 1.24 mm error at |X| = 57 and Z = −45.50 on the first passing layout. Refining the rear corner radius used those observations. These groups measure agreement with reduced references and include fitted samples. They cannot establish manufacturing accuracy. A vertical section crossing the tapered lip also includes taper. Check the guide, dust door travel and wall stock separately.

The guide is 122.40 mm wide. The 3.30 mm upper cheeks keep the side of the bearing clear of the cartridge path and extend under the roof at each end of the chute. The compiler checks at least 0.20 mm of guide clearance against the complete roof. The two spring axles end 0.20 mm inboard of the outside faces.

### Dust-door fit trial

Make two [identical leaves](../peripherals/nus01_door.omg) and turn one through 180° about Y. The [hinge axes](nus001_datums.omg) sit at Y = 47.20 mm, 9.54 mm either side of slot center. Fit the leaves tilted under the four integral stop lands. Each land projects to |X| = 57.05 mm beside the rounded shell. At rest it bears on the top face of the corresponding leaf at Y = 47.45 mm. The compiler probes both sides of each stop, both barrels and the clearance to the roof. It sweeps both finished leaves through 90° in the guide, and checks for obstruction on reverse travel. The 0.25 mm end play and 0.35 mm roof clearance are nominal.

Use two 122 mm lengths of Ø0.45 spring wire through Ø0.55 bores. Bond 3.00 mm to the moving barrel at one end. With the leaf against its stops, preload 8° towards closure and bond the opposite end over the 3.20 mm fixed cheek. Leave the near cheek and remaining 112.35 mm of working span free of adhesive. Keep each bond out of the running gap. Assemble the second leaf with the same handedness before fitting the guide under the roof.

The [cam section](edge/doors.omg) uses the four roll chords of the actual [shell](../../../../../tools/n64_cad_compile/cartridge/body.omg) at X = ±40 mm, clear of the beds and grooves. [Travel](../peripherals/n64_cartridge_mesh.omg) follows shell lift relative to the guide. The former animated 45° opening at 35.6 mm of lift hung unsupported. The [lowered receiver](../../../../../tools/n64_cad_compile/cartridge/seating.md#installed-trial) moves first contact from 18.45 to 22.15 mm lift. At 11.20 mm and below, a tip corner rests on the wall at about 85.74°. The compiler probes the finished roll on each half and checks the seated bearing walls. The [travel tests](../../../../../tools/n64_mechanics/cartridge_tests.omg) measure tip and pivot positions in the resolved scene and reject the old motion.

### Bearing clearances at assembly limits

The [radial check](edge/doors.omg) uses [Fabrica journal limits](https://github.com/CathedralOS/Fabrica/blob/02d7cec/source/geometry/mechanics/fasteners/journal.omg).
Assume 0.275 ± 0.006 bore radius, 0.225 ± 0.0025 wire radius,
0.003 radial axis error at each joint and at most 0.655 hub radius.
These are proposed inspection bands in millimetres. The maximum angular
step at each bore is below 24°. A 16-sided pin can give more travel
than a turned pin. Use its apothem to bound the extra displacement.

| Drawing | Bearing gap | Hub to case | Hub to guide | Both tips |
|---|---:|---:|---:|---:|
| R46, 9.45 centres, 0.260 bore radius | 0.018 | −0.017 | 0.143 | 0.190 |
| 9.54 centres, 0.275 radius, original tips | 0.033 | 0.043 | 0.023 | 0.130 |
| Same bearings, 0.045 setback at each tip | 0.033 | 0.043 | 0.023 | 0.220 |
| Required minimum | 0.025 | 0.015 | 0.015 | 0.200 |

The axis positions in the table are distances from the slot centre.
Read `DUST_LEAF` in the console build. Each journal can move up to
0.06578. Allow both shifts plus the 0.11 card offset, giving 0.242
maximum approach. The 9.295 leaf span and 0.250 half thickness give a
9.29836 tip radius. Check the opposing tips even where both turn
inwards. The previous 0.400 centre gap was insufficient. The closed
gap is now 0.490. The [motion tests](../../../../../tools/n64_mechanics/cartridge_tests.omg)
reject both earlier drawings. Compare that wider opening against
[the resolved board and guide](../../../../../tools/n64_mechanics/README.md#front-cameras).

The 77 GPa torsion model gives 0.368 N·mm minimum preload and
4.793 N·mm at the upper load limit. Peak wire shear is 259.2 MPa and
mean shear on the shorter bond is 4.91 MPa, below the 300 and 6 MPa
trial screens. The load estimate combines the smallest radius at rest
and largest at the open angle with the maximum available travel.

### From a section to a moving part

Use the [same five-edge section](../peripherals/nus01_door.omg) for
both hands. At X = −57.55 the front axis has Y = 47.20 and Z = −25.96.
Extrude along +X for 115.10. In section, meet the two parallel faces
of the 0.50 strip at a distance of 0.60 from the barrel centre, where
the outside circle of radius 0.65 crosses them. End the strip 9.295
from the centre. The concentric through bore has radius 0.275.

The [guide check](../../../../../tools/n64_cad_compile/console/cartridge_guide.omg)
starts at 0.01 rad, just clear of intentional contact with the closed stops,
and checks reverse interference separately. The previous 117-pose test
required 0.010 mm between meshes. Inscribed barrel chords can omit up to
0.013 mm of stock. Reserve that amount throughout the stroke. The default
128 poses then run out at 1.555 rad on both hands, with a safe next step.
With a budget of 256 both reach 90° in 130 poses. The endpoint bound is
0.160 mm for the mesh. After subtracting the barrel reserve from the
[continuous lower bound](https://github.com/CathedralOS/Fabrica/tree/b24e82ad/source/geometry/solid_kernel/relations#check-rigid-assembly-travel),
the nominal profile clears by about 0.011 mm or more over the interval.
See the separate bearing and aperture checks for the radial extremes.

These are design screens. They exclude axis bow, thermal expansion, tilt,
leaf thickness variation, adhesive squeeze and resin warp. A 115.10 mm
long Ø0.55 mm bore has a length-to-diameter ratio above 209. Trial a
continuous extrusion around a mandrel and cut to length. Check die
weld lines, straightness, bore concentricity and size after conditioning.
The proposed micrometre tolerances require process trials. If the bore
cannot hold them, investigate an inserted sleeve or split bearing and
repeat the clearance and torque checks on the new section.

Before making an assembly, establish pin fit, adhesive access and
compatibility, bond-edge stress, stop strength, leaf twist, insertion
force, friction, guide retention and a fatigue limit. Original spring
dimensions have not been established.

## Regeneration

From the Nostalgia root, with the sibling Fabrica checkout and project Omega toolchain available, run the [standalone mechanical tests](../../../../../tools/n64_mechanics/README.md). To regenerate the console, run

```sh
omega build --offline --build-dir build/cad tools/n64_cad_compile/build.omg
build/cad/n64_cad_compile console
```

The output under `build/` includes `n64_cad_top.stl`, `n64_cad_bot.stl` and two `n64_console_*_asset.omg` files. The same run produces `n64_power`, `n64_reset`, `n64_power_link` and `n64_reset_link` as STL, faceted STEP and FCAD modules. It also produces `n64_guide` in all three formats, plus `n64_dust_leaf` as STL and faceted STEP. Inspect the export and diagnostic log before promoting those assets into [assets/](../assets/). The compiler checks intermediate solid integrity and volume changes, then samples the centerlines and eight radial sectors per fastening site. These checks do not establish electrical completeness, structural strength or production fit.

## Expansion opening

The roof stock includes a continuous reinforcement before the aperture is cut. The 56.8 × 38.2 mm seat surrounds a 50 × 31.6 mm passage. Place the cored lid on the Y = 62.00 mm land, with the release toward the cartridge slot. It has a nominal 0.30 mm lateral clearance and follows the case roof with a 0.17 mm setback. Four 0.38 mm grip points flank the release.

Require `MEMORY_DOOR_OK seats=88` and a nonempty STEP file. At each sampled bearing position require 1.99 mm of support, 1.60 mm of cover and a height mismatch below 0.01 mm. These are nominal checks on the generated meshes. The front band carries the recessed MEMORY EXPANSION mark. Require its 15 depth witnesses, the open release slot and the grip checks on the same part. See the [latch tooling and fit notes](../../../../../tools/n64_cad_compile/console/expansion/README.md) before assembling the lid and the [service motion](expansion/README.md) for the release sequence.
