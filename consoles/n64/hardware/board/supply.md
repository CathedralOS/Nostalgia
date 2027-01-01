# Console supply contacts

[Hardware map](../README.md) · [Board construction](nus_fabrica_pcb.omg) · [Pin and path checks](supply.omg) · [Tests](../../../../tools/n64_mechanics/supply_tests.omg)

**Simulation only. Keep this PCB unpowered.** The modeled CPU-04 board is a partial integration design. The independent source below describes CPU-03. The comparison covers switch and indicator topology. It does not establish an interchangeable PCB, a verified pin footprint, load capacity, assembly instructions or validated fabrication files.

## Source and scope

[RWeick’s CPU-03 schematic](https://github.com/RWeick/NUS-CPU-03-Nintendo-64-Motherboard/blob/168bb78b04a02e3ef8f32dfca7e18a22c5853a91/NUS-CPU-03.kicad_sch) at commit `168bb78b04a02e3ef8f32dfca7e18a22c5853a91` has SHA-256 `72987a1ed70ccb9728562953c787d66a9a92b69a0b349fbb9ad9e16745bc56ac`. To inspect the pin mapping with KiCad 9, run `kicad-cli sch export netlist --format kicadxml -o ref.xml NUS-CPU-03.kicad_sch` from that checkout. Read the switch symbol and R31 value alongside the nets. No schematic or artwork is bundled.

| Reference | Modeled path | Remaining differences |
| --- | --- | --- |
| P4.2 and P4.3 → SW1.1, SW1.2 → +3.3 V | J_PWR.2 and .3 feed IN_3V3, then VDD33 when on | Proposed lands, switch package and routes |
| P4.6 → SW1.4, SW1.3 → +12 V | J_PWR.6 feeds IN_12V, then V12_AV when on | Raw and switched rails have independent copper |
| P4.1, .4, .5 → ground | Same numbers at J_PWR | Single-row pad layout requires measurement |
| SW2.1 → ground, SW2.2 → PIF reset button input | Pressing SW2 grounds RESET_N | The local design still combines reset signals. Verify the PIF input, supervisor and reset sequencing separately |
| +3.3 V → R31 (75 Ω) → D3.2, D3.1 → ground | D1 is the local indicator designator | The reference is a horizontal through-hole LED. The proposed pads model a surface-mount connection |

The previous switch poles were wired across power and ground. Bare-board DRC and connectivity accepted that configuration because they see isolated nets before assembly. The [state check](supply.omg) checks every combination of slide and reset positions. It resolves contacts by reference and pin, prohibits rail cross-connections and checks each feed independently. The regression restores the previous SW1 short and bypasses the series resistor separately. The check assumes ideal contacts and the declared net assignments. Check copper connectivity and the actual exported artwork separately.

RA1 through RA8 and L1 through L4 remain **placement envelopes only**. The former two-pad stand-ins bridged supply and ground, which would drive DC through the chokes and the supposed terminators. Their pad patterns and circuits are unverified. They have no copper assignments. Exclude them from assembly. Their presence in a simulation placement list does not authorize ordering them.

Before using a powered prototype, establish an identified donor revision, full pinout, via clearances in all emitted pours, creepage and current ratings, voltage drop and temperature rise, switch inrush and wear, series resistor and LED dissipation, and independently reviewed netlist and CAM. The [power tree](../electrical/power_tree.omg) models system states without solving these electrical properties.

## Power indicator

D1 is a proposed top-emitting red 0603. A [published BOM](https://github.com/maxritter/diy-thermocam/blob/76ceddb4995831f544b82f80592be372f2e20763/hardware/pcb/fab/jlcpcb/diy-thermocam-v4.0-bom.csv) pairs KT-0603R with C2286. That association does not qualify the supplier, polarity, optics or dimensions. Obtain a controlled drawing and measure samples before committing to stock. With 3.3 V, a nominal 2.0 V forward drop and 75 Ω, the estimated current is 17.3 mA. Check load-line limits, temperature and component ratings before applying power.

The board origin is the front-left corner. D1 sits at (109, 2) mm with the cathode at lower X. R31 sits at (113.55, 2) mm. Both power and return vias are outside the solder lands. The route leaves room behind the emitter for the centre board screw at (109, 6) mm. The [supply check](supply.omg) requires the 1.6 × 0.8 × 0.55 mm package and two distinct lands covering the end terminals. The mechanical build uses this same footprint to launch rays into the [front guide](../../../../tools/n64_cad_compile/console/apron/README.md). Recheck with `n64_inspect copper` after moving any pin or via.
