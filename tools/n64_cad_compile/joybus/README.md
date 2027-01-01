# Compile the two Joybus socket pairs

[CAD compiler](../README.md) · [Assembly, evidence and limits](../../../consoles/n64/hardware/enclosure/peripherals/joybus.md) · [Mechanics tests](../../n64_mechanics/README.md)

Use the pinned Omega toolchain with Fabrica as a sibling checkout. Run from the Nostalgia root in a fresh build directory.

```sh
ulimit -s 524288
omega build --offline --build-dir build/n64-compiler tools/n64_cad_compile/build.omg
build/n64-compiler/n64_cad_compile console
```

Require exit code zero and `N64_CAD_COMPILE_OK`. Keep the case halves with the matching ports. Socket axes and the [shared D profiles](../../../consoles/n64/hardware/enclosure/peripherals/n64_plug_solid.omg) affect the cut through both shells.

| Change | Source |
| --- | --- |
| Housing, flanges, shroud, stepped bores or indexing dimples | [housing.omg](housing.omg) |
| Header pose, land centres, net identity and strip bends | [joybus_board.omg](../../../consoles/n64/hardware/enclosure/peripherals/joybus_board.omg) |
| Contact pair | [joybus_contacts.omg](../../../consoles/n64/hardware/enclosure/peripherals/joybus_contacts.omg), [terminal.omg](terminal.omg) |
| Final assembly checks | [inspection.omg](inspection.omg) |
| Export order and master selection | [publish.omg](publish.omg) |
| Runtime placement | [joybus_pair.omg](../../../consoles/n64/hardware/enclosure/peripherals/joybus_pair.omg) |

## Inspect the masters

- The two closed housings each contain six stepped through bores and one open-ended protective tunnel. Their expected Euler characteristic is −12 after finishing. Each terminal has one closed conductor with Euler characteristic 2 and a positive-volume join between strip and turned head. A terminal group has six disjoint bodies. All three forms undergo pairing. The housings and terminal groups also undergo a non-neighbor separation screen.
- Section rays check the open guide axes, annular shoulders, carrier face, shroud floor, recessed 1–4 indexing marks, board supports, pin tips and solder feet after CSG. The shoulder intentionally touches the rear wall. Measure each strip against the complete housing before uniting it to its headed pin.
- The [mechanics tests](../../n64_mechanics/mechanics_tests.omg) include negative controls for pad pitch, land width, port identity and board placement. The compiler rejects overlap with the axis-aligned envelopes of other placed top-side packages using a 0.35 mm allowance. The two placeholder headers replaced by each bank are excluded.
- The reported `lower_mm` values are conservative surface gaps on the nominal tessellations. Each static check requires 0.35 mm and stops searching 1.00 mm above the requirement. For the switch links add the full offset from the nominal pose to both limits. A reported 1.350 mm can therefore indicate a larger gap. The check covers both switch strokes by the triangle inequality.
- The installed plug shroud and grip must each clear their housing and both case halves. Separate straight withdrawal checks follow the first 12 mm along the socket axis using conservative advancement with 0.25 mm minimum clearance. The transformed bounds of both parts over this stroke stay inside their respective port lanes. The boot and first 20 mm of straight cord have a separate static envelope check. Verify later cable drape and neighboring loose cords separately. The workbench routes a single cord from P1.
- Only a test fit can establish contact force, retention, manufacturing variation and physical compatibility. A positive clearance between two meshes alone cannot distinguish free space from complete containment.

## Read the output

Each `build/n64_ports_{12,34}` master produces one faceted STEP, one STL and one FCAD asset. The grouped `build/n64_pins_{12,34}` files contain six terminal solids each in STL and FCAD. Individual STEP files follow `build/n64_p<port>_<pin>.step`, with port 1–4 and pin 1–3. All coordinates are assembled millimetres. The housing FCAD assets include local hemispherical visibility from the solid. This affects rendering only.

Use `n64_inspect ports` from the [inspection utility](../../n64_mechanics/README.md) and inspect `socket.png` before and after installing reviewed FCAD modules. The [workbench check](../../../apps/workbench/nus001/view_check.omg) also probes the rendered insertion channel, bevel, carrier plane and centre pin separately. The [export CLI](../../../apps/workbench/nus001/export_cli.omg) writes the same four STL payloads under the `nus001_` prefix from the installed assets.
