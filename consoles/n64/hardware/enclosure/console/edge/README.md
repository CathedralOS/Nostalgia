# Console J1 to Game Pak EDGE1

Use this eight-position prototype only for an **unpowered fit trial**. It exercises the routed [CPU board](../../../board/nus_fabrica_pcb.omg) and [cartridge](../../../board/layout/cartridge.omg). The [controller accessory socket](../../controller/socket/README.md) has separate datums and terminals.

| Task | Source |
| --- | --- |
| Locate the toe, crown and guides or change the proposed spring | [fit.omg](fit.omg) |
| Vary the sorted stock, rail and registration errors | [operating.omg](operating.omg) · [Fabrica card screen](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/mechanics/structural/card_screen.omg) |
| Follow the shell roll and size the dust-door spring | [doors.omg](doors.omg), [dust-door assembly](../README.md#game-pak-assumptions) |
| Inspect the jaw sections and repeated seated contacts | [assembly.omg](assembly.omg) |
| Create the free-state contact STEP and STL and check insertion | [Terminal compiler](../../../../../../tools/n64_cad_compile/cartridge/terminals.omg) |
| Create the outer guide | [Guide compiler](../../../../../../tools/n64_cad_compile/console/cartridge_guide.omg) |
| Run the fault tests | [GamePakContactTests](../../../../../../tools/n64_mechanics/README.md) |

**Never power this fixture with a donor card.** The supply blade projects onto front pad 2, a ground position. Run [`n64_inspect mating`](../../../../../../tools/n64_mechanics/edge/README.md) for the independent card and drill survey.

## Evidence and limits

The [NUS-CPU-03 schematic](https://github.com/RWeick/NUS-CPU-03-Nintendo-64-Motherboard/blob/168bb78b04a02e3ef8f32dfca7e18a22c5853a91/NUS-CPU-03.kicad_sch#L55110) names the cartridge slot P5 and gives no mechanical datasheet. The community [OpeN64 footprint](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/OpeN64/OpeN64.pretty/OpeN64_P5_Cartridge_Slot.kicad_mod) uses two rows of 25 through holes, approximately 2.50 mm pitch, 1.10 mm drills. The [RCP Flex Suite author](https://github.com/CrazyGadgetMods/N64-RCP-Flex-Suite/blob/c022f9510d3a986e71016d55987d8ba7ad561991/README.md#L17) identifies a footprint error in the replacement receiver, so it supplied no dimensions here.

The OEM strip section and material remain unknown. Our alternative uses a **single bank of eight SMT tails at 4 mm pitch**. A 50-way through-hole part cannot fit this board. Full connector sourcing, 50 positions, correct bank orientation, pinout, power sequencing, the remaining nets and electrical validation are release blockers. A passing cross-board check covers only the authored nets.

## Routed mating edge

The community [SummerCart64 board](https://github.com/Polprzewodnikowy/SummerCart64/blob/a1e7996d2cbece686820a5c785029c68514f17b0/hw/pcb/sc64v2.kicad_pcb#L10063-L10241) gives J_N1 a 64.50 mm tongue with a 62.50 mm leading flat and two 1 × 1 mm corner breaks. Its [two rows of pads](https://github.com/Polprzewodnikowy/SummerCart64/blob/a1e7996d2cbece686820a5c785029c68514f17b0/hw/pcb/sc64v2.kicad_pcb#L10380-L10940) have 2.50 mm pitch and 1.50 × 7 lands. Its 1.20 board thickness and those lands do not establish our stock or contact stack. We use its mating edge as evidence for a trial, pending direct measurements of the socket and several boards.

- Retain our 96 × 56 board envelope, two Ø3.00 fixing holes and eight routed nets. Keep the leading flat at board Y = 0 and straight side bearings from 1.00 to 9.50. Join them to the wings at 10.50 with four chords per proposed R1 return, giving less than 0.020 radial deviation. Reserve the 18-edge blank for the passive two-sided gauge. The reduced board, KiCad, CAM and populated display share the [32-edge keyed profile](../../../board/layout/cartridge.omg).
- The outer guide floor spans Y = 24.10 to 25.05. A 69.40 × 12.00 sleeve rises inside the [recessed mouth](../../../../../../tools/n64_cad_compile/cartridge/README.md#register-the-mouth-to-the-board) with 0.60 nominal clearance to each shell wall. Its 67.30 × 10.60 pocket surrounds a 66.80 × 10.00 jaw and seats at Y = 33.30. The 0.95 cap above it locates the card. A 65.50 × 2.10 entry narrows to 64.74 × 2.10 over a 0.38 chamfer, leaving 0.57 of straight bearing. With 7.45 inserted from the tip, the full-width wings are 3.05 above the guide. The 64.94 wide socket below has 0.93 end walls. At a lateral limit the board still clears the corresponding end wall by 0.10. The seat floor sets the insertion stop.
- The checks clip the entire inserted profile, including oblique edges, to bound lateral excursion. Any earlier parallel insertion uses a subset of that band. The straight sides must be present on both rails. The guide compiler probes the finished throat and entry taper separately. These checks assume centered parallel approach. They do not model a yawed strike, wedging or lateral self-alignment during capture.
- The two Ø2.60 collar drills at X = ±36.00 are vacant. At the CPU face the 66.80 housing leaves 1.30 to the bore edges and 0.35 to a hypothetical centered Ø4.50 head. Check the full 23.80 guide depth against the case and clamp fasteners throughout vertical travel. The nearest clamp axis is 16.00 away in Z, leaving 2.00 after subtracting 11.90 and a 2.10 washer radius. This bound excludes disassembly motion.
- For the PCB fasteners, use the [finite post check](../../../../../../tools/n64_cad_compile/cartridge/terminals.omg) with the installed screw and boss datums. Reserve the 122.40 × 23.80 guide and extracted case above Y = 24.10. Below it reserve 68.00 × 16.00 for EXT, the jaw bodies, tongue and contact feet. The rear board post at X = −44, Z = −45.50 ends at Y = 18.80. Projecting the upper guide down to the PCB incorrectly reported 4.80 mm of interference. This post clears the upper stock by 5.30 mm and the lower stock by 7.298 mm. Raising its head height to 7.30 mm gives contact and 7.50 mm gives 0.20 mm of interference. The previous 11.00 mm contact height now interferes by 3.70 mm. Run `omega build --offline --compare-tests --group CartridgePostTests::run tools/n64_cad_compile/build.omg` to replay these cases.
- On `dfa471d6` the 96.24 slot for an unrouted card left openings beside the receiver. Four samples per pixel on the empty console top found 178 motherboard samples. Re-run [`n64_inspect four-console`](../../../../../../tools/n64_mechanics/README.md) to check the seven views. The revised parts gave zero in all seven. The real dust-door seam remains open. An exposure count cannot establish dimensional fit.

## Reject an incompatible edge

The eight-blade fixture puts its first supply blade over the ground region of a plain 50-position card. See the [projected assignments](../../../../../../tools/n64_mechanics/edge/README.md). Keep the supply disconnected. The trial key is intentional and differs from the retail socket. Never insert the trial board into another console.

1. Cut the [two guide openings](../../../../../../tools/n64_cad_compile/console/cartridge_guide.omg) around X = +6.00 relative to the slot centre. Leave a 2.80 wide bridge in the 0.95 cap. The two 0.38 leads leave a 2.04 wide top at Y = 34.25. Check this section, both leads and the openings in the finished solid. The extra through opening changes Euler characteristic from −8 to −10.
2. Route a 4.40 wide notch at board X = 54.00 in the eight-contact board only. Start with two 0.60 leads, run straight to 8.10 and form the root with R1 returns and a 9.10 floor. Keep copper and mask openings clear. The orientation and X offset matter. An unmodified or reversed board strikes the bridge.
3. Clip the routed profile across the entire 2.80 web plus 0.44 on each side, covering 0.14 lateral play, proposed 0.10 positioning uncertainty and 0.20 reserve. The [first obstruction](fit.omg) is 1.401 beyond the seated insertion depth of 7.45. A plain gauge gives −7.45 with exactly the same outer rails.
4. Run the [terminal export](../../../../../../tools/n64_cad_compile/cartridge/terminals.omg). The highest vertex of the unloaded strip reaches Y = 31.850. Deduct 0.15 of depth variation and 0.225 for 0.20° skew across the full tongue. This leaves 1.026 at the routed root and stops an uncut rigid edge 2.025 above the metal. The free terminal is shared by all eight seats. This bound assumes the assembled guide, straight approach in the housing and an intact bridge. Destructive force, foreign cards with other cutouts, bending, wear and lead-in errors need physical testing.

## Seat and load

The label faces +Z. Insert along −Y at Z = −35.50 to a bare leading edge at Y = 26.80. The revised crown at Y = 30.35 provides 2.55 nominal wipe. The 3.55 crown depth lies midway between the 3.00 needed for the 2.00 stroke after the bare 1.00 tip and the 4.10 to the beam root. Use one 1.50 × 7.00 × 0.035 land on each of the eight existing axes. Gold runs from 1.00 to 8.00 above the tip. The front mask opening covers the eight lands from X = 19 to 49 and Y = 0 to 7.06 in board coordinates. The 0.94 upper band of each land laps under mask. Feed centrelines end at 7.80, giving 0.20 nominal overlap. The closest edge of a 0.45-wide supply trace is 0.515 above the opening. There is no paste on this bank. Inspect actual registration and the lead-in before insertion.

KiCad 10.0.9 writes `S3` for all eight EDGE1 pad records in IPC-D-356 because each pad specifies only its copper. The common wipe opening is a separate filled rectangle. Confirm the opening on the front mask plot, then check the finished part. Keep the rear bearing area free of copper and allow for the back mask. At minimum jaw spacing (1.330) and maximum bare core (1.220) the rails leave 0.110 total clearance. A centered tongue can use only 0.055 per face before deducting coating, bow or registration error.

The previous 1.00-wide lands gave 0.030 lateral reserve at nominal guide travel. A new 2.30 opening in each jaw web accommodates the wider finger. The 4.00 pitch leaves a 1.70 web. At nominal dimensions the blade and each land have 0.280 lateral edge reserve after guide travel.

Proposed spring strip is 0.15 thick, 0.70 wide, with an effective elastic modulus of 110 GPa. A 4.10 span ends in a 1.50 lead. A 0.65 straight precedes a 4.20 jog and a 0.35 inside heel. The clamp grips 0.45 and leaves 0.10 at each end. The longer jog keeps the bend inside the guide pocket at Y = 24.10. Each 0.80 flat bears on a 1.00 × 1.20 pad at Y = 16.835, leaving 0.15 at either side and 0.20 at either end. The pad body represents 35 µm of copper. Plating stack, fillets and solder volume remain unspecified. The terminal uses the gold contact material throughout in previews.

The [compiler](../../../../../../tools/n64_cad_compile/cartridge/README.md) produces one free stamping on the first axis. Repeat at X = −28, −24, −20, −16, −12, −8, −4 and 0. Five load states must each give one closed face-connected shell with no unresolved non-neighbor triangle pairs. Finished-metal sections check the clamp, jog below the guide, crown, width and both ends of the foot. The housing uses touching jaw and clamp sections. The [workbench](motion.omg) solves the centred tongue position from the resolved cartridge PCB and connector matrices before picking or drawing. All eight leaves use the compiler’s formed section at the current withdrawal. The two resin jaws and eight clamps stay rigid in connector coordinates.

The [packet check](../../../../../../apps/workbench/nus001/workbench/contact_test.omg) clips indexed triangle edges from each stamping against the nominal bare laminate and plated interval. It checks contact at 0, 1.95, 2.60, 3.25, 3.575 and 3.90 mm of lift, separation at 4.55 and 65 mm and reseating. At 4 mm a stamp frozen in its seated pose would leave about 0.169 mm of air. Applying the unloaded pose to a seated card would instead penetrate 0.185 mm. The check challenges both failures. Its 0.00001 mm comparison tolerance covers packed vertex precision and says nothing about fabrication accuracy.

This is quasi-static motion of the centred, parallel prototype card. It excludes friction, permanent set, contact bounce, solder, plating wear and side loading. The CAD compiler still checks off-centre and stock-thickness cases separately.

| Tested state | Ideal load per strip | Root stress |
| --- | ---: | ---: |
| Centered 1.20 card | 0.174 N | 272 MPa |
| 1.20, opposite rail at −0.07 | 0.108 N | 169 MPa |
| 1.18, opposite rail at −0.08 | 0.090 N | 140 MPa |
| At the front stop | 0.240 N | 375 MPa |

These are straight-cantilever estimates. The seven nominal sweeps sample 101 positions, every 0.05 from 0 to 5 withdrawn. At centre, the last sampled plated contact occurs at 2.75 and the last laminate load at 4.10. The compiler also integrates compliance along the actual formed profile when seated. It checks both estimates against 40 mN minimum over the first 2.00 of withdrawal and a 450 MPa stress ceiling. These are screening targets only.

## Incoming dimensions and residual risks

Use millimetres. The intervals below describe sorted dimensions for this unpowered study. Confirm each against the actual fixture, board and stamping process.

- Select **bare core 1.20 ± 0.02** and **land buildup 0.035 ± 0.005**. The 1.20 dimension on this reduced board is the support stock used by the assembly and spacers. Do not order by nominal board thickness alone. Measure finished dimensions at the support and wipe. At the opposite bearing any rear coating can reduce clearance. Inspect mask and clamp stack separately. The [independent contact gauge](../../../../../../tools/n64_mechanics/edge/gauge/README.md) instead uses a 1.11 core and 1.20 nominal finished stack.
- Measure 0.670 ± 0.005 from the centre plane to each rail. At nominal this gives 0.080 side play at the thin end and 0.060 at the thick end. Screen free gap 0.450 ± 0.010, width 0.700 ± 0.015, thickness 0.150 ± 0.005 and effective modulus 110 ± 5 GPa. The earlier 1.14 minimum core in the 1.36 slot left just 0.254 µm equivalent preload reserve. See [the old fit counterexample](../../../../../../tools/n64_mechanics/edge/socket/README.md).
- Keep tongue width between 64.48 and 64.52 at a measured throat giving at most 0.140 play per side. Allow 0.050 artwork position error, 0.020 contact station position error, 0.010 window half-width error and 0.030 total pad width error. Charge 0.040 each for fixture location and formed toe location, with another 0.040 at the heel. Assume at most 0.150 combined depth error and 0.20° in-plane skew. The skew adds up to 0.026 lateral and 0.225 depth error.
- At the selected limits the compiler gives 0.141 track margin, 0.139 jaw clearance and 0.048 side and 0.065 end margin on the foot. A 128-corner sweep over both stops and both depth extremes checks 51,712 sampled positions. Minimum load is 56.6 mN, peak stress 437.4 MPa and available wipe 2.175. The tip has 0.175 reserve before the beam root at maximum depth.
- At the same gauge limits the ideal cubic jog has a minimum inside radius of 0.513. The earlier 2.80 jog gave only 0.142. The six straight chords in the faceted model can deviate laterally from the cubic by up to 0.092 on the sampled skin. The adjacent miter can use 0.034 of the clamp inset. Allow 0.040 for clamp registration along the jog, leaving 0.026 to the bend. The screen assumes fixed tail and clamp axes. Inspect the heel and the crown radii separately.

These small computed reserves leave little room for additional error.

An unpowered fit check must still address capture, tilt, bow, coating thickness, wear, forming radii, solder volume, friction, retention and travel under load. Check strain, fatigue, permanent set, plating life, drag and temperature rise on physical samples. Consolidate the molded sections and verify tool access before ordering tooling.
