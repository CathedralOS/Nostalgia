# Joybus mating geometry

The [plug and port](n64_plug_solid.omg) share the [console axes](../console/nus001_datums.omg). Local +Z points out of the console along the cable. The case cutter uses the outer socket profile. These mating parts belong to the scene and remain separate from the eight mechanical exports.

## Reference and design choices

FreeCAD inspection of the [loopj aftermarket port STEP](https://github.com/loopj/n64-controller-port/tree/5251c52c45d809484b07b7851a892f735144e4fc/N64_ControllerPort.3dshapes) found three Ø2.00 mm pins at X = −4, 0 and +4 mm. They terminate 3.45 mm behind the front face. The model has Ø3.52 mm contact wells and upper arc radii of 8.555 and 6.415 mm. The [KiCad footprint](https://github.com/loopj/n64-controller-port/tree/5251c52c45d809484b07b7851a892f735144e4fc/N64_ControllerPort.pretty) specifies Ø2.20 mm plated drills at 4 mm pitch. The console board simulates the contacts with simplified pads. A fitted right-angle terminal and PCB drill pattern still require design.

The [carrier](joybus_carrier.omg) uses three through bores. The [contact model](joybus_contacts.omg) centres the bores on the pin axes and uses a chamfered pin tip and split receiving sleeve. The proposed plastic sections, seat depths and contact geometry assume straight insertion. The sleeve represents its shape under load.

| Interface | Nominal seated relation |
| --- | --- |
| Grip and bezel | Grip front at Z = 4.50 mm, bezel at 2.85 mm |
| Hollow shroud | Tip at −7.25 mm, socket floor at −9.50 mm |
| Carrier and plug floor | Carrier face at −0.20 mm, plug floor at +0.80 mm |
| Sleeve and well | Ø2.80 mm sleeve in a Ø3.52 mm bore, 0.36 mm radial gap |
| Pin and spring | 4.95 mm straight bearing length after the lead-ins |

The [mechanics tests](../../../../../tools/n64_mechanics/README.md) check the yawed seating axes, sampled D sections, contact registration and closed solids. Verify production tolerances, keying, retention, spring preload, plating, termination, strain relief and insertion force against a physical plug and socket before release.
