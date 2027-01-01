# NUS-004 Controller Pak

Run the [CAD compiler](../README.md) with `pak` for the carrier, service cap and card gauge. Run `controller` for the receiving sleeve. Keep the [handset datums](../../../consoles/n64/hardware/enclosure/controller/pak_datums.omg) common to both builds. The [assembled hardware](../../../consoles/n64/hardware/enclosure/controller/pak_hardware.omg) adds screws, contact envelopes on both sides of J1 and component clearance volumes.

## Evidence

* The [CFS8120 controller](../../../consoles/n64/hardware/board/controller_reference.md) locates J1 at X = 0.319, Z = −58.55 mm. Its two banks of sixteen terminals have a 1.50 mm pitch. The axis of the shell opening sits 4.05 mm nearer the player than the contact plane.
* [Element18592’s FRAM replacement](https://github.com/Element18592/N64-FRAM-Memory-Pak/tree/9203d0eca585acdcfb2cbdcab111fe865e8bddf0) specifies 1.20 mm stock and compatibility with OEM housings. The centreline of the outline in `Gerbers/FRAM Pak.GML`, in 2.5 inch format, measures about 41.86 × 33.94 mm with a 25.43 mm tongue extending about 10.5 mm. The top artwork uses fingers about 1.00 mm wide. Those widths guide the transverse section. This proposal lengthens both the card and tongue to meet our J1 depth.
* [CPAK2040](https://github.com/zwenergy/CPAK2040/tree/16c1cd8aff02875f6252409f3fb89c48d0c309bc) also specifies 1.20 mm stock, a bevel and contact finish. Its longer enclosure serves different electronics. The [underside photo](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/5.jpg) shows a finger scoop in the empty sleeve on the cable side.

The carrier profile, collar, screw pattern and grip below are proposed dimensions. There is no measurement of an original installed NUS-004 here. Verify interchangeability on specimens before relying on it.

## Assembly in millimetres

Use +Y to insert the cartridge. The [housing](housing.omg) spans 48.80 × 20.80 with R2.60 corners. At full insertion its front face stops 0.30 short of the bay floor. A 53.20 × 26.80 R4.00 shoulder bears against the sleeve at Y = −21.50. Allow 0.40 per side in the entry. The cap surface at −24.10 sits 0.40 inside the mouth. Five 0.60 deep rear flutes at 2.20 pitch leave 1.00 nominal wall at their centres. The recessed marking area is 39 × 10 × 0.25.

Slide the [bevelled card](sections.omg) into the open carrier. The width is 41.80, height 38.50 and tongue width 25.40. The card shoulders bear at Y = 5.60. The leading 0.50 tapers from 1.20 to 0.80 total thickness. Seated contact pads extend from Y = 13.20 to 19.20 and meet the loaded contact envelopes at Y = 14.80 through 17.20. Close the service cap so its 35 × 3.20 ledge supports the opposite board edge at Y = −18.50.

Fit two provisional M1.6 × 8 screws along +Y at X = −16.681 and +17.319, Z = −47.40. The Ø1.90 passage opens into a Ø3.70 counterbore with seat at −22.90. The Ø1.25 root gauge ends 0.20 short of the Ø1.35 pilot floor. Measure the pilot, tightening torque and plastic damage with real fasteners after processing.

## Checks and limits

[Final checks](assembly.omg) require paired topology, expected Euler characteristic, nonadjacent face separation and independent section readings before export. The dry card passes through the rails along 42 mm of continuous travel in six adjoining intervals, stopping 0.10 short of seating. A negative check translates the engaged board 0.30 sideways. It must hit the 0.04 clearance threshold after 0.11 ± 0.005. The [pose test](../../n64_mechanics/cartridge_tests.omg) checks withdrawal on the tilted controller axis and rejects a vertical world-space withdrawal.

Use the [J1 mating study](../../../consoles/n64/hardware/enclosure/controller/socket/README.md) to inspect the spring load, registered drilled board, tab fit and seated case sections. The card export represents bare mechanical stock. CR2032 and SRAM envelopes reserve space. Wiring, component retention, cell safety, circuit layout, plating, spring pressure, guides under load and long-term wear require their own verification. Test both halves on the intended fabrication process before fitting any powered hardware.
