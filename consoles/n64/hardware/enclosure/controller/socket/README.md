# NUS-005 J1 and NUS-004 mating study

Use [fit.omg](fit.omg) for datums, registration, the contact load and insertion sweep. [assembly.omg](assembly.omg) builds the proposed socket. [pak_hardware.omg](../pak_hardware.omg) places the mating fingers on the same axes. Run [n64_inspect socket](../../../../../../tools/n64_mechanics/README.md#inspect-j1-and-the-pak) to cut the actual meshes.

**Prototype only.** The [CFS8120 board](../../../board/controller_reference.md#pak-socket-and-unresolved-wiring) fixes hole positions, slot sizes and signal names. The [Pak references](../../../../../../tools/n64_cad_compile/pak/README.md) support 1.20 mm stock, the 25.40 mm tongue and a bevel. CPAK2040 revision 1 has two banks at 1.50 mm pitch with 1.00 mm wide lands. Verify bank orientation against a donor before powering hardware. The proposed lands are 6.00 mm long with a 0.80 mm setback and 0.035 mm finished conductor height. No donor spring dimensions, material certificate, force measurement or full tolerance stack are available.

## Register the parts

Both the assembly and the section study place the socket using the board's J1 footprint. The pinned donor defines this through-hole footprint on `F.Cu`. The body sits on the underside, with the tails pointing through the board toward the top. The mount requires 34 distinct plated terminals and two owned nonplated holes. A second check in [fit.omg](fit.omg) compares the pin and locating coordinates with the donor. The card and shell keep their independent mechanical datums.

The origin on the controller board is the midpoint of the Ø4.30 mounting holes, X 0.319, Z −58.55 mm in the controller. +V points toward the cord along −Z. Insert the card along +Y. Pins 1–16 face the player at −V, pins 17–32 face +V, and each bank starts at +X. Blade centres follow the registered drills, including the rear row's 0.002 mm deviation from nominal. Both slotted shield tabs stay centred on the milling paths even where copper is offset.

| Interface | Proposed nominal geometry in mm |
| --- | --- |
| Board mounting | Ø3.90 × 1.40 posts at X ±20 relative to J1. Wings bear on the underside at Y 22.40. Tail tips finish 0.55 beyond the 1.60 board. |
| Through contacts | 0.60 × 0.16 strip through Ø1.00. Minimum radial clearance to a corner is 0.190. |
| Ground tabs | 0.36 × 1.50 and 0.36 × 2.05 through 1.35 wide rounded slots, minimum end clearance to a corner 0.303. |
| Shield | 8.80 deep through an 11.00 passage. The shield projects into the passage to Y 11.50. |
| Guides | Side lead-in from X ±13.45 to ±12.85. Bare outer margins ride between V ±0.68 rails. The inner funnel opens to V ±2.20 and stops at ±1.00 above the plated fingers. |
| Contact | Coined crown at Y 16.00. Each unloaded face stands 0.50 from the centre plane. Straight clamp starts at Y 20.20. Tip bevel reduces the card to 0.80 over its last 0.50. |

The entrance accepts more translation than the constrained portion. The model checks aligned insertion and the final guide limits. It does not simulate capture from an oblique or misaligned approach. Confirm friction, lead-in clearance and stiffness before relying on self-centring.

## Interpret the checks

In the [population fit](../../../../../../tools/n64_cad_compile/qualification/joints/population_fit.omg)
check both body envelopes against the finished lower. The 8.80 mm shield
overlaps the full thickness of the floor above Y = 11.50. It leaves
0.20 mm per side in the old 9.20 mm passage. The uncertainty bound at
this footprint adds 0.853 mm per side for board drift and placement.
That moved the shield into the rear lip at Z = −63.803, Y = 13.80.
Check 5181 measured −2.65 mm in the closing direction. The revised
opening reaches Z = −64.05, leaving 0.247 mm beyond the expanded
box along Z. The locating wings sit higher and need their own sweep.
The 1.15 mm land to the rear sleeve wall is a nominal drawing dimension.
Check it after any change to the card offset, corner radius or sleeve.

The proposed spring stock uses E = 110 GPa. The ideal cantilever estimate uses a 4.20 mm span and 0.135 mm nominal lift. It gives 123 mN transverse tip load per strip and 202 MPa root bending stress. At the ±0.08 transverse guide limit the minimum load is 50 mN and the opposite strip reaches 322 MPa. At ±0.15 lateral displacement the smallest finger edge margin is just 0.048 mm. Include board routing, drill position, plating and stamping tolerances before choosing a process. Neither that margin nor the unqualified stock establishes reliable service.

The solver checks the breakpoints of the bevel, laminate, plating and free spring at a given insertion. The sweep samples 121 positions at 0.05 mm spacing, centred and at opposite guide limits. From the aligned seated position the last sampled plated contact is 3.40 mm out and the last spring load is 3.95 mm out. These are sampling bounds. Verify insertion and extraction forces, forming radii, retention, creep, wear, permanent set and cycle life separately.

The workbench stores the assembled pose. Exploded views move rigid subassemblies and keep the seated shape of the jaws. The socket study rebuilds the springs at each selected position. It cuts the loaded and released solids, the real milled controller substrate, assembled Pak and shell. This is a dry fit. The comb and shield are mating sections for review. Copper build-up inside the board, solder fillets, forming tools, molded part consolidation, draft and shrinkage still need design. The routed prototype connects all 32 numbered contacts and two shield slots. Passing the fit and CAM checks does not qualify a powered unit.
