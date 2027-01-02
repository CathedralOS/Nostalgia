# Console motherboard registration

[Hardware](../README.md) · [Console assembly](../enclosure/console/README.md) · [Authored layout](nus_fabrica_pcb.omg) · [Rear drill map](#rear-connector-drills) · [Pin assignments](supply.md#rear-contact-assignments) · [Assembly datums](../enclosure/console/nus001_datums.omg)

**The current console is designed around a custom 218 × 137 mm simulation board.** Its `NUS-CPU-04` name does not establish a donor pattern. Do not mount a donor PCB on its posts or transfer those posts onto a drilled reference board.

## Simulation packages

[Package drawings](layout/packages.omg) supply a body and a pin-ordered exit from the package wall. [Placement and nets](nus_fabrica_pcb.omg) produce the actual pad rectangles. The [assembly](../enclosure/console/motherboard.omg) bends one constant-thickness strip per exit and checks the contact against those rectangles. An unregistered pin, duplicated terminal or failed seat invalidates the scene. The 3D face texture excludes the copper already drawn as physical lands. The CAM files retain it.

| Sites | Modeled terminals per package |
| --- | --- |
| U1 CPU and U2 RCP | 6 and 16 |
| U3 and U4 memory | 6 each |
| U5 interface, U6 video and U7 audio | 10, 6 and 4 |
| U8 clock and U9 amplifier | 5 and 4 |
| U10 through U12 | 3 each |

These are proposed reduced packages. No stocked part, CPU transplant or replacement assembly is qualified by these terminal counts. In particular, the three-tab regulator drawings cannot select a TO-220 device. Preserve that distinction in exported inventories.

Measure from the substrate. The epoxy starts at 0.15 mm and retains the existing top height so the thermal interfaces keep their design seats. A 0.12 mm strip, 0.40 mm wide, leaves at 0.75 mm and bends around 0.12 mm inside radii. Its contact runs from 0.86 to 1.55 mm beyond the body, on 0.035 mm of copper. The [package tests](layout/packages_test.omg) require 0.26 mm heel, 0.25 mm toe and at least 0.20 mm side margin on all 72 contacts. Moving any land out by 0.261 mm must break that fit. These are CAD margins before tolerances and solder. Run `MotherboardPackageTests::run` through the [hardware build](../build.omg). The workbench view check also measures component separation from the substrate.

### Via-bearing surfaces

Before fan-out, 89 routing drills in the [authored trunks](nus_fabrica_pcb.omg) overlap solderable lands. One further annulus reaches a land. Net checks and ordinary DRC passed because the copper shared a net. Solder could still drain down a barrel. The [pin audit](layout/packages_test.omg) retains this intermediate geometry as a negative control.

| Nominal copper under a terminal | Over a drill before fan-out | Before fan-out minimum | After fan-out |
| --- | ---: | ---: | ---: |
| IC heel tangent to toe, 0.690 × 0.400 mm | 36 of 72 | 0.205314 mm² | 0.276000 mm² |
| 5 mm electrolytic, flat contact | 6 of 10 | 1.343064 mm² | 1.413750 mm² |
| 6.3 mm electrolytic, flat contact | 10 of 10 | 1.668064 mm² | 1.738750 mm² |

[Fabrica's local escape](https://github.com/CathedralOS/Fabrica/blob/main/source/pcb/README.md#move-routing-vias-off-surface-lands) moves those 90 routing vias. The layout retains 104 routing drills of Ø0.300 mm with 0.200 mm annular rings, 24 fixed connector drills, 154 rectangular pads, 137 trunk traces and three zones. Adding 107 extensions of 1.00–1.40 mm gives 244 traces. A new feeder uses 0.400 mm width by default. An arriving track supplies its own width. The final survey requires a copper gap of at least 0.250 mm between every plated land and every rectangular pad, including same-net pairs. It checks 154 × 128 = 19,712 pairs. Allow for mask expansion and registration errors in a fabrication review.

The original pin schedule follows. The assembled board has zero via hits on those feet. The [electrolytic lands](#ce1ce10-seated-aluminium-cans) cover the proposed heel and toe extents. Nominal support alone does not qualify those packages or the solder process.

| Device | Pins over vias in the negative control |
| --- | --- |
| U1 | 5, 6 |
| U2 | 8, 9, 14–16 |
| U3, U4 | 4, 5 each |
| U5 | 1–3, 5, 6 |
| U6 | 2–6 |
| U7 | 1, 4 |
| U8 | 1, 4, 5 |
| U9 | 2–4 |
| U10 | 1–3 |
| U11 | 1, 2 |
| U12 | 1, 3 |

The [motherboard](../enclosure/console/motherboard.omg) cuts the plated paths and mounting holes from the substrate. Keep the negative control `place_cpu04_trunks` out of manufacturing output. Run `MotherboardPackageTests::run` for independent land and lead criteria, and [read the exported copper and drills](#copper-and-drill-readback) separately.

## What the available data establishes

[OpeN64](https://github.com/cy-888/OpeN64/tree/4c40512f563ce95b60cce6f2ad0be6859ca31008) is a complete two-layer reproduction intended for transfer of components from a revision 03 board. Its author reports support only for that revision. The CPU, RCP, two RDRAMs, PIF, cartridge, expansion, Joybus, power and video footprints are present. The [comparison photo](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/images/FullyAssembledComparison.jpg) shows populated boards.

These are measurements from a reproduction file. No verified CPU-04 mechanical drawing or measured donor was available. The [RWeick CPU-03 reference](supply.md) contains a schematic. The schematic cannot locate the case or the fasteners.

The dimensions below are in millimetres. Read the Gerber X coordinates directly and reverse the sign of Y to obtain KiCad drawing coordinates. The CPU-04 column uses the authored board's bottom-left coordinates. Spans are independent of translation and the Y sign.

| Feature | OpeN64 revision 03 | Authored CPU-04 |
| --- | --- | --- |
| Edge.Cuts bounds | X 58.68–217.61, Y 31.14–157.47 | X 0–218, Y 0–137 |
| Width × depth | 158.93 × 126.33 | 218 × 137 |
| Side mounting examples | Ø3.30 PTHs (62.96, 103.84) and (212.85, 103.66), X span 149.89 | Front outer Ø3.20 NPTHs (20, 6) and (198, 6), X span 178 |
| Four Joybus middle contact X values | 74.06, 101.93, 173.89, 201.76 | 45, 73, 145, 173 |
| Outer Joybus span | 127.70 | 128.00 |
| Power and reset footprint X origins | 74.80 and 200.14, span 125.34 | 27 and 191, span 164 |
| Cartridge location holes | Ø9.25 NPTHs (90.82, 46.10) and (184.88, 46.03), X span 94.06 | Ø2.60 guide holes (73, 108) and (145, 108), X span 72 |

The two mounting patterns serve different stacks. No one-to-one correspondence is implied. A single scale factor cannot reconcile these dimensions. Scaling the reference to 218 mm would turn a 127.70 mm Joybus span into 175.16 mm. The 2.50 mm cartridge and approximately 4 mm Joybus pitches independently confirm the units. The authored board is **59.07 mm wider and 18.67 mm deeper** than the reproduction. Its front mounting pair by itself spans 19.07 mm more than the entire reference width.

For a rough translation, centre on the two Ø9.25 holes at X = 137.85 and Y = 46.065. Align their midpoint with the authored cartridge slot at X = 0 and Z = −35.5. The resulting transform is X = drawing X − 137.85, Z = drawing Y − 81.565. This places the four Joybus middle contacts at X = −63.79, −35.92, 36.04, 63.91. The authored values are −64, −36, 36, 64. The largest lateral difference fell from 1.04 to 0.21 mm. The reference power and reset footprint origins now lie at X = −63.05 and 62.29, near the proposed case cap centres at −63.45 and 63.60. The authored PCB switches sit at ±82. The comparison does not locate switch stems or establish connector heights.

The reference's long rear edge changes Y by 0.568 mm. Its SW2 footprint has two coincident Ø1.70 plated hits at (197.12, 133.59). KiCad's project rules set hole clearance to ignore and co-located holes to warning. KiCad 10.0.9 with project rules reported zero errors and no opens. Rechecking the identical PCB without its project produced 499 clearance and nine hole clearance errors. These totals depend on the rules, fabrication process and omitted warnings. Inspect drill output independently.

## Check the four Joybus footprints

Select the twelve Ø2.00 plated drills between drawing Y = 150 and 153 in the [reference drill export](#reproduce-the-measurements). Keep the four groups of three in increasing X order. The following compares them with the [formed leads](../enclosure/peripherals/joybus_board.omg) and our top copper. The socket axes use the middle lands in X. Yaw affects the socket noses.

| Port | Reference drill X (mm) | Trial board X (mm) | Trial minus registered X (mm) |
|---|---|---|---|
| P1 | 70.08, 74.06, 77.96 | 41, 45, 49 | −0.23, −0.21, −0.11 |
| P2 | 97.89, 101.93, 105.86 | 69, 73, 77 | −0.04, −0.08, −0.01 |
| P3 | 169.95, 173.89, 177.91 | 141, 145, 149 | −0.10, −0.04, −0.06 |
| P4 | 197.81, 201.76, 205.77 | 169, 173, 177 | +0.04, +0.09, +0.08 |

The [package tests](layout/packages_test.omg) compare all twelve trial land centres to the registered X positions within 0.25 mm. This regression limit rejects all twelve earlier positions, with errors up to 1.10 mm. The trial lands are at board Y = 19.20 or case Z = 53.30, **16.045–17.555 mm farther back** than the reference drills. Our feet use surface pads. The donor uses through holes. Neither positional agreement in X nor an electrical continuity check qualifies a replacement.

Run `MotherboardPackageTests::run` to check the emitted 1.00 × 1.20 top copper, 1.15 × 1.35 mask openings and 1.00 × 1.20 paste apertures. The [simulation ZIP](../manufacturing/exports.omg) omits paste. Export KiCad IPC-D-356 separately and find J_P1 through J_P4. Pin order is VDD33, the matching JOYBUS_P1 through JOYBUS_P4 signal, then GND. The centres decode to the table above, allowing 0.00127 mm rounding from 0.1 mil units. A nominal 0.64 × 0.70 foot leaves 0.18 lateral and 0.25 end margin at each land. Confirm copper thickness, solder allowance and full lead formation separately. Keep the copper-free fit gauge separate from these simulated nets.

### Check the seated foil

[Board stock](../enclosure/console/nus001_datums.omg) spans Y = 15.20–16.80 mm. CPU-04 uses a nominal 35 µm of top copper beyond the laminate. The two [moulded supports](../../../../tools/n64_cad_compile/joybus/inspection.omg) per socket bear on the 16.80 mm surface. Each [formed terminal](../enclosure/peripherals/joybus_board.omg) meets the 16.835 mm exposed land at its own patch of 0.448 mm². Raising the foot shortens the rise under the bend. The socket axis, turned tip, overlap and pad centres stay fixed.

The [connector lands](../enclosure/console/contact_lands.omg) follow the actual board rectangles and refuse any intersecting drill. They stay with the PCB. The [face atlas](layout/controller/laminate.omg) excludes these surfaces. Use the [loaded assembly check](../../../../tools/n64_mechanics/view/contact_stack.omg) to verify both sides of the laminate, lands and 0.30 mm feet at the centre and near the four corners of every contact. The 0.002 mm readback limit covers numeric mesh conversion only.

The Gerbers specify artwork in the board plane. The KiCad drawing declares 1.600 mm general thickness without a copper stack drawing. Confirm whether a fabricator quotes core or finished thickness, then measure the pressed laminate, finished copper and mask under the supports. ENIG finish thickness, solder height, stencil thickness, lead springback and housing warpage remain unqualified. Measure the formed feet and run a soldering trial before releasing a drawing. A printed plastic fit sample cannot validate this metal stack.

The same CPU-04 foil assumption feeds the ICs, cans and J1. The rear contacts use plated holes. The board display still places the D1 and R31 end strips on bare stock, 0.035 mm below their nominal copper seat. Recheck the light pipe and optical gap when those parts receive raised lands. Switches, expansion housing and remaining passive envelopes alone cannot establish solder joints.

## Rear connector drills

[OpeN64’s placed P4 and P7 footprints](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/OpeN64/OpeN64.kicad_pcb) supply the drill coordinates. The [station table](layout/rear_terminals.omg) assigns one local pin per physical plated opening. The [supply comparison](supply.md#rear-contact-assignments) distinguishes the six and twelve electrical terminals from additional ground anchors. Use the placed pads and the [metric drill export](#reproduce-the-measurements). An IPC diameter alone loses the slot length.

The registration fixes translation using P6 alone, before reading the rear parts. Average its Ø9.25 NPTH centres (90.820, 46.100) and (184.880, 46.030) in KiCad drawing coordinates. Assign their midpoint (137.850, 46.065) to authored board (109, 108). Keep the source axes, ignoring the 0.070 mm difference between the two Y readings. For drawing coordinates `(u, v)` in mm the conversion is

```text
board  x = u − 28.850     y = 154.065 − v
case   X = x − 109        Z = 72.500 − y
```

KiCad's absolute metric Excellon export prints the source Y as −v. For example, P4.2 at `X67.02Y-42.21` becomes (38.170, 111.855). The rear centres below use the extrema of each contact bank, excluding the extra mounting lands. They differ from the footprint origins P4 (67.74, 45.96) and P7 (203.39, 44.94). The local row order follows increasing board X with components facing up and the rear at positive board Y.

| Site | Local pin order | Board X, mm | Board Y, mm | Drill, mm |
| --- | --- | --- | ---: | --- |
| J_PWR front | 1, 2, 3 | 33.970, 38.170, 42.350 | 111.855 | Ø1.550 |
| J_PWR rear | 4, 5, 6 | same | 114.915 | Ø1.550 |
| J_PWR grounds | 7, 8 | 33.170, 43.150 | 119.805, 119.855 | Ø2.300 |
| J_PWR ground | 9 | 50.570 | 118.845 | Ø3.500 |
| J_PWR ground | 10 | 57.080 | 117.845 | 5.250 × 4.250 slot |
| J_AV front | 1, 3, 5, 7, 9, 11 | 168.290, 170.780, 173.250, 175.780, 178.250, 180.730 | 112.045 | Ø1.175 |
| J_AV rear | 2, 4, 6, 8, 10, 12 | same | 114.545 | Ø1.175 |
| J_AV grounds | 13, 14 | 165.600, 183.510 | 117.995 | Ø4.100 |

J_PWR centres on (38.160, 113.385), giving X −70.840 and Z −40.885 in the case. Its centre column is 0.010 mm to the right. J_AV centres on (174.510, 113.295), giving X 65.510 and Z −40.795. The unequal column pitches survive registration. No common scale change or rounding to a regular grid was applied.

The [housings and plug tests](../../../../tools/n64_cad_compile/console/rear/README.md) project the tails to different mating planes. The custom rear edge steps to board Y 125 across X 0–145 and Y 137 across X 145–218. Trimming the former 6 × 8 mm tab leaves the drill and connector datums fixed. The three rear Ø3.2 supports sit at (65, 118), (109, 122) and (199, 132). Check the tray, board and web together. A centred drill pattern cannot determine the connector height, shoulder, key, blade protrusion or solder allowance. Verify these dimensions against a specific physical sample.

## Copper and drill readback

Generate the simulation board with `init_nus_cpu04_board`. Obtain the PCB and ZIP using [the manufacturing exports](../manufacturing/exports.omg) `export_nus_cpu04_kicad_pcb` and `export_nus_cpu04_gerber_zip`. Reopen the latter's four copper layers and both drill programs. For comparison with KiCad use the following in a fresh directory containing the emitted `board.kicad_pcb`.

```sh
kicad-cli pcb export drill --format excellon --excellon-separate-th --excellon-units mm --excellon-zeros-format decimal -o ./ board.kicad_pcb
kicad-cli pcb drc --refill-zones --all-track-errors --severity-error -o board.drc board.kicad_pcb
```

- The direct `pth-drill.drl` uses board coordinates. Add 137 mm to the signed Y in KiCad’s `board-PTH.drl`. Match by tool diameter and endpoints in integer µm, independent of drill order. All 128 plated operations match, including 24 unique matches to the registered P4 and P7 source drills. For J_PWR.10 the Ø4.25 tool travels from X 56.580 to 57.580 at Y 117.845 in a G85 cycle. The separate `npth-drill.drl` has six Ø3.20 and eight Ø2.60 holes.
- The authored annular allowance is 0.350 mm. Compare dark Gerber flashes at each of the 24 centres on each layer. Expect twelve Ø1.875, two Ø4.800, six Ø2.250, two Ø3.000, one Ø4.200 and one 5.950 × 4.950 rectangular land. The ground plane clears the 13 non-ground sites, and the split power plane clears all 24 sites before the land flashes. The source used Ø1.660 on P7 contacts, Ø2.500 on P4 contacts, Ø5.000 on its large round ground and 6.300 × 5.100 on the slot. Check the changed annuli and mask clearances before ordering.
- [`n64_inspect copper`](../../../../tools/n64_mechanics/README.md#inspect-the-plotted-copper) reopens the emitted artwork independently of nominal net checks. The CPU board reports 39 connected components and 666 layer contacts at both 25 and 10 µm sampling, with no splits, shorts or floating islands. Count one contact per surface pad and four per plated path. Six components are deliberately isolated A/V terminals. The model assumes conductive barrels. A grid can miss smaller defects.
- The separate [substrate check](../../../../tools/n64_mechanics/substrate.omg) reopens the actual assembly mesh. It resolved 14 mounting bores and all 128 plated paths with material at the former U1.6 and CE1.1 via positions. Check the overflow flag before using the counts.
- KiCad 10.0.9 with refilled zones reported zero errors and zero unconnected pads on the emitted board under default rules. This error-only run omits warnings. The generated footprint courtyards describe placement envelopes. In particular the rear contact anchors extend past them. Test actual housing clearance, isolation, current and return paths independently.

## Rigid package fit on the reproduction

Use the CPU board IPC file produced by the [KiCad 10 reference procedure](../../../../tools/n64_mechanics/edge/README.md). From the inspection directory run `../inspect/n64_inspect packages p6.d356`. The [reader](../../../../tools/n64_mechanics/edge/sources.omg) pulls the pad records for CPU-03 U10 and U9 from the complete file and asks [Fabrica](https://github.com/CathedralOS/Fabrica/blob/a2761925/source/pcb/footprints/placement.omg) to cover every rectangular test foot with one translation per package. Numbering starts at the bottom of the right row. Positions are in IPC coordinates.

For this experiment choose 0.300 × 0.900 mm rectangular feet centred 15.650 mm out from the body axis. Try 0.800 mm pitch for the 120-pin CPU and 0.650 mm for the 160-pin RCP. The dimensions are proposed gauges. Neither a manufacturer's lead drawing nor a permitted solder overhang has been established.

| Reference | Terminals | Best centre X, Y in mm | X, Y edge reserve in µm | Limiting Y pins |
| --- | --- | --- | --- | --- |
| U10 CPU | 120 | 94.577, −93.410 | −2.5, −59.5 | 1 and 61 |
| U9 RCP | 160 | 137.230, −84.690 | +10.5, −79.5 | 1 and 81 |

The command exits with failure for this proposal. The X shortfall for U10 is close to IPC quantization. Both Y shortfalls are much larger. Even at the best centre a foot extends beyond its copper rectangle. The test says nothing about the reliability of existing soldered consoles. Check actual lead tolerances, toe and side fillets, board revisions, mask and rotation before adopting a layout. Do not move individual leads to satisfy the check.

### Compare community package drawings

Keep the same IPC input and run the same `packages` command. [Package study](../../../../tools/n64_mechanics/donor/packages.omg) also compares a second projection for each part. Both must be fully contained. IPC gives pad bounding boxes. The actual rounded corners can only reduce coverage.

The [nterry board](https://github.com/nterry/n64-kicad/blob/f05435e5e2294b18e32f63cd06fbe7de2d3bc6a5/NUS-03-04/n64.kicad_pcb) associates CPU-NUS with PQFP120 and RCP-NUS with KiCad PQFP160. Both have nominal 28 × 28 mm bodies. These are community substitutions. The OpeN64 footprints have blank datasheet fields. Neither drawing measures an original chip. Do not adopt heights, thermal contact planes, copper positions or tolerances from these models.

| Package | Lower surface in source STEP, mm | Conservative projected width × length, mm | Projected radius, mm | X, Y reserve, µm |
| --- | --- | --- | --- | --- |
| U10 | 15.411340–15.986927 radially, 0.050357 heel rise | 0.350 × 0.576 | 15.699 | −27.5, −84.5 |
| U9 | 14.488163–15.625000 radially, nominally flat | 0.260 × 1.138 | 15.057 | −432, −347 |

Recheck the `CARTESIAN_POINT` records in these local references. Units are mm. Round the footprint outwards to micrometres. The integer grid requires one additional micrometre at the toe for an odd projected length. The U10 foot is inclined. A covered projection would still need a solder and coplanarity analysis.

* [U10 STEP](https://github.com/nterry/n64-kicad/blob/f05435e5e2294b18e32f63cd06fbe7de2d3bc6a5/NUS-03-04/pqfp120_p0-8_l28_w28.stp), SHA-256 `b1fc01b367fc89b15daf542fbb92c87e890eff6c0be89337a1f5ea4a4ae0840d`. Use X for radius, Y for height and Z across the lead. Points 21859 and 21852 give the underside, 22007 and 22014 its opposite edge. Across the lead the coordinates run from 11.425 to 11.775.
* [KiCad PQFP160 STEP](https://gitlab.com/kicad/libraries/kicad-packages3D/-/blob/6a893991ceb58ce235c7aa67308c4364cec0ac7b/Package_QFP.3dshapes/PQFP-160_28x28mm_P0.65mm.step), SHA-256 `fd4c6316024c982298de124fc0983ff573d5c8b7292b2381955006a86031c878`. The nterry design names the corresponding WRL. This alternative STEP has points 8808 and 8815 on one underside edge and 8875 and 8882 on the other. Use Y for radius and Z for height. Across the lead X runs from 12.545 to 12.805.

The measured lands are asymmetric. Least-squares pitch in each row, using the same pin order, gives these values in µm. This diagnostic leaves the nominal pitch, row positions and full-coverage checks unchanged.

| Part | Right | Top | Left | Bottom | Largest in-row residual | Mean X, Y row radii |
| --- | --- | --- | --- | --- | --- | --- |
| U10 | 795.424 | 799.141 | 795.943 | 798.976 | 30.542 on 91 | 15637.483, 15665.000 |
| U9 | 646.867 | 650.020 | 646.334 | 650.020 | 17.179 on 85 | 15720.000, 15635.000 |

The [RCP breakout flex](https://github.com/programmerta/rcp-n64-flex/blob/d09270c349f324cd0cc4bfb1c4b0770823669cd7/RCP-FLEX.kicad_pcb) spans 9.10 mm from pin 26 to 40 and 11.05 mm from 41 to 58. These independently support a 0.650 mm pitch. The flex taps cannot establish the heel position. The 0.432 mm X miss in the alternative U9 projection comes from the inboard heel relative to the reproduction's copper. Check both edges of an original lead before selecting any package.

### Separate unpowered coupon

[Generate the unpowered probe cards and review the clearance failures](../../../../tools/n64_mechanics/donor/README.md). Start from a square, nominal 28 mm case. The proposed rectangular lands enclose both plan projections at one common centre with 0.100 mm allowance per edge. These are design choices for an unpowered gauge. Measure the first article, mask registration and actual package spread before considering any electrical use.

| Position | Pitch | Pad width × length | Centre radius | Inter-pad gap |
| --- | --- | --- | --- | --- |
| CPU test | 0.800 | 0.550 × 1.100 | 15.650 | 0.250 |
| RCP test | 0.650 | 0.500 × 1.812 | 15.294 | 0.150 |

All dimensions are mm. The RCP gap reaches the proposed minimum exactly. Avoid adding bleed or replacing the pads by rounded apertures without rerunning fit and process checks. These lands are independent of the reproduction files and the simulation board.

## Next fit experiment

1. Choose one console revision and capture its board marking. Measure both cartridge mounting holes, P1 guides, all four Joybus centres, the SW1 and SW2 operating axes, connector setbacks and shield contacts on that unit. Include hole diameters, plating, board thickness and standoff heights.
2. Register the PCB using the cartridge pair and check rotation and residuals at the front row. Keep transforms rigid. Reject a drawing with large residuals instead of scaling the board to the shell.
3. Produce an unpowered profile and hole gauge for that revision. Rebuild the support posts, insulators, both shields and switch links from verified coordinates. Recheck the rear jacks, front sockets, guide/chute and cable exits throughout assembly. Keep the custom board and its posts as a separate configuration.
4. Qualify electrical connectivity, connector pin maps and copper separately. The current four-layer simulation has 39 nets, including six isolated A/V sites, and only eight Game Pak sample axes.

## Reproduce the measurements

Use a clean build directory and KiCad 10.0.9. The source is under [CERN-OHL-P-2.0](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/LICENSE). No source artwork is bundled.

```sh
git clone https://github.com/cy-888/OpeN64.git build/console-board-review
cd build/console-board-review
git switch --detach 4c40512f563ce95b60cce6f2ad0be6859ca31008
cd OpeN64
echo 'f6c5cfc579e8a79f43024343515cae1c2e47bb89af84eaf633ce31bb5f0331c4  OpeN64.kicad_pcb' | sha256sum -c -
pcb=OpeN64.kicad_pcb
kicad-cli pcb export gerbers --layers Edge.Cuts --no-protel-ext -o ./ "$pcb"
kicad-cli pcb export drill --format excellon --excellon-separate-th --excellon-units mm --excellon-zeros-format decimal -o ./ "$pcb"
kicad-cli pcb export pos --format csv --units mm --output pcb.csv "$pcb"
kicad-cli pcb drc --refill-zones --all-track-errors --severity-error -o project.drc "$pcb"
grep 'X197.12Y-133.59' OpeN64-PTH.drl
cp "$pcb" donor_default.kicad_pcb
kicad-cli pcb drc --refill-zones --all-track-errors --severity-error -o default.drc donor_default.kicad_pcb
```

## CE1–CE10 seated aluminium cans

The [simulation layout](layout/passives.omg) keeps the existing case centres and electrical nets. Pin 1 faces positive board Y. CE1–8 serve V12_AV and CE9–10 serve VDD33. The marked cathode faces ground. The earlier 1.20 × 1.20 mm lands at ±2.00 mm left only 0.780 mm² under a 0.65 mm wide tab, even after moving the vias. The old placement remains a negative control. Both continuity and ordinary DRC passed with that shortfall.

| Design group | Case Ø × H | Carrier | Heel–toe radii | Land length × width on pitch | Nominal heel / toe margin |
| --- | --- | --- | --- | --- | --- |
| CE3–6, CE8, 33 µF | 5 × 5.4 | 5.30 square | 0.75–3.25 | 3.0 × 1.6 on 4.4 | 0.05 / 0.45 |
| CE1–2, CE7, CE9–10, 100 µF | 6.3 × 7.7 | 6.60 square | 0.90–3.90 | 3.6 × 1.6 on 5.3 | 0.05 / 0.55 |

The large reference pattern at 3.5 mm on 5.4 mm pitch starts 0.95 mm from centre and misses 0.05 mm of the proposed heel. Extend its inner edge by 0.10 mm while keeping the 4.45 mm outer reach. The small drawing already covers its heel. Both rectangular patterns leave 0.475 mm per side of the terminal. The KiCad courtyard uses the bounding box of each reference polygon, 5.8 × 7.9 and 7.1 × 9.4 mm respectively. Each allows 0.25 mm beyond the carrier and the copper toes. The [assembly](../enclosure/console/motherboard.omg) keeps the original case dimensions and emits the actual board lands beneath the tabs.

The [package tests](layout/packages_test.omg) reopen top copper, mask and paste Gerbers and require the twenty land rectangles at their actual board positions. Paste uses the copper dimensions and the mask opening expands by 0.075 mm per edge. The [via escape](#via-bearing-surfaces) moves the plated barrels independently of the terminal centres. CE2 through CE4 share two front-side traces, tapped 2.00 mm either side of the common case row. Individual taps start on the actual pad centres. KiCad 10.0.9 DRC with refilled zones, all track errors and default settings reports zero errors and zero unconnected pads on this simulation layout.

The 0.05 mm heel reserve is nominal. Relative placement, terminal forming and etch variation can exhaust it. Qualify these dimensions, corner form, polarity, paste volume, mask registration and solder fillets with the chosen supplier and assembler. This is an unpowered geometry and interconnect study.

All dimensions are millimetres. The two Nichicon case families come from KiCad's [5 × 5.4](https://github.com/KiCad/kicad-footprints/blob/7ebfa6b23cc292a56f751b7b5f4a0e12eeef69dd/Capacitor_SMD.pretty/CP_Elec_5x5.4.kicad_mod) and [6.3 × 7.7](https://github.com/KiCad/kicad-footprints/blob/7ebfa6b23cc292a56f751b7b5f4a0e12eeef69dd/Capacitor_SMD.pretty/CP_Elec_6.3x7.7.kicad_mod) roundrect footprints with R0.25 corners. [Small STEP](https://github.com/KiCad/kicad-packages3D/blob/b8b3cfdfad88ba66f21002b3de51dc6f7d55ba5a/Capacitor_SMD.3dshapes/CP_Elec_5x5.4.step) and [large STEP](https://github.com/KiCad/kicad-packages3D/blob/b8b3cfdfad88ba66f21002b3de51dc6f7d55ba5a/Capacitor_SMD.3dshapes/CP_Elec_6.3x7.7.step) are © 2018 KiCad StepUp, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) with its electronic-design exception. Only measurements enter the new section model.

- In both files compare vertices 22, 24, 66 and 639 for the heel roll and bead. The bead centres lie 1.800 and 2.248 above the seating plane. Vertex 1238 fixes the lid and polarity chord. Vertices 283, 293, 412 and 422 bound the shaped carrier.
- Vertices 720, 815, 955, 1090, 1112 and 1122 and surfaces 1077 and 1159 bound the terminals. The measured inner end is the half-round centre minus R0.325. The mesh uses a rectangular heel envelope. Bearing excludes the entire half-round.
- Add 0.035 copper to the STEP heights for the board-relative stack. The 7.5 and 10.5 placement heights are retained limits. The [assembly test](layout/packages_test.omg) checks the proposed courtyards against the other top-side footprint rectangles. Verify the shielding and case clearances independently. The display simplifies small carrier corner radii and omits the 0.2/0.5 high corner ears above the flat 0.65 carrier seat.

As a cross-check, [OpeN64 C28](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/OpeN64.kicad_pcb#L1230) specifies 33 µF / 25 V with another case and 1.75 × 3.25 pads on 5.09 pitch. This comparison does not establish interchangeability. Choose orderable parts for ripple, temperature, life and rail derating, then revise and reroute lands using the selected manufacturer drawings. Repeat copper, mask, stencil, height and seating checks before release.
