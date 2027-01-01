# Console J1 to Game Pak EDGE1

Use this eight-position prototype only for an **unpowered fit trial**. It exercises the routed [CPU board](../../../board/nus_fabrica_pcb.omg) and [cartridge](../../../board/layout/cartridge.omg). The [controller accessory socket](../../controller/socket/README.md) has separate datums and terminals.

| Task | Source |
| --- | --- |
| Locate the toe, crown and guides or change the proposed spring | [fit.omg](fit.omg) |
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

- Retain our 96 × 56 board envelope, two Ø3.00 fixing holes and eight routed nets. Keep the leading flat at board Y = 0 and straight side bearings from 1.00 to 9.50. Join them to the wings at 10.50 with four chords per proposed R1 return, giving less than 0.020 radial deviation. Use this same [18-edge path](../../../board/layout/cartridge.omg) for the populated board, KiCad gauge and CAM.
- The outer guide floor spans Y = 27.80 to 28.75. A 69.40 × 12.00 sleeve rises inside the [recessed mouth](../../../../../../tools/n64_cad_compile/cartridge/README.md#register-the-mouth-to-the-board) with 0.60 nominal clearance to each shell wall. Its 67.30 × 10.60 pocket surrounds a 66.80 × 10.00 jaw and seats at Y = 37.00. The 0.95 cap above it locates the card. A 65.50 × 2.10 entry narrows to 64.74 × 2.10 over a 0.38 chamfer, leaving 0.57 of straight bearing. With 7.45 inserted from the tip, the full-width wings are 3.05 above the guide. The 64.94 wide socket below has 0.93 end walls. At a lateral limit the board still clears the corresponding end wall by 0.10. The seat floor sets the insertion stop.
- The checks clip the entire inserted profile, including oblique edges, to bound lateral excursion. Any earlier parallel insertion uses a subset of that band. The straight sides must be present on both rails. The guide compiler probes the finished throat and entry taper separately. These checks assume centered parallel approach. They do not model a yawed strike, wedging or lateral self-alignment during capture.
- The two Ø2.60 collar drills at X = ±36.00 are vacant. At the CPU face the 66.80 housing leaves 1.30 to the bore edges and 0.35 to a hypothetical centered Ø4.50 head. Keep the 23.80 guide depth clear of the installed case, board and clamp fasteners throughout vertical travel. The nearest clamp axis is 16.00 away in Z, leaving 2.00 after subtracting 11.90 and a 2.10 washer radius. This bound excludes disassembly motion.
- On `dfa471d6` the 96.24 slot for an unrouted card left openings beside the receiver. Four samples per pixel on the empty console top found 178 motherboard samples. Re-run [`n64_inspect four-console`](../../../../../../tools/n64_mechanics/README.md) to check the seven views. The revised parts gave zero in all seven. The real dust-door seam remains open. An exposure count cannot establish dimensional fit.

## Seat and load

All lengths are millimetres. The shell faces +Z. Insert along −Y at Z = −35.50, with one 1.00 × 4.00 × 0.035 land per pad on the label side. The bare leading edge seats at Y = 30.50. Gold starts 1.00 from the edge. The ideal contact line at Y = 33.50 sweeps 2.00 along each track. The 0.70 strip width and 2.00 wipe describe the swept track. Contact pressure and patch size remain unknown.

Proposed spring strip is 0.15 thick, 0.70 wide, with an effective elastic modulus of 110 GPa. A 4.10 span ends in a 1.50 lead. The 0.55 clamp precedes a jog and a 0.35 inside heel. Each 0.80 flat bears on a 1.00 × 1.20 pad at Y = 16.835, leaving 0.15 at either side and 0.20 at either end. The pad body represents 35 µm of copper. Plating stack, fillets and solder volume remain unspecified. The terminal uses the gold contact material throughout in previews.

The [compiler](../../../../../../tools/n64_cad_compile/cartridge/README.md) produces one free stamping on the first axis. Repeat at X = −28, −24, −20, −16, −12, −8, −4 and 0. Five load states must each give one closed face-connected shell with no unresolved non-neighbor triangle pairs. Finished-metal sections check the clamp, jog below the guide, crown, width and both ends of the foot. The housing uses touching jaw and clamp sections. The workbench stores centered seated deflection for rigid part motion. The compiler solves insertion independently.

| Tested state | Ideal load per strip | Root stress |
| --- | ---: | ---: |
| Centered 1.20 card | 0.174 N | 272 MPa |
| 1.20, opposite rail at −0.08 | 0.099 N | 155 MPa |
| 1.14, opposite rail at −0.11 | 0.042 N | 66 MPa |
| At the front stop | 0.250 N | 390 MPa |

The seven sweeps each sample 101 positions, every 0.05 from 0 to 5 withdrawn. At center, the last sampled plated contact is 2.20 and the last laminate load is 3.55. The defined 40 mN minimum for the 2 mm working wipe and 450 MPa stress ceiling are design screens. Measure force, insertion drag, fatigue, temperature rise, plating life, wear, retention and permanent set on real material before selecting a temper or releasing a die.

## Incoming dimensions and residual risks

- Sort **unplated core thickness from 1.14 to 1.26** for this trial. The 1.36 slot bears on unplated margins, giving ±0.11 at the thin end and ±0.05 at the thick end. A 1.20 board ordered at ±10% falls outside the tested range. At 1.14 the weakest estimated contact has little force reserve. Unequal loading can bias a single bank toward its rear stop.
- Target **finished tongue width 64.50** and trial 64.48 to 64.52 only after measuring the actual throat. Nominal ±0.12 play leaves 0.030 track edge reserve. At tongue width 64.48 and throat 64.76 this falls to 0.010 before placement, forming or artwork error. Require half the measured lateral clearance plus combined registration error below 0.150 for full track coverage. Reject or selectively fit outliers. This is a demanding trial specification.
- The former 97.00 straight keyway and 1.60 jaw allowed excess displacement. A shift of −0.20 can fully unload the proposed contact. The new gauge rejects that state. The physical checks assume parallel insertion, nominal guide position, straight rails and a centered board in the cartridge. Verify bow, twist, taper capture, pin play, jaw retention and interference under combined tolerances separately. Consolidate the molded sections and verify tool access before ordering injection tooling.
