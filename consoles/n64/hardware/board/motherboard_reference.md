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
