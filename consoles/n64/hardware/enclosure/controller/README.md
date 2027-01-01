# NUS-005 mechanical assembly

Start in [n64_controller.omg](n64_controller.omg). The two shells, [compiled D-pad](../assets/n64_ctrl_dpad_asset.omg) and all attached parts share the same canonical frame. X points toward the A/B buttons, Y toward the face of the controller, and Z toward the handle tips. Coordinates are millimeters before the assembled model is posed for display.

| Part | Definition |
| --- | --- |
| Shells | [Compiler and fitting notes](../../../../../tools/n64_cad_compile/controller/README.md), [scene transform and decoder](n64_controller_loft.omg) |
| PCB and component envelopes | [Board outline](../../board/controller_profile.omg), [switch positions](../../board/controller_buttons.omg), [assembly](controller_pcba.omg) |
| Screws and receivers | [Common axes and seats](fasteners.omg) |
| Controller Pak and socket | [Joint dimensions](pak_datums.omg) |
| D-pad | [Rocker solid](../../../../../tools/n64_cad_compile/controller/dpad.omg), 12.64 mm from center to tip and 4.24 mm arm half-width before the 0.65 mm chamfer |
| Controls | [Control geometry](n64_controller_controls.omg), [solid to scene bridge](n64_controller_solid.omg) |
| Stick seat and rear Z switch | [Common dimensions](stick_mount.omg) |

## Bench placement

[compute_nus005_rest_pose_from_lower](n64_controller_loft.omg) sends all lower shell vertices and the four cap corners to [Fabrica’s pitch solver](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/mechanics/README.md). The control joints expect zero roll. The nominal centre of mass (0, 14, −12) mm is an assumption. A physical assembly needs a mass and balance test.

On r5 the bench touches the socket at X = −23.589 and +24.227, Y = −24.500, Z = −37.843 mm, and the middle grip near (0, 11.507, 69.640) mm. Pitch is 18.521° and vertical translation is 11.210 mm. The [hardware regression](../../tests_audit.omg) tests all three witnesses and reverses the decoded vertex order. Earlier builds sampled by vertex index and could return supports several millimetres above the desk. The fourth corner of the socket sketch also missed its final tangent point, leaving only two contacts at zero roll.

## Physical review

Fit this prototype to the CFS8120-200010-00 board revision. The housing is an adaptation. No physical inspection of a specimen establishes a tolerance relative to Nintendo production tooling.

1. With both shells in their unposed frame, compare the three grip sections, shoulder transitions and seam against the intended reference. Use the same camera and scale for top, underside, face-on, rear, side and exploded views. Inspect moving strip reflections across the grips. Record deviations against raw measurements before further smoothing.
2. Reopen the manufactured files in a second tool. Inspect triangle degeneracy, nonadjacent self-intersections and signed volume. When comparing the two shells, distinguish the five mating faces at Y = 12, 19 and 22 mm from volumetric penetration. The other two screws clamp the PCB. Require physical clearance outside those designated interfaces.
3. Fit a board outline gauge and measure the left and right shoulder clearances, H1/H6 annular clearance, [H2/H7 registration](../../../../../tools/n64_cad_compile/qualification/joints/README.md), driver reach, thread engagement and seated head depth. Repeat with the actual component envelopes, solder joints, cable exit and strain relief. Check the full insertion sweep of the Controller Pak and the full travel of the stick, triggers and membranes. An axis passing through a cutout tests only that one line.
4. Print an assembly trial. Record pilot diameter after processing, insertion torque, strip torque, boss cracking and seam alignment over repeated closure cycles. Verify the resin, draft, tool pull direction, undercuts, shrink compensation, gate location, sink and rib thickness with the supplier before mold release.

## Earlier prototype measurements

The following measurements predate the continuous control deck. Repeat them on the exact exported revision before relying on them. See the [current deck checks](../../../../../tools/n64_cad_compile/review/README.md) for reproducible comparisons.

The following measurements refer to the earlier STL pair before the independent locating posts. Recheck the finished candidate.

