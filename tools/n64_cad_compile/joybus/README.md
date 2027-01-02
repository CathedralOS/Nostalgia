# Compile the Joybus sockets and lead

[CAD compiler](../README.md) · [Assembly, evidence and limits](../../../consoles/n64/hardware/enclosure/peripherals/joybus.md) · [Mechanics tests](../../n64_mechanics/README.md)

Use the pinned Omega toolchain with Fabrica as a sibling checkout. Run from the Nostalgia root in a fresh build directory.

```sh
ulimit -s 524288
omega build --offline --build-dir build/n64-compiler tools/n64_cad_compile/build.omg
build/n64-compiler/n64_cad_compile console
```

Require exit code zero and `N64_CAD_COMPILE_OK`. Keep the case halves with the matching ports. Socket axes and the [circular barrel profiles](../../../consoles/n64/hardware/enclosure/peripherals/n64_plug_solid.omg) affect the cut through both shells.

| Change | Source |
| --- | --- |
| Housing, flanges, shroud, stepped bores or indexing dimples | [housing.omg](housing.omg) |
| Header pose, land centres, net identity and strip bends | [joybus_board.omg](../../../consoles/n64/hardware/enclosure/peripherals/joybus_board.omg) |
| Contact pair | [joybus_contacts.omg](../../../consoles/n64/hardware/enclosure/peripherals/joybus_contacts.omg), [terminal.omg](terminal.omg) |
| Split case rim sections | [aperture.omg](aperture.omg) and [STL replay](../review/README.md#check-the-four-split-port-openings) |
| Final assembly checks | [inspection.omg](inspection.omg) |
| Export order and master selection | [publish.omg](publish.omg) |
| Runtime placement | [joybus_pair.omg](../../../consoles/n64/hardware/enclosure/peripherals/joybus_pair.omg) |

## Thumb roll metrology

[The handpiece profile](../../../consoles/n64/hardware/enclosure/peripherals/n64_plug_solid.omg) follows each 7.5° outward normal on the R10.35 grip or on its R1.50 tangent return. The last two stations span the return tangent and the thumb plane. This keeps the roll sampled as the thumb plane moves down. The grip still uses 48 points per section.

`n64_cad_compile console` reports `grip_roll_mm` at P1 before placing the shared grip. [Inspection](inspection.omg) casts 288 rays on both shoulders at eight axial positions between modelled stations, every 5° starting at 2.5°. The first entry must be within 0.075 mm of the specified arc on every ray. A negative result means invalid metrology. The previous fixed-X chords missed the roll by 0.439 mm on this check. The revised sweep measures 0.060 mm. These are design tolerances for the intended prototype profile. Physical moulding tolerance, shrinkage and agreement with an original handpiece are unverified.

## Inspect the masters

- The two closed housings each contain six stepped through bores and one open-ended protective tunnel. Their expected Euler characteristic is −12 after finishing. Each terminal has one closed conductor with Euler characteristic 2 and a positive-volume join between strip and turned head. A terminal group has six disjoint bodies. All three forms undergo pairing. The housings and terminal groups also undergo a non-neighbor separation screen.
- Section rays check the open guide axes, annular shoulders, carrier face, shroud floor, one to four round indexing pockets, board supports, pin tips and solder feet after CSG. The shoulder intentionally touches the rear wall. Measure each strip against the complete housing before uniting it to its headed pin.
- Check the [loopj chord ends and crowns](../../../consoles/n64/hardware/enclosure/peripherals/joybus.md#mouth-carrier-and-identification-marks) independently of the nested clearances in `test_joybus_mating_sections`. The final housing checks straddle the mouth at Y −4.70 and −4.30, the carrier at −2.40 and −2.00, and the side arcs at (±8.20, −3.40). A recess must reach full depth 0.48 mm from centre along each axis and return to face level 0.58 mm above, below and to the right. These rays reject the old oblong even at the correct pitch and depth.
- Retaining flanges leave at least 1.00 mm between the two barrel envelopes before the saddle joins them. After cleanup, 48 rays along each port axis verify 1.50 mm of axial flange stock at the [retaining face](#seat-the-flanges-against-the-apron), on a contour 1.50 mm beyond the case cut. The first −5.90 mm seat passed the open-port reviews but leaked at P3 with the loaded camera. Moving the same 1.50 mm section forward 0.70 mm stopped that ray. The broader test below found additional paths. Run [the loaded and sealed studies](../../n64_mechanics/README.md) after changing either mating part.
- The straight side bearing runs from Y = −6.85 to +4.10. The lower return is R6.00. On both outboard ports check the additional bearing with [six paths](inspection.omg) from the assembled visibility survey. These previously passed around the top, bottom and side. Each line must cross at least 1.50 mm of housing between the rim and the board. Require 1.50 mm axial thickness at X ±13.30, Y −4.00 as well. The former 10.70 return exposed a low path to the board near (−80.03, 15.59, 72.52). Retain the inclined casts and [whole-assembly tests](../../n64_mechanics/README.md#find-a-board-opening).
- The [mechanics tests](../../n64_mechanics/mechanics_tests.omg) include negative controls for pad pitch, land width, port identity and board placement. The compiler rejects overlap with the axis-aligned envelopes of other placed top-side packages using a 0.35 mm allowance. The two placeholder headers replaced by each bank are excluded.
- The reported `lower_mm` values are conservative surface gaps on the nominal tessellations. Each static check requires 0.35 mm and stops searching 1.00 mm above the requirement. For the switch links add the full offset from the nominal pose to both limits. A reported 1.350 mm can therefore indicate a larger gap. The check covers both switch strokes by the triangle inequality.
- The stop bears between the grip and the socket. `stop_ok` requires 0.60 mm between the two final surfaces at 48 positions around the stop centreline. Check its through opening, thickness, and nested lands in `test_joybus_plug_stack`. That test also checks the pad depression and width, grip-to-boot joint and full axial projection. These are nominal geometry checks, independent of preload.
- The installed plug shroud and grip must each clear their housing and both case halves. Separate straight withdrawal checks follow the first 12 mm along the socket axis using conservative advancement with 0.25 mm minimum clearance. The transformed bounds of both parts over this stroke stay inside their respective port lanes. The boot and first 20 mm of straight cord have a separate static envelope check. Verify later cable drape and neighboring loose cords separately. The workbench routes a single cord from P1.
- Only a test fit can establish contact force, retention, manufacturing variation and physical compatibility. A positive clearance between two meshes alone cannot distinguish free space from complete containment.

## Read the output

Each `build/n64_ports_{12,34}` master produces one faceted STEP, one STL and one FCAD asset. The grouped `build/n64_pins_{12,34}` files contain six terminal solids each in STL and FCAD. Individual STEP files follow `build/n64_p<port>_<pin>.step`, with port 1–4 and pin 1–3. All coordinates are assembled millimetres. The housing FCAD assets include local hemispherical visibility from the solid. This affects rendering only.

Use `n64_inspect ports` from the [inspection utility](../../n64_mechanics/README.md) and inspect `socket.png` before and after installing reviewed FCAD modules. The [workbench check](../../../apps/workbench/nus001/view_check.omg) also probes the rendered insertion channel, bevel, carrier plane and centre pin separately. The rendered P2 measurements must show 1.53 mm to the bevel, 1.43 mm to the carrier, 3.45 mm to the centre pin and a 2.02 mm difference between carrier and pin, each within 0.05 mm. The pin and carrier values come from the [loopj STEP entities](../../../consoles/n64/hardware/enclosure/peripherals/joybus.md#evidence-and-limits). The [export CLI](../../../apps/workbench/nus001/export_cli.omg) writes the same four STL payloads under the `nus001_` prefix from the installed assets.

## Export the controller lead

Use the same build as above. Rebuild the compiler after installing new FCAD assets. Even in `all`, this test measures the installed parts that the workbench loads.

```sh
build/n64-compiler/n64_cad_compile harness
```

[Harness export](harness.omg) writes a binary STL and a faceted STEP for each of `build/n64_jacket`, `n64_plug_boot`, `n64_plug_grip`, `n64_plug_stop`, `n64_plug_shroud` and `n64_plug_contact_{1,2,3}`. They share one assembled P1 coordinate system in millimetres. The controller end sleeve is a separate `controller` output, `build/n64_grommet`, in the local pad frame.

- `NUS005_CORD` reports the 1,800 ± 0.20 mm free length interval, its polygonal length, 19.55 mm of extra seated length and the minimum bend bound. Inspect the [routing assumptions](../../../consoles/n64/hardware/enclosure/peripherals/joybus.md#laid-out-controller-lead) before altering these. The lower shell sets the bench pose. The solid sweep and workbench use the same 195 frames and 32-sided jacket profile. The jacket must have Euler characteristic 2, the plug boot and stop 0. Each exported solid undergoes a non-neighbor triangle screen.
- `P1_BOOT` measures surface separation across the nominal 0.040 mm radial bond line, requiring at least 0.015 mm. The controller sleeve has a nominal line fit on the jacket, with the same polygon clocking. Check the sleeve against both shell halves via the controller compiler.
- [Installed clearance](installed.omg) decodes and welds the shading seams of each FCAD surface. `JACKET_CLEARANCE` checks the complete jacket against both pairs of socket housings, both case halves of each device, both shoulder keys and the Pak body. The minimum is 0.50 mm. Search stops at 1.50 mm. A failure prints a witness or `invalid_asset`. Surface separation cannot rule out complete containment.
- These are stationary fit models. The grip is a solid overmould envelope and each split spring represents the seated shape. No internal conductors, solder terminations, contact load, gravity solution or electrical continuity are implied.

### Inspect assembled contacts

Each six-pin FCAD export keeps isolated exposure and exposure measured in the corresponding housing, using the same 64 directions and 11 mm range. Within 6 mm a hit blocks the direction completely. This covers the close side walls without imposing a hard cut at the far side of the barrel. Compare `n64_inspect fascia` with `trace-fascia`. The direct study casts separate rays to each lamp. Local sky visibility cannot reproduce this directional shadow. Both parts move under the same transform. The runtime selects the isolated plane for X-ray and cutaway modes. Only the viewing data changes. The individual STEP files and grouped STLs still contain the terminal solids alone.

## Register a split opening

Freeze the fixture before moving the cutter. In the assembled frame, use X = −63.2, −35, 35, 63.2 and Z = 89.4, 90.6, 90.6, 89.4 at yaw −5°, −2.8°, 2.8°, 5° respectively. In each local plane take U = 0, ±2, ±4, ±6, ±8, ±9, ±10 mm. Clip the triangles to a band ±8 mm along the insertion axis. Take the lowest point on the upper cut and the highest on the lower cut. Keep the two halves in registration. Never refit each half separately.

[Converted heights](aperture.omg) come from the [top](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) and [bottom](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_bottom_asset.omg) conversions of Wesk's Top.stl and Bottom.stl, at 36,276 and 25,272 triangles. They are uncalibrated and rounded to 0.001 mm. [Fabrica](https://github.com/CathedralOS/Fabrica/blob/81e0cb3/source/geometry/reference/circle.omg) compares the circle inferred from all 26 readings with the current export and reports the original point discrepancies separately.

| Port | Archive U, Y, R in mm | Archive radial RMS / peak | Greatest fitted gap | Previous point RMS / peak | Current point RMS / peak |
|---|---|---|---:|---|---|
| 1 | −0.709, 29.302, 11.096 | 0.313 / 1.032 | 0.566 | 3.160 / 5.428 | 0.788 / 2.395 |
| 2 | −0.880, 29.579, 11.186 | 0.207 / 0.397 | 0.254 | 2.797 / 3.992 | 0.467 / 1.475 |
| 3 | +0.988, 29.630, 11.192 | 0.217 / 0.484 | 0.139 | 2.777 / 4.137 | 0.359 / 0.945 |
| 4 | +1.076, 29.610, 11.246 | 0.140 / 0.342 | 0.329 | 2.833 / 4.716 | 0.454 / 1.479 |

[Replay](../review/README.md#check-the-four-split-port-openings) requires spread above 0.75 in each fit, fitted gap under 0.60 mm, centre and R11.30 errors under 0.03 mm and radial peak under 0.04 mm. Gap here is the centre shift plus absolute radius change. The previous STL at `53c64393` fails all four fits. Its fitted Y is 32.209, with 0.990 mm peak radial error. The circular design places the centres within 0.005 mm of the socket axes, at most 0.014 mm radial residual. The stricter **point** check requires every reading to agree within 1 mm. P1, P2 and P4 fail. At P1, upper U = +8, the archive gives Y = 34.345 and the part gives 36.740. The near-tangent sector is sensitive to lateral position and mesh reduction. No witness is dropped.

### Separate the exterior from generated wall stock

Use [the archive replay](../review/README.md#reproduce-the-archived-port-readings) to verify both sets of readings before comparing a new export. The converter generated the inner wall and stitched it to the reduced exterior. For `PORT_WINDOW` use the complete aperture. For `PORT_EXTERIOR` retain just the original exterior faces. Measure the same finished STL against both. `PORT_SOURCES` bounds the minimum simultaneous error at corresponding heights. P1 has two conflicting stations. At U = +8 the difference is 2.689 mm. Even the midpoint is 1.3445 mm from each input. A failure to match both profiles cannot establish an error in the moulded part.

Use [the historical thickening order](https://github.com/CathedralOS/Fabrica/blob/dd81c94/source/geometry/cad_ingest/skin/shell_thicken.omg) and decode the FCAD in its native triangle order. For the upper half retain triangles [0, 16499), for the lower [0, 11000). To verify a boundary T, pair exterior triangle i with i + T, swapping the last two vertices. Collapse equal quantized coordinates. The pair map must be bijective with 8,862 upper and 6,003 lower pairs. The remaining 3,278 and 3,272 triangles stitch these two sets. The offset lengths span 0.249–1.804 mm.

| Port | Exterior fit U, Y, R in mm | Fitted gap | Station RMS / peak | Worst U |
|---|---|---:|---|---|
| 1 | −0.494, 29.357, 11.315 | 0.463 | 0.553 / 1.708 | lower +10 |
| 2 | −0.893, 29.528, 11.322 | 0.215 | 0.519 / 1.741 | lower +10 |
| 3 | +1.017, 29.590, 11.303 | 0.096 | 0.348 / 0.945 | upper −10 |
| 4 | +1.032, 29.575, 11.357 | 0.331 | 0.393 / 1.156 | lower −10 |

At P1 upper U = +8, exterior triangle 7700 gives Y = 37.034 mm. The offset moves a vertex from (U, Y) = (9.533, 35.031) to (7.972, 34.371). Inner triangle 24201 and stitch 35079 now clip this section at 34.345. Removing the generated faces reduces this discrepancy to 0.294 mm. The new worst exterior discrepancy on this port is 1.708 mm on the lower lip. Keep the failing exit status for both surveys.

The same fixture on the `ca03e060` conversion gives Y = 29.501–29.701 and R = 10.608–10.683. Its seam fairing and feature substitutions are uncertain. The `ee3d767e` reconstruction gives Y = 32.076–32.146. Its front vertices fit a fourth-order arch around Y = 31.3 much better than an ellipse, with lower and upper RMS 0.155 and 0.179 mm. At `6ead3a74` the upper is unchanged but the lower fits an ellipse to 0.137 mm. The shapes are inferred. The exact command line is unknown. These are conversions of the same source and supply no additional physical measurements.

Use the [board evidence](../../../consoles/n64/hardware/board/motherboard_reference.md) and [registered images](../../n64_mechanics/README.md) alongside the cuts. The 28 mm spacing in each pair follows the drilled board within 0.25 mm laterally. Y = 29.67 leaves a 0.02 mm nominal height margin over the board plane at the bottom of the 12.85 mm return. The flange sits ahead of the PCB. Check actual board registration, mould shrinkage and process capability before release.

## Seat the flanges against the apron

Place each bearing normal to the insertion axis. Use Z = −3.85 for P1 and P4, −3.65 for P2 and P3. The prior 7% rake interfered with the lower shell after lowering the openings. Keep 1.50 mm axial stock, a 13.35 mm half-width on each interior side and a 2.50 mm extension towards the outside on P1 and P4. This preserves separation within each pair. The upper arc rises 9.30 mm above the cheek. The fitting screen measures at least 0.499 mm to each shell half on the nominal meshes.

| Trial on circular cuts | P1 exposed | P2 | P3 | P4 |
|---|---:|---:|---:|---:|
| Upper ellipse centred at pin height, lower R8.75 | 35 | 0 | 0 | 35 |
| Move upper tangent to +4.10, keep crest height | 8 | 0 | 0 | 8 |
| Reduce lower return to R6 | 4 | 0 | 0 | 4 |
| Extend both outboard cheeks | 0 | 0 | 0 | 0 |

Rebuild the [inspector](../../n64_mechanics/README.md#find-a-board-opening) against the installed assets and run `apertures`. It casts 672,768 paths. On the six retained paths per side the final STL intercepts 3.24–4.21 mm of material. The former D cuts and raked bearing also stopped the sampled rays, despite the misplaced profiles. Keep the section comparison, whole bench and loaded views independent.
