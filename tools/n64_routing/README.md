# Route the NUS-005 controller

[Tools](../README.md) · [Placement and unresolved donor conflicts](../../consoles/n64/hardware/board/controller_reference.md) · [Copper inspection](../n64_mechanics/README.md#inspect-the-plotted-copper)

Run from the Nostalgia root with Fabrica and Silicon checked out alongside it. A private build directory keeps the two generated files away from the tracked source.

```sh
ulimit -s 131072
omega build --offline --build-dir build/route tools/n64_routing/build.omg
mkdir -p build/route/review
(cd build/route/review && ../n64_route)
kicad-cli pcb drc --exit-code-violations --format json -o build/route/review/drc.json build/route/review/unpowered.kicad_pcb
cmp build/route/review/route_asset.omg consoles/n64/hardware/board/layout/controller/route_asset.omg
```

[The driver](main.omg) places the 43 sites, retrieves [five mechanical keepouts](../../consoles/n64/hardware/board/layout/controller/seats.omg) and passes integer dimensions to Fabrica. The 125 µm pitch is a search grid for the new traces. Source land and drill centres retain their micrometre coordinates. The proposed rules use 200 µm width and separation, 300 µm minimum unplated hole clearance and 300 µm routing drills with 150 µm rings.

The driver requires 189 terminals, 57 connected nets with no singletons, all accessory endpoints and clear bearing seats. It compares the original and replayed KiCad bytes and reads generated Gerbers and drills back at 25 and 10 µm. The 647 segments and 72 added vias are a reproducible result of the current placement and costs. Keep the assembly unpowered. These tests do not check electrical function, the disputed donor nets, current capacity or component availability.

Review the KiCad board, copper checks and shell qualification before accepting a new layout. Replace only the generated `route_asset.omg` with the reviewed file. The workbench loads [the same placement](../../consoles/n64/hardware/board/layout/controller/population.omg) and replays that route. The search workspace stays offline.
