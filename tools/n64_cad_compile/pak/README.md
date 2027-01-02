# NUS-004 Controller Pak

Run the [CAD compiler](../README.md) with `pak` for the carrier, service cap and card gauge, then `controller` for the receiving sleeve. Keep the [handset datums](../../../consoles/n64/hardware/enclosure/controller/pak_datums.omg) common to both builds. The [assembled hardware](../../../consoles/n64/hardware/enclosure/controller/pak_hardware.omg) adds screws, both banks of fingers and component clearance volumes.

## Register the opening

Use millimetres. Insert along +Y. D = −Z increases toward the cord. The [CFS8120 controller](../../../consoles/n64/hardware/board/controller_reference.md) locates J1 at X = 0.319, Z = −58.55. Its two banks of sixteen terminals have a 1.50 pitch. The sleeve axis is 0.75 nearer the player than the electrical centre.

For an independent envelope, intersect the lower shell triangles archived at `ee3d767e` with axis rays. Apply a −2.616 offset to raw Y before the [post-axis rotation](../controller/deck/registration.md#establish-two-frames) and use −4.25 in place of +0.55 for the final Y translation to place the PCB underside at 22.40. Keep all crossings. Take the two long internal walls on either side of the connector, excluding short rib returns. These are measurements of an uncalibrated community mesh.

| Section | Inner boundaries | Span |
| --- | --- | --- |
| Z = −56, Y = −21 | X −25.455 to 26.570 | 52.025 |
| Z = −56, Y = +8 | X −24.931 to 26.046 | 50.977 |
| X = 20, Y = −21 | D 49.013 to 65.787 | 16.774 |
| X = 20, Y = −6 | D 49.840 to 65.369 | 15.529 |
| X = 20, Y = +9 | D 50.708 to 65.131 | 14.423 |
| Z = −66.5, Y = −22 | Finger opening X −15.808 to 16.916 | 32.724 |
| Z = −66.5, Y = −8 | Finger opening X −7.166 to 8.402 | 15.568 |

At X = 20 the two rim heights are −21.378 at D = 47 and −24.221 at D = 68. The slope is 0.135 mm per mm in Z. Use 0.13 and a symmetric intercept of −22.70 at D = 57.80. After a 0.30 entry chamfer the proposed sleeve narrows from 52.00 × 16.60 to 50.70 × 14.80 at Y = 11.40. The 0.65 side setback provides 1° draft. The core ends in a level contact opening and does not attempt to reproduce the donor's local ribs. See the [sleeve](../controller/README.md#controller-pak-sleeve) for the draw and travel checks.

## Check independent replacements

* [Element18592’s FRAM replacement](https://github.com/Element18592/N64-FRAM-Memory-Pak/tree/9203d0eca585acdcfb2cbdcab111fe865e8bddf0) specifies 1.20 stock and OEM housing compatibility. Its `Gerbers/FRAM Pak.GML` uses two integer and five fractional digits in inches. Multiply the coordinate differences by 0.000254 to recover millimetres. The outline centreline spans about 41.86 × 33.94 with a 25.42 tongue extending 10.44 to 10.55. The first D11 finger runs in `FRAM Pak.GTL` have 1.00 width, approximately 1.51 pitch and 5.28 length.
* [CPAK2040](https://github.com/zwenergy/CPAK2040/tree/16c1cd8aff02875f6252409f3fb89c48d0c309bc) specifies 1.20 stock, a bevel and contact finish. Overlay `stl/front.stl` and `stl/back.stl` in their shared frame. At Z = 13 and Y = 10, 20 and 50 the four wall crossings are X 9, 10.30, 57.70 and 59. At X = 34, Y = 25 the external Z values are 7.20 and 20.80. This gives a 50.00 × 13.60 section. This longer enclosure carries different electronics. Its revision 1 PCB uses 1.50 pitch, 1.00 wide fingers 8.00 long.
* [Rear view](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/5.jpg) shows the cable-side finger scoop in the empty sleeve. This view gives no calibrated depths.

The proposed housing retains 13.60 depth and takes 0.30 off each side of the comparison width for running clearance. Neither replacement establishes the OEM screw, latch, cap or case profile. Verify interchangeability and retention with physical specimens.

## Assemble the replacement

The [carrier](housing.omg) is 49.40 × 13.60 R1.80. Its leading face stops 0.30 short of the bay floor and 0.40 short of J1. A 54.20 × 18.80 R2.50 service cap bears on the slanted rim. Its free surface is at −25.40 when D = 57.80, 2.70 proud of the rim. Add 0.13 × (Z + 57.80) to the rim and cap heights at other depths. Five 0.60 deep flutes at 2.20 pitch leave 1.00 nominal wall. The marking recess measures 39 × 8.30 × 0.25 with a minimum nominal separation of 0.80 from the screw counterbores.

Slide the [bevelled card](sections.omg) into the open carrier. Its outline is a symmetric nominalisation of the replacement board, 41.80 × 33.94 with relieved top ears, rounded bottom cutouts and a 25.40 × 10.50 tongue. The 1.20 card has 0.15 rail play per side and seats against the roof at Y = 9.50. The last 0.50 tapers to 0.80 tip thickness. Seated pads extend from Y = 13.20 to 19.20 and meet the two banks of loaded jaws at Y = 16.00. The cap has a 32 × 2.60 ledge supporting the opposite edge at Y = −13.94.

Fit two provisional M1.6 × 8 screws along +Y at X = −16.681 and +17.319, Z = −53.95. The Ø1.90 passage opens into a Ø3.70 counterbore with a level seat at Y = −23.40. The Ø3.00 × 1.00 head stays at least 0.30 inside the inclined surface. The Ø1.25 root gauge starts where the Ø1.60 shaft first reaches the inclined carrier and ends 0.20 short of the Ø1.35 pilot floor at Y = −15.20.

## Check the fit

[Final checks](assembly.omg) require paired topology, expected Euler characteristic, nonadjacent face separation and independent sections before export. The dry card must advance 44.10 continuously in six intervals, from 44.20 below home to 0.10 short of the shoulders. At 4.00 below home a lateral displacement must meet the 0.04 clearance threshold after 0.11 ± 0.005.

[PAK_INTERIOR](clearance.omg) sweeps a circumscribed CR2032 and washer, package envelope and the complete plated band through 44.00 of insertion to the seated pose. At home the package bounds must clear the case by 0.80 and cap by 1.50. Check the opposite failure mode by shifting the engaged band along Z. It must reach the 0.04 threshold after 0.175 ± 0.005. This independently tests the physical exit slot against the 1.27 plated thickness.

Use the [J1 mating study](../../../consoles/n64/hardware/enclosure/controller/socket/README.md) to inspect contact loading, registered drilled board, shield tabs and installed sections. Verify [loaded desk support](../../n64_mechanics/README.md#find-a-board-opening) with the actual cap in place. The card export represents bare mechanical stock. Wiring, component retention, cell safety, circuit layout, plating, spring pressure, process variation, tightening torque, housing wear and long-term balance require separate qualification.
