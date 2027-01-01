# Rear Z switch

The [keeper](cradle.omg) on the stick module carries the rear switch. [This assembly photo](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/4.jpg) shows a switch against the back of the module and leads leaving it. The specimen has modified wiring. The bracket, stock and switch dimensions below are a proposed replacement. No original switch or material was measured.

## Assemble the prototype

1. Build the [stick](../README.md#proposed-fit-in-millimetres) with `n64_cad_compile stick`. The lower bearing, two ribs and slide form one part, `n64_socket`. The two ribs and bridge enclose a second through opening, giving Euler characteristic −2.
2. Prepare `n64_z_board` as an 11.40 × 9.00 × 1.20 mm FR4 coupon. The main CFS8120 board ends at or behind Z = −18.50 in this region. There is no supporting laminate under the coupon at Z = −11.50 to −2.50. The earlier 1.80 mm thick plate hung in this gap and left too little space for the lower shoes.
3. Use the [rear contact drawing](../../../../../consoles/n64/hardware/board/layout/controller/rear_contact.omg). Place two 1.20 × 2.40 lands 0.035 high on the lower face. Their centres are ±0.80 from the board centre along X. The 0.40 split faces a conductive pill of radius 1.75. The [switch coupon command](../../../../n64_mechanics/README.md#inspect-and-export-a-switch-coupon) exports the silicone web and conductive insert separately. Align their shared axis with the Z paddle at X = 0 and Z = −7.00.
4. Before installing the module, slide the coupon along +Z from 6 mm behind the stop. Centre it between the retaining shoes and the seat, 0.15 below its working plane. The channel opens to 12.00 × 1.50. At 0.02 short of the stop, raise it to the seat at Y = 22.40 while advancing the final 0.02 to Z = −2.50. The moving web faces −Y. Each shoe overlaps the centred board by 0.90.
5. Fixture the board against the top and end planes. Use an edge bond at the lateral guides to hold the centred position and prevent withdrawal. Keep adhesive clear of the moving web and faces that set the assembled height. The fit assumes a bonded position. The 0.30 side and height gaps alone do not locate the board precisely.
6. Assemble the bearing using the [keeper sequence](../README.md#proposed-fit-in-millimetres). Fit the [two-wire Z harness](../../../../n64_mechanics/rear/README.md#wire-the-unpowered-fixture) to J5 before installing the main board. Register both parts in a fixture with the lower shell off, then solder the W1 and W2 laps from below.
7. Lay the paddle in the lower shell and close the case. Verify that the rear switch settles on the paddle. During disassembly the paddle remains in the lower shell. Desolder W1 and W2 before separating the keeper from the main board.

The STEP and STL describe the bare stock. Use `n64_inspect z-board` for the [unpowered switch board, Gerber layers and J5 continuity checks](../../../../n64_mechanics/rear/README.md). Confirm the contact and seating heights with the actual plated board. Verify lead clearance and strain relief before committing the edge bond.

## Read the measurements

[Fit checks](fit.omg) run on the actual exported solids and the same dome sections used by the assembly. Use `controller` for the receiver, `stick` for the module and `qualify` to bind all finished files to the manifest.

- `SWITCH_SOCKET` measures the bare race against the old perpendicular insertion path. It must clear before adding the slide. On the finished part the shoes must block that same path 2.58 mm before seating.
- `Z_CARRIER` checks continuous insertion, four seating witnesses and five independent stops. Require 0.30 lateral travel, 0.15 up and down from mid-slot, and 0.60 to the closed end from the check station. The paddle must clear the holder over its full 0.75 stroke. Nominal pressed gaps are 0.270 to the shoes and 1.650 to the laminate.
- `Z_WEB` and `Z_INSERT` repeat both insertion segments with the actual 16-sided mouldings. Each needs at least 0.50 clearance from the holder. The printed seated bound is capped at the query radius of 1.50.
- `Z_CONTACT` assesses the contact stack. A 2.40 mm web touches the unloaded paddle. The 0.65 thick insert sits 0.50 above the lands. With 0.05 mm assembled height error the minimum open reserve is 0.45. The upper case ledge at Y = 33.40 leaves 0.12 nominal play above the keeper at Y = 33.28. Inspect sixteen stations on the finished ledge and allow up to 0.13 lost travel. With that loss the minimum closing reserve is 0.07. A 0.60 contact gap would miss closure by 0.02 at nominal play. The negative fixture retains that case.

With no lost motion, deformation after closure can reach 0.30 mm. The static renderer keeps the undeformed web. The travel calculation requires less than half a pill thickness of deformation and two covered contact disks of radius 0.25. This geometric screen cannot predict force, material strain or durability. Bench-test web collapse, off-axis actuation, continuity, switch return, bond strength and wear.

The proposed PA12 slide uses 1.08 mm thick shoes, 1.20 side walls and 1.80 ribs. The 0.27 pressed clearance barely exceeds the 0.25 nominal process floor. The 0.05 assembled height allowance is tighter than the example as-printed tolerances. Machine or select mating parts, then measure the seat, play, paddle stroke and contact gap as a stack. The model is unsuitable for tooling release without that evidence.