The [reviewed STL pair](../../board/controller_reference.md#repeat-the-static-fit-review) includes the reinforced stepped face and stick seat. Blender 4.3 BVH checks found one connected component per shell, positive signed volume, paired edges and no degenerate triangles, reversed STL normals or intersections between nonadjacent faces. Cross-shell triangle pairs shared only the mating planes at Y = 12, 19 and 22 mm.

A perimeter test measured nearest shell points from 130,339 samples per shell. Step around the board outline at intervals up to 0.05 mm and sample 17 heights between Y = 22.4 and 24 mm. The smallest observed gaps were 0.440 mm to the upper shell near (25.25, 24, −67.50) and 1.543 mm to the lower near (69.82, 22.4, −41.74). This excludes the interior screw seats. Include board routing error and housing distortion in a physical trial.

### Upper wall measurements

The [inner tool](../../../../../tools/n64_cad_compile/controller/terraces.omg) leaves stock under the D-pad, Start and C wells and sets the spine relief farther from the rear wall. A comparison with the previous stepped shell found identical exterior Y values at 644,333 shared hits on a 0.125 mm XZ grid. FreeCAD read the reinforced upper STEP as one valid solid of 31,396.33 mm³.

| Region | Exterior point X, Y, Z in mm | Minimum sampled wall path in mm |
| --- | --- | --- |
| D-pad recess | −43.75, 33.68, −25.50 | 1.420 |
| Start recess | −1.75, 37.12, −19.75 | 1.457 |
| C-button groove | 43.50, 33.48, −29.50 | 1.405 |
| Rear spine | 27.75, 28.96, −63.00 | 1.651 |
| Wing transition | −27.50, 26.40, 2.04 | 1.748 |
| Terrace top | −46.75, 28.83, −1.75 | 1.763 |

Probe downward on a 0.25 mm XZ grid, accepting upper surfaces at Y ≥ 26 mm with normal Y ≥ 0.15. Around the face breaks also approach along negative Z on a 0.10 mm XY grid from Y = 26 to 39 mm, accepting normal Z ≥ 0.50. Cast inward along the surface normal to the first opposite face, accepting normal dot products below −0.35. The review retained 169,148 top and 53,530 side samples.

Exclude paths ending at the parting plane when the paired lower surface lies within 0.18 mm and the opposing normal dot product is below −0.999. This excluded 193 paths. At (−28, 26, 1.57), the 0.655 mm path ended on the seam facing the lower half across a 0.156 mm gap. At Y = 26.40 mm on the same section the wall measured 1.801 mm.

The sampled walls exceeded the 1.20 mm design target. Sampling can miss local minima around edges, ribs and bosses. The nominal lower screw web between the Ø6.60 mm post and Ø5.14 mm driver recess is 0.73 mm. Check for cracking during repeated closure.

### Control travel

The [workbench rig](../n64_mesh.omg) moves the face controls in the pitched controller frame. The [view check](../../../../../apps/workbench/nus001/view_check.omg) exercises the solved transforms at full diagonal input, independent C-button actuation and release. These stops are design assumptions. Independent checks used the exported D-pad solid and reconstructed envelopes for the other controls against the reviewed shells.

- **Stick.** The pivot is (0.55, 30, 6) mm. The Euclidean length of the X/Z rotation pair is limited to 0.45 rad, including diagonals. The hub, stem and cap cleared both shells, well and bowl at 64 azimuths and 21 evenly spaced steps from neutral to the stop. The 4.40 mm hub base radius gives a floor gap of at least 30 − 4.40 sin(0.45) − 27.30 = 0.786 mm. A separate single-axis tilt about 16 horizontal directions found cap contact with the bowl at 31° after clearance through 30°. Verify the optical module and add physical gimbal bearings and stops before tooling.
- **D-pad.** The pivot is 31 mm above the Y origin on the SW1–SW4 centroid. The radial limit is 0.069 rad with 0.20 mm axial travel. The 1,796-triangle [rocker](../../../../../tools/n64_cad_compile/controller/dpad.omg) has 0.32 mm arrow recesses and a 0.48 mm central thumb well. Moving the finished STL through 21 steps in each of eight directions gave 0.741 mm minimum vertical clearance to the contact plane. Sampling 41 points on each of the 760 flank, retaining flange and chamfer edges including diagonals gave a minimum observed shell gap of 0.308 mm. Insert the rocker from below the panel before fitting the membrane. A 0.85 mm thick retaining flange overlaps the opening by 1.40 mm at each tip and 1.35 mm at the sides when centered. These are nominal gaps and overlaps. Check pull-out, pivot retention, tolerance buildup and binding at the break before manufacturing.
- **Face buttons.** A, B, Start and each C button move 1 mm along the bore, leaving 0.8 mm between stem and contact. The nominal rubber geometry stays at rest in the scene. Measure force, compression and return with actual membranes.
- **L/R.** The [caps](n64_controller_controls.omg) are fixed to the upper shell in the workbench. They have no independent export, joint or validated stop. The [pocket and board study](../../../../../tools/n64_cad_compile/controller/README.md#rear-openings) documents exposed PCB on r5. A clear path at rest does not establish clearance through a press.
- **Rear Z.** The paddle cleared the shells at 12 axial positions from 0 to 1.1 mm. Nominal lateral gap is 0.60 mm. The dome starts 0.70 mm above the paddle, about 26% of the bonded pads’ 2.70 mm height. The sweep excludes switch compression. Verify return force, adhesive retention and off-center loading. Z and shoulder triggers are static in the rig.
