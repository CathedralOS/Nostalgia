# P7 plug springs

Use the [board contact table](../../../board/layout/rear_terminals.omg) for the twelve tail stations. The [mating frame](../rear_contacts.omg) maps the odd numbers to the upper bank. These coordinates come from the reference layout. The spring shape, material parameters, clamps, clearances and contact force limits are proposals for an **unpowered fit trial**.

| Task | Source |
| --- | --- |
| Change the formed strip, tongue ramps or insertion model | [leaf.omg](leaf.omg) |
| Set stock ranges and screen force, stress and release | [qualification.omg](qualification.omg) |
| Change the plug ribs or the end wall | [Housing](../../../../../../tools/n64_cad_compile/console/rear/housing.omg) |
| Check all twelve lanes on final stock | [Compiler checks](../../../../../../tools/n64_cad_compile/console/rear/p7.omg) |
| Compare free and seated inserts | [Inspector](../../../../../../tools/n64_mechanics/README.md#export-the-rear-connector-inserts) |

## Assembly in millimetres

A straight contact merely touching the blade opens at a 0.020 shift away from it. The original 2.30 high slot also left just 0.010 behind the tip. Use a 1.00 × 0.16 formed strip with 4.60 from the root to the crown and a 1.00 entry curl. The unloaded crown is 0.665 from the centre plane. The opposing blade surface sits at 0.85, for 0.185 nominal lift. The crown sits at Z −69.80, 1.00 along the exposed flat.

The mouth opens to 14.45 × 3.86 except for four longitudinal ribs. Their 1.77 throat limits straight vertical displacement of the bare 1.60 tongue to ±0.085. Place the ribs between lanes at X 60.53 and 70.49. Check against the fully populated jack, since an insert at the rail would change the stop. The existing 0.175 lateral play leaves at least 0.695 strip overlap with a 0.74 wide blade in parallel insertion.

The 0.55 straight clamp crosses the plug's Z −74.50 end wall with 0.10 exposed. The next 2.00 forms a jog towards the outside, followed by 0.85 of straight tail. Retain that material within the overmould from Z −74.50 to −77.80. The proposed carrier stock includes the insert volume. The probe checks support and unblocked space in front of the clamp. Tooling for holding the metal during moulding, insulation between tails, cable termination and pull strength all need separate review.

## Bench checks

* Use `n64_cad_compile console`. The `REAR AV` report includes both contact banks. It measures the housing and blade profiles, the root and relief walls, and the seated leaf height. The operating sweep solves the tongue bevel and the metal clip separately, taking the greater required lift. It samples 0 to 2.50 withdrawn every 0.025 at both guides and centre. The load should fall monotonically on withdrawal and release off the metal without a second engagement. Check 40 mN minimum over the first 0.80 and peak calculated stress below 450 MPa.
* Fabrica's square-entry screen extends the flat stock and bare core to their leading corners. This bounds the obstruction on the two relieved ramps. Vary core ±0.010, metal projection ±0.005, rib half-gap ±0.005, free half-gap ±0.010, width ±0.015, gauge ±0.005 and effective modulus 110 ±5 GPa independently. At each of the 128 corners check both guide stops and insertion depth ±0.075. The 51,712 conditions give 68–391 mN and 390 MPa peak in parallel motion.
* Repeat those 51,712 conditions including the roll allowance. In the plug's frame the tongue midline is linear across the width. Both outer rib edges constrain its height. Even for the smallest core the maximum absolute slope is 0.095 / 5.43. Extend this bound to the outboard strip edges and include the projected blade gauge. Adding the resulting 22.832 µm gives 46–421 mN and 421 MPa peak. The earlier 0.88 × 0.15 strip passed in parallel and lost the minimum force under roll. The independent formed-axis check leaves only 1.629 µm clearance at the nearest other facet in the worst case. Inspect contact spread and any secondary bearing on a coupon. These proposed tolerances require measurement.
* Run `--group AVLeafTests::run` with the [mechanics tests](../../../../../../tools/n64_mechanics/README.md). Include the open contact, blocked root, inadequate entry gap and overstress cases.
* Compare the exported insert solids independently. At ±0.17 lateral offset the seated guides allow ±0.085 vertical travel. The ±0.095 challenge intersects the housing by 0.043 mm³. A nominal seated contact is a 0.74 line on the faceted crown. The spring tail displaces 0.534 mm³ of moulding. Free and seated positions must share this captured volume. **Never install both shape variants.**

The finished housing must clear a ±0.85° roll about the plug axis. Rib intrusion into bare tongue must be measurable at 0.95° in both directions. A separate STEP readback gives 0.00435 mm clearance at 0.85° and first interference between 0.89° and 0.90°. In the straight check the full four millimetres of travel are split into eight half-millimetre intervals. The 0.085 gap needs 119 conservative steps per interval at a 0.080 minimum. Longer intervals exceeded the 128-step budget.

The straight beam and formed-axis checks estimate elastic response. They omit friction, yaw, pitch, twist of the spring, clamp compliance, forming history, local pressure, wear and fatigue. The extrusion follows the normal-deflection model, so its developed length is approximate. Use the free form as the forming reference and check actual bend radii, springback, gauge, preload, wire support and repeated engagement on measured stock. The seated solid is a fit envelope. No electrical function or interchangeability follows from these checks.
