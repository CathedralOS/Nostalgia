# NUS-005 mechanical assembly

For the physical C marking and the wordmark see [the shell dies](../../../../../tools/n64_cad_compile/controller/controls/legends.omg) and [wall checks](../../../../../tools/n64_cad_compile/qualification/shape/README.md#shell-inscriptions). Both marks are in the upper shell. The renderer uses its stored vertex visibility and a single ABS material.

Start in [n64_controller.omg](n64_controller.omg). The two shells, [compiled D-pad](../assets/n64_ctrl_dpad_asset.omg) and all attached parts share the same canonical frame. X points toward the A/B buttons, Y toward the face of the controller, and Z toward the handle tips. Coordinates are millimeters before the assembled model is posed for display.

| Part | Definition |
| --- | --- |
| Shells | [Compiler and fitting notes](../../../../../tools/n64_cad_compile/controller/README.md), [scene transform and decoder](n64_controller_loft.omg) |
| PCB and component envelopes | [Board outline](../../board/controller_profile.omg), [switch positions](../../board/controller_buttons.omg), [assembly](controller_pcba.omg) |
| Screws and receivers | [Common axes and seats](fasteners.omg) and [installation geometry](n64_controller.omg). Inspect `drive.png` from `n64_inspect four-detail`. |
| Captive cord | [Bore and boot](cord_exit.omg), [assembly check](../../../../../tools/n64_cad_compile/controller/controls/README.md#controller-cord-capture), [routing](harness.omg), [P1 plug and seating](../peripherals/joybus.md#laid-out-controller-lead) |
| Controller Pak and socket | [Joint dimensions](pak_datums.omg), [assembled hardware](pak_hardware.omg), [carrier, cap and gauge](../../../../../tools/n64_cad_compile/pak/README.md) |
| D-pad | [Rocker solid](../../../../../tools/n64_cad_compile/controller/dpad.omg), 12.64 mm from center to tip and 4.24 mm arm half-width before the 0.65 mm chamfer |
| L/R keys | [Pivot and paddle](shoulder/layout.omg), [joints](shoulder/motion.omg), [motion checks](../../../../../tools/n64_cad_compile/controller/shoulder/README.md) |
| Controls | [Key and paddle geometry](../../../../../tools/n64_cad_compile/controller/controls/README.md), [asset assembly](n64_controller.omg) |
| Stick seat and rear Z switch | [Common dimensions](stick_mount.omg), [wire paths](rear/lead.omg), [assembly](rear/wiring.omg) and [contact checks](../../../../../tools/n64_mechanics/rear/README.md) |
| Unpowered J6 stick breakout | [Wire paths](j6/harness.omg), [board and leads](j6/assembly.omg) and [assembly checks](../../../../../tools/n64_mechanics/j6/README.md) |

## U1 lead seating

Use [the package definition](../../board/layout/controller/cnt_nus.omg) with the [CFS8120 board](../../board/controller_reference.md). U1 is centred at (67.660, 34.660) mm in board coordinates. The four rows have 19, 13, 19 and 13 terminals at 1 mm pitch. Pin one is at the lower left. Require all 64 unique top-surface pins and the exact nominal centres, including the 0.003 mm southward offsets of lands 17–19. The donor's 0.63 × 2.50 mm oval lands use their full rectangular bounds in this prototype. The rectangular replacement adds copper at each rounded end. Recheck clearances, paste and mask before selecting a production footprint.

The [board assembly](controller_pcba.omg) places 0.035 mm copper from the board and locates each formed lead from the package. The epoxy envelope is 20 × 14 mm, starting 0.25 mm above the laminate and reaching 2 mm. The proposed 0.40 × 0.18 mm strip leaves the epoxy 1.035 mm above the laminate on its lower face. It turns at 0.40 mm from the wall and touches the land from 1.25 to 2.25 mm. Its 0.18 mm inner and 0.36 mm outer radii give a 62.39° bend with a 0.802 mm tangent between turns. Two chords per bend keep the maximum outer sagitta below 0.014 mm. The flat contact fits the central straight region of each donor oval. Before placement tolerances the minimum margins to the rectangular bounds are 0.115 mm on each side, 0.747 mm at the heel and 0.750 mm at the toe.

The KiCad donor supplies artwork only. A [different PQFP in the CPU reference](https://github.com/n64brew/n64-cad/blob/f05435e5e2294b18e32f63cd06fbe7de2d3bc6a5/NUS-03-04/pqfp120_p0-8_l28_w28.stp) uses paired 0.10 and 0.25 mm cylindrical lead faces. It supports the bent-strip construction. U1's stock and one-thickness inside radius are proposals. Measure the actual ASIC, including its pin-one mark, lead finish, standoff and coplanarity, then confirm bend tooling and solder joints with the supplier. The envelope omits epoxy draft, fillets and markings.

Run [ControllerPackageTests](../../board/layout/controller/cnt_nus_test.omg) with `omega build --offline --compare-tests --group ControllerPackageTests::run consoles/n64/hardware/build.omg`. Removing the small offset from pin 19 must fail registration even though the foot still sits entirely on copper.

## Bench placement

[compute_nus005_rest_pose_from_lower](n64_controller_loft.omg) sends all lower shell vertices to [Fabrica’s pitch solver](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/mechanics/README.md). The clamshell decoder shares a prepared pose across each shell half. Positions receive the desk offset in millimetres before conversion to scene centimetres. Normals receive only the rotation and normalization. The Controller Pak sits 0.40 mm inside the sleeve mouth. Its disassembly travel follows the tilted local Y axis. The control joints expect zero roll. The nominal centre of mass (0, 14, −12) mm is an assumption. A physical assembly needs a mass and balance test.

With the [inclined sleeve](../../../../../tools/n64_cad_compile/controller/README.md#controller-pak-sleeve) the fitted bench plane has 12.71° pitch and 11.265 mm lift, with or without the accessory. The lower STL touches at X ≈ ±63.52, Y ≈ −5.80, Z ≈ 25.49 and X ≈ 0.319 ± 15.36, Y ≈ −27.61, Z ≈ −71.20 mm. The installed Pak clears the bench by 0.437 mm. The [earlier palm sections](../../../../../tools/n64_cad_compile/controller/deck/README.md#lower-palm-sections) touched farther out at Z ≈ 32.60. Before the change the level mouth set a 16.29° pitch. The archived lower shell at `ee3d767e` gives about 13.75° when sampled in 1 mm X sections. Compare the support locations separately. The archived rear support is farther forward near Z = −54 mm.

On r5 the bench touches the socket at X = −23.589 and +24.227, Y = −24.500, Z = −37.843 mm, and the middle grip near (0, 11.507, 69.640) mm. Pitch is 18.521° and vertical translation is 11.210 mm. The [hardware regression](../../tests_audit.omg) tests all three witnesses and reverses the decoded vertex order. Earlier builds sampled by vertex index and could return supports several millimetres above the desk. The fourth corner of the socket sketch also missed its final tangent point, leaving only two contacts at zero roll.

## Physical review

Fit this prototype to the CFS8120-200010-00 board revision. The housing is an adaptation. No physical inspection of a specimen establishes a tolerance relative to Nintendo production tooling.

1. With both shells in their unposed frame, compare the three grip sections, shoulder transitions and seam against the intended reference. Use the same camera and scale for top, underside, face-on, rear, side and exploded views. Inspect moving strip reflections across the grips. Record deviations against raw measurements before further smoothing.
2. Reopen the manufactured files in a second tool. Inspect triangle degeneracy, nonadjacent self-intersections and signed volume. When comparing the two shells, distinguish the five mating faces at Y = 12, 19 and 22 mm from volumetric penetration. The other two screws clamp the PCB. Require physical clearance outside those designated interfaces.
3. Fit a board outline gauge and measure the left and right shoulder clearances, H1/H6 annular clearance, [H2/H7 registration](../../../../../tools/n64_cad_compile/qualification/joints/README.md), driver reach, thread engagement and seated head depth. Repeat with the actual component envelopes, solder joints, cable exit and strain relief. Check the full insertion sweep of the Controller Pak and the full travel of the stick, triggers and membranes. An axis passing through a cutout tests only that one line.
4. Print an assembly trial. Record pilot diameter after processing, insertion torque, strip torque, boss cracking and seam alignment over repeated closure cycles. Verify the resin, draft, tool pull direction, undercuts, shrink compensation, gate location, sink and rib thickness with the supplier before mold release.

## Earlier prototype measurements

The following measurements predate the continuous control deck. Repeat them on the exact exported revision before relying on them. See the [current deck checks](../../../../../tools/n64_cad_compile/review/README.md) for reproducible comparisons.

The [reviewed STL pair](../../board/controller_reference.md#repeat-the-static-fit-review) includes the reinforced stepped face and stick seat. Blender 4.3 BVH checks found one connected component per shell, positive signed volume, paired edges and no degenerate triangles, reversed STL normals or intersections between nonadjacent faces. Cross-shell triangle pairs shared only the mating planes at Y = 12, 19 and 22 mm.

A perimeter test measured nearest shell points from 130,339 samples per shell. Step around the board outline at intervals up to 0.05 mm and sample 17 heights between Y = 22.4 and 24 mm. The smallest observed gaps were 0.440 mm to the upper shell near (25.25, 24, −67.50) and 1.543 mm to the lower near (69.82, 22.4, −41.74). This excludes the interior screw seats. Include board routing error and housing distortion in a physical trial.

### Upper wall measurements

The historical r5 inner tool left stock under the D-pad, Start and C wells and set the spine relief farther from the rear wall. A comparison with the previous stepped shell found identical exterior Y values at 644,333 shared hits on a 0.125 mm XZ grid. FreeCAD read the reinforced upper STEP as one valid solid of 31,396.33 mm³.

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

The r6 [connected sections](../../../../../tools/n64_cad_compile/controller/deck/README.md) share their boundary vertices with the case. Both the outer surface and the inner stock use the same guide family. The earlier STEP volume and sampled wall values do not carry over.

## Control travel

The [workbench rig](../n64_mesh.omg) moves the face controls in the pitched controller frame. The [view check](../../../../../apps/workbench/nus001/view_check.omg) exercises the solved transforms at full diagonal input, independent C-button actuation and release. These stops are design assumptions. Repeat the checks after every change to the shell or controls.

- **Stick.** The pivot is (0.55, 29, 6) mm. See the [split bearing and continuous tilt test](../../../../../tools/n64_cad_compile/controller/controls/README.md). The X/Z tilt pair is limited to 0.45 rad in Euclidean length, including diagonals. The new bearing and moving shaft supersede the earlier sampled well test.
- **D-pad.** The pivot is 31 mm above the Y origin on the SW1–SW4 centroid. The radial limit is 0.069 rad with 0.20 mm axial travel. The [rocker](../../../../../tools/n64_cad_compile/controller/dpad.omg) has 0.32 mm arrow recesses and a 0.48 mm central thumb well. The shell cutter and extended guide share rounded tips with the cap. At rest the nominal gaps are 0.56 mm at each tip and 0.61 mm at the sides. The compiler probes the finished opening and checks the continuous rocking envelope. Insert the rocker from below the panel before fitting the membrane. The 1.25 mm thick retaining flange overlaps the opening by 1.40 mm at each tip and 1.35 mm at the sides when centered. These are nominal gaps and overlaps. Check pull-out, pivot retention, tolerance buildup and binding at the break before manufacturing.
- **Face buttons.** A, B, Start and each C button move 1 mm along the bore, leaving 0.8 mm between stem and contact. Align each [flange tab](../../../../../tools/n64_cad_compile/controller/controls/README.md#seven-captive-keys) with the matching pair of rails before insertion. The nominal rubber geometry stays at rest in the scene. Measure force, compression and return with actual membranes.
- **L/R.** Each key has its own exported solid, paired journals and actuator bit. See the [measured clearances and remaining trials](../../../../../tools/n64_cad_compile/controller/shoulder/README.md).
- **Rear Z.** The paddle travels 0.75 mm. At full travel the nominal gap to the [switch carrier](../../../../../tools/n64_cad_compile/controller/controls/rear/README.md) is 0.270 mm. The membrane touches the paddle at rest. Allowing 0.13 mm lost lift and 0.05 mm height variation leaves 0.07 mm closing reserve. The board stays with the keeper when the upper housing lifts. The two [fixture leads](rear/lead.omg) stay with the main PCB in the exploded pose, which assumes desoldering W1 and W2. Verify actual motion, web force, edge bond and wiring before use.

## Check the seven shell fasteners

The [compiler](../../../../../tools/n64_cad_compile/controller/README.md) sizes passages against the nominal Ø2.50 major envelope. The assembly shows the proposed Ø1.96 root inside the Ø2.10 pilot. This leaves 0.07 mm radial room before allowance for polygon error. The 12 mm core shares a continuous boundary with the underside of the Ø4.50 head. The 1.70 mm head carries a four-arm tapered drive with 0.85 mm of material under its floor. These are installation envelopes. Select a stock screw and verify thread forming, drive fit and pull-out before tooling.

## Proposed moulded stock

[Stock colours](n64_controller.omg) are single sRGB inputs per component. The registered gray photo and [matched views](../../../../../tools/n64_mechanics/README.md) show the ring distinctly lighter than the dark opening, a near-neutral rocker, and a cool light spindle. The old 0x313235 ring stock read almost black in both the real-time view and a full triangle trace. Review the current medium gray with the same lights as the shell, including oblique angles. No colour card, spectral reflectance or verified resin lot was available. Photograph real moulded chips alongside a reference sample under controlled illumination before specifying pigment or mould polish.
