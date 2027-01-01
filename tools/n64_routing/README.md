# Route the NUS-005 controller

[Tools](../README.md) · [Placement and unresolved donor conflicts](../../consoles/n64/hardware/board/controller_reference.md) · [Copper inspection](../n64_mechanics/README.md#inspect-the-plotted-copper)

**For unpowered mechanical fit and interconnect tests only.** Resolve the donor net conflicts, verify parts and establish process capability before any powered build. Run from the Nostalgia root with Fabrica and Silicon checked out alongside it. Use an empty review directory to avoid reusing stale output.

```sh
ulimit -s 131072
omega build --offline --build-dir build/route tools/n64_routing/build.omg
mkdir -p build/route/review
(cd build/route/review && ../n64_route)
unzip -t build/route/review/unpowered-gerbers.zip
kicad-cli pcb drc --all-track-errors --exit-code-violations --format json -o build/route/review/drc.json build/route/review/unpowered.kicad_pcb
cmp build/route/review/route_asset.omg consoles/n64/hardware/board/layout/controller/route_asset.omg
```

[The driver](main.omg) places the 43 sites, retrieves [five mechanical keepouts](../../consoles/n64/hardware/board/layout/controller/seats.omg) and passes integer dimensions to Fabrica. The 125 µm pitch is a search grid for the new traces. Source land and drill centres retain their micrometre coordinates. The proposed rules use 200 µm width and separation, 300 µm minimum unplated hole clearance and 300 µm routing drills with 150 µm rings.

The driver requires 189 terminals, 57 connected nets with no singletons, all accessory endpoints and clear bearing seats. The current placement produces 647 segments and 72 routing vias. Check all three outputs before accepting a new layout.

| Output | Review |
| --- | --- |
| `unpowered-gerbers.zip` | Nine bare-board files. Both copper, mask and legend layers, the profile and two drill classes. No BOM, placement or paste. The [shared print geometry](../../consoles/n64/hardware/board/layout/controller/README.md) also feeds the workbench. |
| `unpowered.kicad_pcb` | Editable electrical review. Run KiCad DRC and check the [donor overlay](../../consoles/n64/hardware/board/controller_reference.md#check-the-routed-circuit-against-the-gauge). Printed legends are omitted. |
| `route_asset.omg` | Only this file belongs in source control after review. Replaying it over the [original placement](../../consoles/n64/hardware/board/layout/controller/population.omg) must give identical KiCad bytes. The search workspace stays offline. |

## Recheck the archive

Fabrica decodes the actual archived copper and separate Excellon files against the routed board at 25 µm and the re-imported KiCad board at 10 µm. Each pass currently finds 391 layer contacts in 57 connected components. Replotting the import through Fabrica must reproduce both copper and mask layers and the profile exactly. Drill hits and slot endpoints are checked independently of order or tool numbers. These checks establish nominal agreement and sampled connectivity. They cannot certify process limits, electrical function or current capacity.

For an independent plot, use the same KiCad board and an empty directory.

```sh
cd build/route/review
mkdir -p independent
kicad-cli pcb export gerbers --layers F.Cu,B.Cu,Edge.Cuts --no-protel-ext -o independent/ unpowered.kicad_pcb
kicad-cli pcb export drill --format excellon --excellon-separate-th --excellon-units mm --excellon-zeros-format decimal -o independent/ unpowered.kicad_pcb
```

Add 60 mm to KiCad CAM Y coordinates to compare with Fabrica's lower-left origin. Compare flash shapes and sizes and segment widths and endpoints in millimetres. KiCad 9.0.2 matched all 715 upper and 323 lower copper features, 106 profile segments, 130 plated operations and ten plain holes on the reviewed route. KiCad uses rounded corners on expanded rectangular mask windows and flashes openings matching the unplated drills. Fabrica retains square corners and drills the holes through the mask. Inspect the actual ZIP and use one complete file set. Never combine files with different origins.

## Before requesting a bare-board sample

Confirm these proposed limits with the fabricator. Check measured samples against the [fixture and registration plan](../n64_cad_compile/qualification/joints/README.md#separate-board-location-from-clamp-load). Ordinary PCB tolerances can exceed these limits.

* Specify 1.60 ±0.10 mm finished thickness and nominal 35 µm copper. Confirm the 0.20 mm traces and separation, Ø0.30 mm routing drills, 0.15 mm annular rings and tented vias.
* Verify the J1 shield slots in `pth-drill.drl` as two Ø1.35 mm G85 strokes, 0.85 and 1.40 mm long. Their copper centres are offset by 0.30 mm. Check actual plated dimensions and mating parts. Keep `npth-drill.drl` separate.
* Use H2 and H7 as locating datums. Check Ø2.20 ±0.05 mm there and Ø4.80 ±0.05 mm at H1 and H6. Allow at most 0.05 mm pitch error, hole and contact position error and profile deviation in the H2/H7 frame. Include measurement uncertainty.
* Check mask registration against the 0.075 mm per-side expansion. Verify the 0.15 mm printed strokes and 0.20 mm legend exclusions for up to 0.10 mm relative registration error. Agree the finish and wear test for the eleven switch pairs. [The rocker stack](../../consoles/n64/hardware/board/controller_reference.md#proposed-switch-stack) has a separate ±0.030 mm vertical error limit after clamping. Measure it under load.
