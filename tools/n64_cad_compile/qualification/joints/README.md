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
| What limits closure around the full PCB population? | [population_fit.omg](population_fit.omg) sweeps the [assembly envelopes](#populated-board) against both halves. |
| What supports each switch under load? | [Lower load lands](#switch-support) and [verification](backing.omg). |
| Where must the copper clear posts and rocker? | Supply [seats.omg](../../../../consoles/n64/hardware/board/layout/controller/seats.omg) to the router and repeat the bearing checks after routing. |
| How can the spacing be checked on a physical part? | [fixture.omg](fixture.omg) emits the GO and NO-GO gauge. |
| Does the D-pad avoid the shell as it moves? | [rocking.omg](rocking.omg) checks the finished pair over the tilt and plunge envelope, the routed seating area and all four switch webs. |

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

Run `omega build --offline --compare-tests --psi-work-budget 1000000000 --group ControllerAlignmentTests::run tools/n64_cad_compile/build.omg` from the Nostalgia root. The counterexamples include a directly printed Ø1.96 pair that can jam and a Ø1.44 pair whose modeled seating leaves excessive possible rotation.

## Switch support

The [board layout](../../../../consoles/n64/hardware/board/layout/controller/backing.omg) locates fourteen load lands on the underside of the board. Feature IDs 31–41 follow SW1–SW11. ID 42 supports the rocker pivot. The extra lands 43 and 44 support SW4 and START across traces that would run through a centred foot. Placing either load at the switch centre fails the [routed board test](position_test.omg). Check these patches again after every routing change.

These are replacement load paths. To compare the archived lower from `ee3d767e`, subtract 2.616 mm from raw Y, apply the [mechanical frame](../../controller/deck/registration.md#establish-two-frames), then subtract 4.80 mm from assembly Y. The two shifts are estimated from the seam and board datums. The tessellation and its vertical registration are uncalibrated. Read the highest shell Y on vertical lines centred on each switch, at radii 0 to 8 mm in 0.5 mm steps and 64 directions. Every donor neighbourhood has material at Y 22.10–22.70. The earlier pitched lower had none at ten switches. The sole exception was the nearby clamp at SW7.

| Contact axis | Earlier lower Y | Registered archive Y | Board underside Y |
|---|---:|---:|---:|
| SW5 START | 16.226 | 22.515 | 22.400 |
| SW6 B | 17.048 | 22.636 | 22.400 |
| SW9 A | 16.280 | 22.519 | 22.400 |
| SW10 C down | 13.075 | 22.299 | 22.400 |
| Rocker pivot | 16.426 | 22.391 | 22.400 |

[Lower stock](../../controller/backing.omg) carries hexagonal posts with a 0.032 mm circumradius increase per mm towards each locally inclined root. The six corners must embed in the measured wall. Each R1.30 land has 4.39 mm² nominal area. Paired R0.70 START lands have 1.27 mm² each. Their board offsets in mm are (+2.125, −0.250) and (−2.500, +2.375). Both centres lie within the nominal R3.60 plunger projection. Their offsets leave space for the installed leads, moving Z flange and H2 cutter. The [joint checks](backing.omg) verify the following.

- 5192 checks the feature and face height, stock under the central 80% of the radius, air above, radial extent and a through-section at the root on both the finished shell and the pin blank.
- 5193 projects H2/H7 movement to each land against a 0.760 mm alignment allowance.
- 5194 checks the routed underside within the land radius plus that allowance, 0.125 mm radial stock error and 0.075 mm mask expansion. Keep bottom copper, drills, component envelopes and the PCB edge outside.
- 5195 bounds each continuous [Z lead](../../../../consoles/n64/hardware/enclosure/controller/rear/lead.omg) against the finished lower, including the support roots. It charges the full 0.275 mm jacket radius through both stripped ends and requires an additional 0.150 mm forming allowance plus 0.130 mm keeper lift. The earlier R1.00 lands at ±3.00 mm along X passed copper clearance but intercepted both jackets. The left one also blocked the H2 cutter. [Regression tests](position_test.omg) replay both wire conflicts on tapered coupons.

Heights assume coplanar lands and flat stock. Gauge every land against the H1/H6 clamp plane, machine as needed and measure again after torque. Record the worst support gap in trial 8108 and change in bow in 8107. Validate contact pressure, deflection under key load, wear and creep on an unpowered assembly. No stress or cycle-life rating follows from the section checks.

## PCB perimeter

Checks 5170 and 5171 compare both finished shells to all 106 segments in the [registered gauge outline](../../../../consoles/n64/hardware/board/controller_profile.omg), including segment 105 back to point 0. Fabrica’s [slot probe](https://github.com/CathedralOS/Fabrica/blob/main/source/design/assembly/bore.omg) clips every nearby triangle to the whole height band and finds the smallest lateral gap to the full segment. The witness is the probe point. The face belongs to that shell and the neighbor is the zero-based start index of the limiting gauge edge. A missing closest hit inside the 4 mm search cannot establish an exact minimum.

- 5170 uses the nominal Y range 22.40–24.00.
- 5171 uses Y = 22.15–24.35 and subtracts worst-case lateral movement. The bound includes free translation and rotation on the machined pins, plus 0.05 profile error, 0.10 frame error and 0.15 wall error. The displacement vector for a given rigid placement varies linearly along a segment, so both endpoint bounds cover the interior. A negative result means the proposed 0.10 gap cannot be assured. It does not prove a collision.
- The original continuous-deck shell had 0.596 mm nominal gap at (25.25, 24.00, −67.50). The lower bound fell to −0.539 at this corner after applying the full stack. The two wings alone would miss it.
- With the [revised shoulder profile](../../controller/README.md#shape-constraints) and wing receivers, the minimum nominal upper gap is 0.901 mm and the tolerance bound is 0.1664 mm. The lower shell gives 1.9841 mm nominal and a 1.0671 mm bound. These are rounded model results.
- Trial 8152 measures maximum deviation from the polygon in the H2/H7 frame, including the difference between CAM arcs and chords. 8153 limits total lateral wall error in the pin frame throughout the expanded band. 8154 limits absolute underside offset after torque, including initial warp, seat height and bow. 8155 bounds stock variation. Inspect actual assembled clearance along the entire profile for 8156. Include uncertainty.

This screen assumes an initially seated board in the cavity. Check enclosed bosses, population, mask, harnesses and the assembly path separately.

## Populated board

Run `n64_cad_compile qualify` for the paired shells and the [routed controller board](../../../../consoles/n64/hardware/board/nus_ctrl_pcb.omg). The rocker, clamp and populated enclosure checks use this same board. A footprint at (x, y) mm in the PCB frame lies at controller X = x − 69.75 and Z = −7.50 − y. The board bottom is Y = 22.40 mm, with +Y toward the controls.

[Normal closure](https://github.com/CathedralOS/Fabrica/blob/main/source/design/assembly/closure.omg) clips triangles against the full projected face of each rectangular envelope. Check both shell directions separately, with a proposed 0.10 mm minimum. No rays or vertex samples are used to find the contact. Each witness identifies the closest point on the limiting shell face. Divide its neighbor ID by 1000 to recover the footprint ID. The remainder is the pin number, zero for the body.

| Checks | Model | Limiting nominal gap | Gap with allowances |
| --- | --- | --- | --- |
| 5180, 5181 | 41 body boxes for 40 populated positions. Three of the 43 footprints are [direct wires](../../../../consoles/n64/hardware/board/layout/controller/leads.omg). Use the switch skirt diameter across each dome. Split J1 into its lower guide and wider wings. | Lower shell 1.60 mm | Lower shell 1.25 mm |
| 5182, 5183 | 58 terminals sized to the full land, including offset slots. J1 tails extend above the board to the [terminal plane](../../../../consoles/n64/hardware/enclosure/controller/socket/fit.omg). Allow the J3–J5 wire ends 0.60 mm above the board. Retain the full 1.50 mm below the board for all leads except J1. | Lower shell 3.4781 mm | Lower shell 3.0860 mm |
| 5184, 5185 | 131 surface lands, 35 µm high | Lower shell 1.60 mm | Lower shell 1.25 mm |

For each expanded projection, start with the same in-plane errors as 5171, bound the displacement at all four corners under rotation and translation on H2/H7, then allow another 0.10 mm per side for placement. Increase upper heights by 0.45 mm for board displacement, stock and component placement, and lower depths by 0.35 mm without stock variation. The full box study assumes straight closure around the seated PCB. Leads outside the land, solder fillets, pad lift, board flex, wires and the path to that seat need separate inspection. Confirm package dimensions on the actual parts. The independent switch sweep tests stem and pill overlap, not membrane force.

### Bearing surfaces and copper

Checks 4205 and 4230–4231 inspect the pivot disk and switch take-up on the installed copper. Checks 5189 and 5190 screen H1 and H6 on each face, including through lands, all drills except that exact concentric hole, tracks, pads, zones and packages. A 0.750 mm radial allowance combines 0.550 mm displacement, a proposed 0.125 mm post allowance and 0.075 mm mask expansion. Check 5191 compares the displacement budget to the registered clamp at each station. This leaves 0.0123 mm at H1 and 0.0447 mm at H6 under the proposed displacement budget. The existing support, pressure and shank checks still apply.

Use `seats.routing(250, 150)` to leave a further 250 µm at the rocker and 150 µm at both faces of each clamp, then `seats.clear` to check the physical minima independently on the **routed** board. A past layout passed electrical DRC with a ground trace and a via inside the pivot disk and a right-button trace under H6. The [alignment regressions](position_test.omg) replay all three. Unrouted checks cannot qualify the final copper. Check actual mask and seat flatness under torque. Evidence for loading and membrane behavior remains open in 5165 and 5166.

## Rocker

The [rocker](../../controller/dpad.omg) preserves the board coordinates, proposed pivot and membrane plane. With its inclined land and 1.14 mm retaining flange, checks 4200 and 4201 give conservative 0.2501 and 0.2506 mm lower bounds to the upper for independent and proportional plunge over the ±0.069 rad tilt disk and 0–0.209 mm plunge. A bound below the required 0.13 mm leaves clearance unresolved. On the earlier straight key at `bf08a6dd` the two lower bounds were 0.2222 mm.

Check 4202 compares the rise across the finished key at ±11.20 mm along X with the rise across the aperture rim at ±14.50 mm, scaled to the same 22.40 mm span. Check 4203 repeats along Z. The proposed 0.40 mm difference limit corresponds to about one degree of misalignment. The flat key at `bf08a6dd` still cleared the aperture yet failed both checks at 2.7719 and 2.4541 mm. The registered key gives 0.0337 and 0.1175 mm. Checks 4250 and 4251 also measure the stand-off at both ends relative to the interpolated rim chord. Each end should lie 3.45 ±0.40 mm above it. Use the separate height check to catch a translated key with the right slope. This comparison measures the relationship between parts. It establishes neither thumb comfort nor historical fidelity.

Both sweeps apply X then Z rotation and translate in −Y. The 0.25 mm subdivision target controls how far to refine the bound. The sample column counts triangle pairs after culling. Witness coordinates identify a limiting moving subtriangle at rest. Verify initial seating independently. The model omits deformation, as-built play, membrane hysteresis and thermal expansion.

### Bearing and contact

The [stop check](rocking.omg) uses the finished rocker and the routed NUS-005 scratch board. It includes all triangle corners, including the junction of the spherical base with the actuator plate. The switch lands stay at Y = 25.835 mm. The rotational center is at Y = 31 mm and the nominal supporting face is at Y = 24 mm. These are proposal dimensions.

| Check | Evidence |
| --- | --- |
| 4205 | [Clear disc](https://github.com/CathedralOS/Fabrica/blob/main/source/pcb/cam/perimeter.omg) of radius 3.10 mm under the pivot. Add 0.860 mm for registration, placement and shear, 0.002 mm for centroid conversion and 0.075 mm for mask expansion. Screen the routed outline and 296 board features. Include through features from either side and top-side surface artwork. |
| 4119 | Outside the disc the minimum distance to the 35 µm electrode plane is 0.6914 mm after allowing for all 0.010 mm of seating travel. If the disc is obstructed, the clearance check reverts to the entire plane. |
| 4206, 4207 | At 0.199 mm approach, every first-contact gap to the substrate lies between 0.00099 and 0.00450 mm over the entire tilt cone. [Fabrica's bearing bounds](https://github.com/CathedralOS/Fabrica/blob/main/source/design/assembly/README.md) therefore put nominal touchdown inside the reserved 0.199–0.209 mm stroke. The rigid body stops on contact. |
| 4208 | Include every triangle reaching below the contact lands. A projected disc enclosing all of them through rotation leaves 0.6548 mm to the nearest displaced web. |
| 4209 | Independently transform the finished key at each of the eight digital commands and find the lowest point. Compare with the specified 0.200 mm plunge, allowing 0.0001 mm of numerical discrepancy. |
| 4230, 4231 | Repeat the [electrode test](../../../../consoles/n64/hardware/board/controller_reference.md#proposed-switch-stack) over the entire permitted plunge interval at each of the eight endpoint orientations. |

The contact checks use a nominally flat, rigid surface. The CAM clearance check does not establish the actual mask thickness, ink build, contamination or flex. Measure the finished support height and local flatness under load. Test rotation, lateral play, pressure marking, cracking, friction and wear on the selected substrate. Evaluate all four rubber webs and the carrier together. The scan, pressure and life tests remain outstanding.
