# Controller joint checks

[Qualification](../README.md) · [Controller construction](../../controller/README.md) · [Board datums](../../../../consoles/n64/hardware/board/controller_reference.md)

| Question | Inspection |
| --- | --- |
| Can the shoulders travel on their own bearings? | [shoulder.omg](shoulder.omg) records the shell and board bounds and [socket tests](../../controller/shoulder/README.md#bearing-and-wear-allowances). |
| Do all seven nominal screws engage without bottoming? | [assembly.omg](assembly.omg) measures seats and material along the full axial bands. |
| Is there enough supporting material? | [web.omg](web.omg) measures the bearing web and checks the two exposed lower mouths separately. |
| Do the dry locating pins fit? | [locator.omg](locator.omg) inspects the blank, finish, cutter access and H1/H6 annular support. |
| What happens to remote contacts? | [position.omg](position.omg) projects loose seating and rotation onto SW1–SW11. [Tests](position_test.omg) include a printable pair that seats and loses registration. |
| Does the whole board clear both shells? | [perimeter.omg](perimeter.omg) sweeps the closed profile between the stock faces and repeats with assembly tolerances. |
| How can the spacing be checked on a physical part? | [fixture.omg](fixture.omg) emits the GO and NO-GO gauge. |
| Does the D-pad avoid the shell as it moves? | [rocking.omg](rocking.omg) checks the finished pair over the tilt and plunge envelope. |

## Separate board location from clamp load

H1/H6 were dual-purpose Ø4.10 spigots tapped by a Ø2.50 screw. Under the proposed PA12 process, the required wall needs at least Ø4.677 while registration permits at most Ø4.206. [Fabrica's regression](https://github.com/CathedralOS/Fabrica/blob/main/source/design/tests/qualification/locator_test.omg) preserves that incompatibility.

The same two screws now pass through the existing Ø4.80 holes to upper Ø7.00 receivers at the top board face. The lower Ø7.80 supports end on the bottom board face. The seats move 0.80 inward to maintain engagement, and the Ø3.20 shank clearance replaces Ø3.00. Under the vertical-bore bias, diameter tolerances and 0.10 alignment allowance, residual shank clearance improves from 0.016 to 0.116 mm. These calculations assume screws at most Ø2.50 with Ø4.40 to Ø4.50 heads and flat bearing faces. Confirm thread choice, head fillet, squareness and dimensions on stock.

Checks 5161–5163 use sections 0.02 inside the shoulders to bound contact width and mean stress on the common ring, assuming flat parallel seats at 20 N per screw. Checks 5167–5169 measure shank and head passage and the lower bearing. The 5 MPa mean pressure limit is provisional. Test preload relaxation, pressure distribution, local peak stress, mask damage, pilot shape and pullout. An R3 mouth pass requires an intact ring near the head end. Gauge head depth relative to the local exterior separately.

### Direct seats on axes 1–5

The former Ø5.80 right receiver at (62.50, −13.70) left a nominal 0.601 mm beside the X = 59 wing. The perimeter bound reached −0.087 mm at this post once the rear corners cleared. The two outer receivers at X = ±62.50 now use Ø5.20. All seven screw axes stay fixed. The model’s screw positions still need independent measurement against the intended shell revision.

Checks 5172–5173 inspect the two finished faces of each direct joint. They allow for the PA12 diameter windows and 0.10 mm alignment on both radii. The wing receivers retain a calculated 1.261 mm thread wall and at least 0.683 mm of common radial bearing. At 20 N, estimated mean pressure there is 2.253 MPa or less. The lower screw heads govern the bearing pressure screen at 3.425 MPa. Record the smallest actual continuous overlap over all direct joints in trial 8157. Inspect for gaps, wear and thread damage after cycling.

## Proposed PA12 machining trial

1. Identify both Ø2.20 nonplated holes by position in the [donor profile](../../../../consoles/n64/hardware/board/controller_reference.md). H2 and H7 have controller (X, Z) coordinates (−6.643, −25.345) and (40.789, −26.326). Confirm they are free for locating, including membrane keys and harnesses. Do this before making hardware.
2. Use `n64_ctrl_lower_stock.stl` for the rough shell. Two Ø3.20 pin blanks reach Y = 24.00 on Ø4.40 posts. Gauge their centers within 0.30 of the intended cutter axes. Check at least 0.10 mm radial and axial cleanup. Keep the board and controls out of this operation.
3. Fixture to the H1/H6 seating plane, constrain the shell axes from the screw pattern and probe the actual centers. Finish the pair together, approaching from +Y with a hollow cutter of at most 5.50 mm outside diameter. The model screens a coaxial approach with 0.30 mm radial reserve. Check holder, flutes, runout, support rigidity, setup and local temperature before machining.
4. Finish to Ø1.960 ±0.020 and 47.442 ±0.020 center pitch. Preserve the 0.981 offset across the 47.432 span. Tips rise 1.20 ±0.05 above the seating plane at Y = 22.40. The support lands end 0.40 below that plane. Gauge on a conditioned coupon and check before assembly. The finished lower STL and STEP describe the nominal envelope. Use the dimensioned diameters when machining round surfaces.
5. Calibrate `locator-gauge.step`, a 56.432 × 13 × 1.60 plate. Both Ø2.02 GO bores should enter without force. Rotate 180° in plane to test each pin with the Ø1.93 NO-GO opening and opposite Ø3.30 relief. The plate floats. Measure diameter, pitch and absolute alignment independently.

## Alignment evidence

Check 5122 holds H2 centered during insertion. The proposed 2.20 ±0.05 holes and ±0.05 pitch error leave 0.015 mm worst-case radial reserve at H7. Controls may subsequently drift as both pins float. Checks 5150–5160 evaluate each contact in SW order, using the [two-pin bound](https://github.com/CathedralOS/Fabrica/blob/main/source/design/process/registration.omg) with the full measured ranges of the polygonal pins. The largest estimated offset is 0.756 at SW2 against a 0.760 mm allocation for board registration. This leaves just 0.004 mm in that allocation. See the [proposed switch stack](../../../../consoles/n64/hardware/board/controller_reference.md#proposed-switch-stack) for the separate electrode, wear, aperture and stroke checks. The ±0.030 mm assembled vertical error required there is tighter than the board stock and bow limits. Confirm contact pressure, force and return separately.

Use [trial rows](../trial.omg) 8136–8151 for the worst readings across both pins, H1/H6 and all controls. Measure the two drill diameters used for registration and the two clearance diameters relative to their own targets. Use the H2/H7 line as the board datum. Bound hole and contact center errors in that frame by 0.05 mm. With the assembly torqued, check 0.10 mm maximum frame displacement at each screw and control station, including rotation. Measure control placement within 0.10 of its local datum. Record the final offset between every contact and its skirt. Capture overlaps and clearances under clamp load with actual stock thickness within 1.60 ±0.10 and maximum bow change 0.15. Include uncertainty in all measurements.

Run `omega build --offline --compare-tests --group ControllerAlignmentTests::run tools/n64_cad_compile/build.omg` from the Nostalgia root. The counterexamples include a directly printed Ø1.96 pair that can jam and a Ø1.44 pair whose modeled seating leaves excessive possible rotation.

## PCB perimeter

Checks 5170 and 5171 compare both finished shells to all 106 segments in the [registered gauge outline](../../../../consoles/n64/hardware/board/controller_profile.omg), including segment 105 back to point 0. Fabrica’s [slot probe](https://github.com/CathedralOS/Fabrica/blob/main/source/design/assembly/bore.omg) clips every nearby triangle to the whole height band and finds the smallest lateral gap to the full segment. The witness is the probe point. The face belongs to that shell and the neighbor is the zero-based start index of the limiting gauge edge. A missing closest hit inside the 4 mm search cannot establish an exact minimum.

- 5170 uses the nominal Y range 22.40–24.00.
- 5171 uses Y = 22.15–24.35 and subtracts worst-case lateral movement. The bound includes free translation and rotation on the machined pins, plus 0.05 profile error, 0.10 frame error and 0.15 wall error. The displacement vector for a given rigid placement varies linearly along a segment, so both endpoint bounds cover the interior. A negative result means the proposed 0.10 gap cannot be assured. It does not prove a collision.
- The original continuous-deck shell had 0.596 mm nominal gap at (25.25, 24.00, −67.50). The lower bound fell to −0.539 at this corner after applying the full stack. The two wings alone would miss it.
- With the [revised shoulder profile](../../controller/README.md#shape-constraints) and wing receivers, the minimum nominal upper gap is 0.901 mm and the tolerance bound is 0.213 mm at the right receiver. The lower shell gives 3.817 mm nominal and a 2.448 mm bound. These are rounded model results.
- Trial 8152 measures maximum deviation from the polygon in the H2/H7 frame, including the difference between CAM arcs and chords. 8153 limits total lateral wall error in the pin frame throughout the expanded band. 8154 limits absolute underside offset after torque, including initial warp, seat height and bow. 8155 bounds stock variation. Inspect actual assembled clearance along the entire profile for 8156. Include uncertainty.

This screen assumes an initially seated board in the cavity. Check enclosed bosses, population, mask, harnesses and the assembly path separately.

## Rocker

Preserve the measured board coordinates, proposed pivot and membrane plane. A 1.25 mm flange keeps a conservative 0.155 mm model clearance to the upper through the full ±0.069 rad tilt disk and independent 0–0.20 mm plunge. At least proportional plunge throughout a commanded stroke gives 0.241 mm. The 1.35 mm alternative certified only 0.069 mm in the independent case. A bound below the required 0.13 mm leaves clearance unresolved. These are rounded lower bounds. They do not identify the exact closest contact.

Both sweeps apply X then Z rotation and translate in −Y. The 0.25 mm subdivision target controls how far to refine the bound. The sample column counts triangle pairs after culling. Witness coordinates identify a limiting moving subtriangle at rest. Verify initial seating independently. The model omits deformation, as-built play, membrane hysteresis and thermal expansion.
