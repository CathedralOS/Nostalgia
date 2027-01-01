# Controller electrical review

[Board and gauge](../controller_reference.md) · [200010-00 source](https://github.com/RWeick/N64-Controller-CFS8120-200010-00/tree/cb21baaaad183410c0439e65bd702f83788aa32f) · [700010 source](https://github.com/RWeick/N64-Controller-CFS8120-700010/tree/04b94f183506cfe6705001fb9d5a1c162d39fbce)

**Keep 200010-00 as the mechanical reference. Hold both electrical layouts.** The 700010 layout has fewer total DRC errors, yet its C-Up switch connects to ground even before the button is pressed in the copper model.

| KiCad 9.0.2 check on the pinned sources | 200010-00 | 700010 |
| --- | ---: | ---: |
| DRC errors | 315 | 313 |
| Shorting items | 31 | 35 |
| Mask bridges | 196 | 195 |
| Clearance errors | 60 | 60 |
| Keepout errors | 14 | 14 |
| Footprint type errors | 9 | 7 |
| Courtyard overlaps | 1 | 1 |
| Incomplete thermals | 4 | 1 |
| Unconnected items | 0 | 0 |
| Board to schematic pad net conflicts | 6 | 5 |
| Schematic power inputs without drivers | 2 | 2 |

## Distinguish switch artwork from actual shorts

Every short flag, mask bridge and keepout error involves switch artwork. The interdigitated fingers use unassigned copper graphics. A DRC report about an unnamed net touching a named trace cannot establish which electrode it belongs to.

An independent geometric check merged copper polygons separately on F.Cu and B.Cu with KiCad's `ConvertBrdLayerToPolygonalContours` and `SHAPE_POLY_SET.Simplify`. For each numbered pad and via carrying a net, locate its centre in the merged regions. Join the front and back regions through shared plated pad and via identifiers. Look for differently named terminals on a common region and for nets divided across regions. This screens the saved copper geometry, including contact art. It omits drilling tolerances, carbon printing, solder, and the physical switch.

* **200010-00** had no mixed named nets or divided terminal groups in this check. That leaves open whether the named nets are correct.
* **700010** merged CU and GND at SW8. In KiCad coordinates, the Ø0.8 mm CU via at (193.442600, 88.504400) overlaps a 0.90 mm wide vertical copper stroke at X = 194.216624 by 0.075976 mm. The stroke ends at Y = 90.576223 and reaches the 1.0 mm ground trace starting at (194.030200, 91.022200). Move the via and reroute away from the grounded electrode. Recheck the spring and carbon contact area before placing a replacement via.

## Work required on 200010-00

1. Trace CNT-NUS on a donor of the same revision. The PCB assigns pins 1, 19, 33 and 51 to VCC, GND, VCC and D5. The schematic calls all four unconnected. R1 has reversed oscillator pad numbering. Identify the populated oscillator and reconcile the schematic, pad numbers and actual continuity. The two board revisions also have different data interfaces. Pins 22 and 23 share F3.Data on 200010-00. They split into Data.In and Data.Out via different components on 700010. Its five parity warnings concern those two net names.
2. Rebuild each electrode as one numbered custom pad with its full finger geometry. Preserve separate signal and return paths. Obtain mask opening, finish, carbon overlay, registration and wear specifications from the manufacturer. Keep unrelated vias and tracks outside the active area. Recheck all 11 switches open and pressed.
3. Reroute XB near J6 pad 5 and CU near J5 pad 1. Clearances are 0.1988 and 0.1989 mm against the existing 0.2000 mm rule. The other 58 clearance errors involve switches. Repair the isolated ground thermals at J1 tab 33 and C2 pad 1, and restore both required spokes at D1 pads 2 and 3. Refill and review both layers. Reconcile H5/H6 courtyards, footprint attributes, and library links.
4. Verify the supply path from the cable through the actual filtering circuit. Both schematic ERC runs report undriven GND and 3.3 V inputs at J1 pins 1 and 15. Model the source accurately. Require clean ERC, parity, DRC, independently checked CAM and a bench-tested prototype before release.

## Connector stack

The two boards agree on J1–J6 pad positions. The pin numbers below follow the footprint viewed in board coordinates. A physical mating face may reverse the apparent order.

| Interface | Measured layout and remaining work |
| --- | --- |
| J1 Pak | 32 staggered Ø1.00 mm plated drills on four rows at ±1.10 and ±3.30 mm from the centreline. Adjacent projected columns are nominally 1.50 mm apart. Ground tabs 33/34 sit at X = ±14.675 mm with different plated slots, 1.35 × 2.20 and 1.35 × 2.75 mm. Two Ø4.30 mm nonplated holes sit at X = ±20 mm. Confirm shield, retention, keying, engagement and wipe on the actual connector. |
| J2 cable | Pads 1–4 carry data, ground, ground, 3.3 V. Pad 3 has no drill. Confirm strain relief, polarity, wire gauge and ground termination. |
| J3 / J4 / J5 | Left, right and Z, respectively. Each pair uses pin 1 signal and pin 2 ground at 2.50 mm pitch. J5 rotates −90°. Allow wire bends and solder height. |
| J6 stick | Pins 1–6 carry XA, VCC, GND, XB, YA, YB at 2.00 mm pitch. Measure the plug body, harness sweep and latch. |

The displayed Pak rails extend from Y = 22.4 down to 13.9 mm. The card tongue ends at Y = 19.8 mm, giving 5.9 mm nominal engagement and 2.6 mm to the PCB underside. The 2.0 mm channel around a 1.6 mm tongue leaves 0.20 mm per side. These are prototype envelope assumptions. The copper reference supplies hole centres, without a mating connector drawing or insertion force curve. The [mechanical gauge](README.md) omits all plated holes and slots.

## Repeat the comparison

Use the same DRC command as the [board review](../controller_reference.md#reproduce-the-electrical-review) in each linked checkout. The 700010 PCB SHA-256 is `0d060e8e7f35fa9e446d1f3a1f925b55576d5766aad07e2fcfe7e417202f731c`. Run the following independently, since ERC returns a nonzero status on both.

```sh
kicad-cli sch export netlist --format kicadxml -o schematic.xml N64_Controller.kicad_sch
kicad-cli sch erc --exit-code-violations --format json -o erc.json N64_Controller.kicad_sch
```
