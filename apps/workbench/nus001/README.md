# NUS-001 workbench

The [workbench](workbench.omg) connects the [N64 hardware model](../../../consoles/n64/hardware/README.md) to the studio. Start with [rig and downloads](workbench_rig.omg), [state](workbench_state.omg), [views](workbench_views.omg) or [studio controls](studio_adapter.omg).

## Mechanical review

Follow the [pinned Omega and CAD regeneration guide](../../../tools/n64_cad_compile/README.md) before rebuilding a changed part. The workbench consumes [nine FCAD v2 assets](../../../consoles/n64/hardware/enclosure/assets/README.md). To export the current prototypes, run from the Nostalgia root.

```sh
omega build --offline --build-dir build/nus001/export apps/workbench/nus001/export_build.omg
build/nus001/export/nus001_export build/nus001/prototypes
```

The [export CLI](export_cli.omg) writes nine individual STL files, a `parts.json` manifest and a two-object `nus001_print_plate.3mf` containing the console halves. Check bed size before slicing. Print the halves separately on a 300 mm square bed. The STL set includes four enclosure halves, the controller D-pad, two switch caps and separate SW1 and SW2 links under the deck. The two KiCad outputs are copper-free [mechanical gauges](../../../tools/n64_cad_compile/README.md#kicad-902-verification). The prototypes still need physical verification.

**Simulation Gerbers** contain reduced circuits for workbench checks. Keep all such CAM out of fabrication orders. For a controller fit trial, use the separate [unpowered gauge and KiCad instructions](../../../consoles/n64/hardware/board/controller_reference.md).

## Browser bundle

With the same toolchain, run from the Nostalgia root. The last command writes the local HTML bundle.

```sh
omega build --offline --target wasm32_freestanding --build-dir build/nus001/wasm apps/workbench/nus001/wasm/build.omg
omega build --offline --build-dir build/studio_bundler apps/workbench/common/studio_bundler/build.omg
build/studio_bundler/nostalgia_studio_bundler nus001 build/nus001/wasm/nus001_workbench.wasm site/nus001.html
```

## Verification and performance

The revised workbench uses the same FCAD files as the export CLI. With the continuous control deck and separate locating pins, the nine mechanical assets total 95,180 triangles. The NUS-005.r4 module contains 4,033,228 WASM bytes. The native full scene has 189,790 vertices and 189,582 triangles. The [STL review](../../../tools/n64_cad_compile/review/README.md) checks the same coordinates independently of the viewer. The [qualification compiler](../../../tools/n64_cad_compile/qualification/README.md) runs separately from the viewer. The full bench also includes internals, attached peripherals, controls and furniture.

The earlier NUS-005.r2 bundle contained 3,983,461 WASM bytes, an increase of 1,869 over f61e05a0. Its native full scene had 188,152 vertices and 187,182 triangles, an increase of 38 triangles. The timing measurements below cover the two earlier builds only.

| Cold Node 24.22.3 run | Previously bundled at 7a0afa0b | Prototype at f61e05a0 |
| --- | ---: | ---: |
| WASM bytes | 3,101,951 | 3,981,592 |
| Session memory requested in bytes | 135,219,752 | 141,237,672 |
| Vertices | 172,829 | 188,102 |
| Triangles | 147,502 | 187,144 |
| Median boot time, ms | 370 | 362 |
| Observed boot range, ms | 352–442 | 331–482 |

Eleven alternating pairs of new Node processes instantiated the modules, allocated memory and timed boot plus GPU activation separately from module compilation. Each process ran 70 idle tick and paint calls. Mesh generation stayed constant. The ranges overlap. Under CPU contention boot can also exceed these observations. There is no demonstrated bound on startup, no GPU draw timing and no game benchmark in these results.

The native view check emits review PNGs before reporting failed scene checks. The last review recorded 1,844 near and 4,366 distant overlap candidates. The printed examples are PCB and screw contacts. A full classification still needs visibility and contact checks for the board artwork, mating surfaces and soldered components. The eight curvature warnings belong to the controller board outline at deliberately sharp transitions. Preserve the source board profile when diagnosing them. The enclosure occlusion check found zero board hits on 1,144 sampled rays. Ray coverage cannot guarantee visual correctness at every angle.
