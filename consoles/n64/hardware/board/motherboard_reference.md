# Console motherboard registration

[Hardware](../README.md) · [Console assembly](../enclosure/console/README.md) · [Authored layout](nus_fabrica_pcb.omg) · [Assembly datums](../enclosure/console/nus001_datums.omg)

**The current console is designed around a custom 218 × 145 mm simulation board.** Its `NUS-CPU-04` name does not establish a donor pattern. Do not mount a donor PCB on its posts or transfer those posts onto a drilled reference board.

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

The [authored trunks](nus_fabrica_pcb.omg) originally placed 97 plated drills in solderable lands. One more annulus reached U3.6. Net checks and ordinary DRC passed because the copper shared a net. Solder could still drain down a barrel. The [pin audit](layout/packages_test.omg) retains this intermediate geometry as a negative control.

| Nominal copper under a terminal | Over a drill before fan-out | Before fan-out minimum | After fan-out |
| --- | ---: | ---: | ---: |
| IC heel tangent to toe, 0.690 × 0.400 mm | 36 of 72 | 0.205314 mm² | 0.276000 mm² |
| 5 mm electrolytic, flat contact | 6 of 10 | 1.343064 mm² | 1.413750 mm² |
| 6.3 mm electrolytic, flat contact | 10 of 10 | 1.668064 mm² | 1.738750 mm² |

[Fabrica's local escape](https://github.com/CathedralOS/Fabrica/blob/main/source/pcb/README.md#move-routing-vias-off-surface-lands) shifts those 98 routing vias. It retains 112 Ø0.300 mm drills, their 0.200 mm annular rings, all 165 pads, 131 trunk traces and three zones. The 119 extensions are 1.00–1.40 mm long. A new feeder uses 0.400 mm width by default. An arriving track supplies its own width. The minimum gap from the edge of any plated land to any rectangular pad is 0.250 mm over 18,480 checked pairs. Allow for mask expansion and registration errors in a fabrication review.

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

The [motherboard](../enclosure/console/motherboard.omg) cuts the revised drill table and the mounting holes from the substrate. The [CAM export](../manufacturing/exports.omg) keeps copper flashes and the plated Excellon program separate. Read both files together. The [copper inspection](../../../../tools/n64_mechanics/README.md#inspect-the-plotted-copper) found the same 33 connected components and 613 layer contacts at both 25 and 10 µm pitch before and after the move. Both layouts had zero opens and zero shorts. Run `MotherboardPackageTests::run` to check the independent land and lead criteria.

For independent review, write `kicad.emit_kicad_pcb_with_limits` on the output of `init_nus_cpu04_board`. Use `place_cpu04_trunks` only to reproduce the negative control. On KiCad 9.0.2, refill all three zones and save before running `kicad-cli pcb drc --all-track-errors`. Both layouts showed 76 open connections and 79 dangling via warnings before refill. Both returned zero violations and zero unconnected items after refill under the default project rules. This comparison covers the reduced model. Check project limits, current, timing, plane return paths and the full donor netlist before any powered use.

## What the available data establishes

[OpeN64](https://github.com/cy-888/OpeN64/tree/4c40512f563ce95b60cce6f2ad0be6859ca31008) is a complete two-layer reproduction intended for transfer of components from a revision 03 board. Its author reports support only for that revision. The CPU, RCP, two RDRAMs, PIF, cartridge, expansion, Joybus, power and video footprints are present. The [comparison photo](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/images/FullyAssembledComparison.jpg) shows populated boards.

These are measurements from a reproduction file. No verified CPU-04 mechanical drawing or measured donor was available. The [RWeick CPU-03 reference](supply.md) contains a schematic. The schematic cannot locate the case or the fasteners.

The dimensions below are in millimetres. Read the Gerber X coordinates directly and reverse the sign of Y to obtain KiCad drawing coordinates. The CPU-04 column uses the authored board's bottom-left coordinates. Spans are independent of translation and the Y sign.

| Feature | OpeN64 revision 03 | Authored CPU-04 |
| --- | --- | --- |
| Edge.Cuts bounds | X 58.68–217.61, Y 31.14–157.47 | X 0–218, Y 0–145 |
| Width × depth | 158.93 × 126.33 | 218 × 145 |
| Side mounting examples | Ø3.30 PTHs (62.96, 103.84) and (212.85, 103.66), X span 149.89 | Front outer Ø3.20 NPTHs (20, 6) and (198, 6), X span 178 |
| Four Joybus middle contact X values | 74.06, 101.93, 173.89, 201.76 | 45.80, 74, 144, 172.20 |
| Outer Joybus span | 127.70 | 126.40 |
| Power and reset footprint X origins | 74.80 and 200.14, span 125.34 | 27 and 191, span 164 |
| Cartridge location holes | Ø9.25 NPTHs (90.82, 46.10) and (184.88, 46.03), X span 94.06 | Ø2.60 guide holes (73, 108) and (145, 108), X span 72 |

The two mounting patterns serve different stacks. No one-to-one correspondence is implied. A single scale factor cannot reconcile these dimensions. Scaling the reference to 218 mm would turn a 127.70 mm Joybus span into 175.16 mm. The 2.50 mm cartridge and approximately 4 mm Joybus pitches independently confirm the units. The authored board is **59.07 mm wider and 18.67 mm deeper** than the reproduction. Its front mounting pair by itself spans 19.07 mm more than the entire reference width.

For a rough translation, centre on the two Ø9.25 holes at X = 137.85 and Y = 46.065. Align their midpoint with the authored cartridge slot at X = 0 and Z = −35.5. The resulting transform is X = drawing X − 137.85, Z = drawing Y − 81.565. This places the four Joybus middle contacts at X = −63.79, −35.92, 36.04, 63.91. The corresponding authored values are −63.20, −35, 35, 63.20. The largest lateral difference is 1.04 mm. The reference power and reset footprint origins now lie at X = −63.05 and 62.29, near the proposed case cap centres at −63 and 63.20. The authored PCB switches sit at ±82. The comparison does not locate switch stems or establish connector heights.

The reference's long rear edge changes Y by 0.568 mm. Its SW2 footprint has two coincident Ø1.70 plated hits at (197.12, 133.59). KiCad's project rules set hole clearance to ignore and co-located holes to warning. KiCad 10.0.9 with project rules reported zero errors and no opens. Rechecking the identical PCB without its project produced 499 clearance and nine hole clearance errors. These totals depend on the rules, fabrication process and omitted warnings. Inspect drill output independently.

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
4. Qualify electrical connectivity, connector pin maps and copper separately. The current four-layer simulation has 33 nets and only eight Game Pak sample axes.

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
