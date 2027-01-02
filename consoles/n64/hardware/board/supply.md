# Console supply contacts

[Hardware map](../README.md) · [Board construction](nus_fabrica_pcb.omg) · [Pin and path checks](supply.omg) · [Tests](../../../../tools/n64_mechanics/supply_tests.omg)

**Simulation only. Keep this PCB unpowered.** The modeled CPU-04 board is a partial integration design. The two CPU-03 references below support comparisons of drill positions, terminal assignments, switch assignments and the indicator path. Electrical interchangeability, actual contact orientation, load capacity and component choices remain unverified.

## Source and scope

[RWeick’s CPU-03 schematic](https://github.com/RWeick/NUS-CPU-03-Nintendo-64-Motherboard/blob/168bb78b04a02e3ef8f32dfca7e18a22c5853a91/NUS-CPU-03.kicad_sch) at commit `168bb78b04a02e3ef8f32dfca7e18a22c5853a91` has SHA-256 `72987a1ed70ccb9728562953c787d66a9a92b69a0b349fbb9ad9e16745bc56ac`. To inspect the pin mapping with KiCad 9, run `kicad-cli sch export netlist --format kicadxml -o ref.xml NUS-CPU-03.kicad_sch` from that checkout. Read the switch symbol and R31 value alongside the nets. No schematic or artwork is bundled.

Compare the schematic with the placed P4 and P7 pads in [OpeN64 revision 03](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/OpeN64/OpeN64.kicad_pcb). Read each XML `node` by `ref`, `pin` and its enclosing net, then compare the board pad's number, net and location. The [registered drill map](motherboard_reference.md#rear-connector-drills) gives the coordinate transform and [export procedure](motherboard_reference.md#reproduce-the-measurements). Both projects concern reproductions of CPU-03. Treat agreement as a cross-check of files, pending continuity tests on identified hardware.

## Rear contact assignments

**J_AV.3 carries the proposed sync signal. Keep 12 V off this contact.** The previous five-terminal trial assigned the switched 12 V rail to this position. The 12 V input now enters on J_PWR.6. The reduced design uses the output of U11 for the 5 V contact J_AV.10.

| CPU-03 P7 | OpeN64 | RWeick symbol | Local J_AV |
| --- | --- | --- | --- |
| 1, 2, 4 | NC | R, G, B marked no-connect | Separate `NC_AV1`, `NC_AV2`, `NC_AV4` |
| 3 | SYNC | CSYNC | `AV_CSYNC` at U6.6 |
| 5, 6 | GND | GND | `GND` |
| 7, 8 | Y-SV, C-SV | Y, C | Separate `NC_AV_Y`, `NC_AV_C` |
| 9 | VIDEO | CVBS | `AV_VIDEO` at U6.5 |
| 10 | +5 V | +5 V | `V5_AV` at U11.3 |
| 11 | AUDIO_L | L+R_Audio | `AV_AUDIO` at U7.2, U9.1 and U9.2 |
| 12 | AUDIO_R | L-R_Audio | `NC_AV_AUDIO_R` |

The audio labels differ between sources. One shared signal on both local amplifier terminals models connectivity only. The trial has no verified analogue transfer function, stereo outputs or Y/C stages. The six `NC` sites retain their own isolated solderable barrels. Joining any of them to a neighbour or supply changes the design.

The [terminal table](layout/rear_terminals.omg) assigns a unique number to every plated opening. OpeN64 repeats P4.1 at four extra grounded anchors. Their local names are J_PWR.7–10. The two extra P7.5 grounds become J_AV.13–14. They are board anchors, outside the signal pin count. P4 here means the rear power connector. The local name `J_P4` refers to the fourth front Joybus port.

Read rows from lower to higher board X. The [installed contact model](../enclosure/console/rear_contacts.omg) bends the front row of tails up to the upper mating row. It projects the rear row to the lower one.

| Bank | Front tails → upper | Rear tails → lower | Tail row spacing | Mating row centres in case Y |
| --- | --- | --- | ---: | --- |
| J_PWR | 1, 2, 3 | 4, 5, 6 | 3.060 mm | 23.30 and 19.10 mm |
| J_AV | 1, 3, 5, 7, 9, 11 | 2, 4, 6, 8, 10, 12 | 2.500 mm | 25.70 and 24.30 mm |

Looking into the console from the rear reverses the horizontal order. The PCB files establish tail rows only. Check face orientation, keying and continuity from each actual jack contact to its board tail before designing a harness. The unpowered trial assumes 0.90 mm square power pins and 0.74 × 0.30 mm A/V strips. Nominal radial reserves to the drill at the terminal corners are 0.139 and 0.188 mm respectively, before plating and tolerances. Review the [housing fit limits](../../../../tools/n64_cad_compile/console/rear/README.md) separately.

## Switch and indicator paths

**Do not substitute a donor switch by pin number.** These paths follow RWeick’s schematic numbering. On the OpeN64 board SW1 pins 1, 4 and 5 share the raw 3.3 V feed, pins 2, 3 and 6 carry switched 3.3 V, and pins 8 and 7 carry raw and switched 12 V respectively. Four grounded mounting pads share number 9. The local 4–3 pair carries 12 V on a separate four-pad trial part. OpeN64 also places SW2.1 and SW2.2 on the same reset-input drill and SW2.3 and SW2.4 on ground. A local two-contact reset switch closes a different footprint. Measure a candidate switch in both positions, check isolation and determine current ratings before replacing either trial part.

| RWeick schematic | Modeled path | Remaining differences |
| --- | --- | --- |
| P4.2 and P4.3 → SW1.1, SW1.2 → +3.3 V | J_PWR.2 and .3 feed IN_3V3, then VDD33 when on | Proposed Ø1.55 mm drills, 1.30 mm input track and switch package |
| P4.6 → SW1.4, SW1.3 → +12 V | J_PWR.6 feeds IN_12V, then V12_AV when on | The 0.80 mm input track is separate from the switched rail |
| P4.1, .4, .5 → ground | Same numbers at J_PWR | Two rows of plated tails with four additional ground anchors |
| SW2.1 → ground, SW2.2 → PIF reset button input | Pressing SW2 grounds RESET_N | The local design still combines reset signals. Verify the PIF input, supervisor and reset sequencing separately |
| +3.3 V → R31 (75 Ω) → D3.2, D3.1 → ground | D1 is the local indicator designator | The reference is a horizontal through-hole LED. The proposed pads model a surface-mount connection |

The previous switch poles were wired across power and ground. Bare-board DRC and connectivity accepted that configuration because they see isolated nets before assembly. The [state check](supply.omg) checks every combination of slide and reset positions. It resolves contacts by reference and pin, prohibits rail cross-connections and checks each feed independently. The regression restores the previous SW1 short and bypasses the series resistor separately. The check assumes ideal contacts and the declared net assignments. Run `SupplyTests::run` through the [mechanics build](../../../../tools/n64_mechanics/build.omg). The tests also restore the unsafe sync assignment, shift one A/V drill by 1 µm or collapse the long power slot to a round hole. Each must fail. The exact-coordinate tests catch changes to a registration contract. The production tolerance still requires a separate analysis. Check [plotted connectivity](motherboard_reference.md#copper-and-drill-readback) and actual hardware separately.

RA1 through RA8 and L1 through L4 remain **placement envelopes only**. The former two-pad stand-ins bridged supply and ground, which would drive DC through the chokes and the supposed terminators. Their pad patterns and circuits are unverified. They have no copper assignments. Exclude them from assembly. Their presence in a simulation placement list does not authorize ordering them.

Before using a powered prototype, establish an identified donor revision, full pinout, via clearances in all emitted pours, creepage and current ratings, voltage drop and temperature rise, switch inrush and wear, series resistor and LED dissipation, and independently reviewed netlist and CAM. The [power tree](../electrical/power_tree.omg) models system states without solving these electrical properties.

## Power indicator

D1 is a proposed top-emitting red 0603. A [published BOM](https://github.com/maxritter/diy-thermocam/blob/76ceddb4995831f544b82f80592be372f2e20763/hardware/pcb/fab/jlcpcb/diy-thermocam-v4.0-bom.csv) pairs KT-0603R with C2286. That association does not qualify the supplier, polarity, optics or dimensions. Obtain a controlled drawing and measure samples before committing to stock. With 3.3 V, a nominal 2.0 V forward drop and 75 Ω, the estimated current is 17.3 mA. Check load-line limits, temperature and component ratings before applying power.

The board origin is the front-left corner. D1 sits at (109, 2) mm with the cathode at lower X. R31 sits at (113.55, 2) mm. Both power and return vias are outside the solder lands. The route leaves room behind the emitter for the centre board screw at (109, 6) mm. The [supply check](supply.omg) requires the 1.6 × 0.8 × 0.55 mm package and two distinct lands covering the end terminals. The mechanical build uses this same footprint to launch rays into the [front guide](../../../../tools/n64_cad_compile/console/apron/README.md). Recheck with `n64_inspect copper` after moving any pin or via.

The [assembled heights](nus_fabrica_pcb.omg) above the 1.60 mm laminate include 35 µm of top copper. Each 0.55 mm package now occupies 0.585 mm from the bare surface. This is the height reported in the KiCad `Fabrica.HeightUm` property and the board CSV. D1's 0.25 mm carrier and 0.30 mm lens place the launch surface at case Y = 17.385. The intake at Y = 17.80 leaves 0.415 mm of air before solder, finish thickness, warp and placement tolerances. The [optical inspection](../../../../tools/n64_cad_compile/console/apron/optical_fit.omg) allows 0.30–0.55 mm. Recheck the intake, descent and sliding clearances on the assembled hardware.

Both 0.30 × 0.80 mm end strips sit on 0.80 × 0.90 copper lands. D1 pin 1 is on the left and R31 pin 1 on the right. Each land extends 0.05 mm inward, 0.45 outward and 0.05 to each side. Test a 0.051 mm shift and a 0.035 mm reduction in either installed height with [SupplyTests](../../../../tools/n64_mechanics/supply_tests.omg). Both must fail while the original pin assignments are intact.

Run `n64_inspect loaded`. The [D1 and R31 measurements](../../../../tools/n64_mechanics/view/indicator_stack.omg) compare both surfaces of each end strip, its copper and the laminate at the centre and four inset corners. Check `D1_STACK`, `R31_STACK` and `INDICATOR_STACK`. The 0.002 mm limit checks mesh conversion only. The carrier and lens division and dimensions are package assumptions awaiting a supplier section.
