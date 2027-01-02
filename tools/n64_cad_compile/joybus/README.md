# Compile the Joybus sockets and lead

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

## Thumb roll metrology

[The handpiece profile](../../../consoles/n64/hardware/enclosure/peripherals/n64_plug_solid.omg) follows each 7.5° outward normal on the R10.35 grip or on its R1.50 tangent return. The last two stations span the return tangent and the thumb plane. This keeps the roll sampled as the thumb plane moves down. The grip still uses 48 points per section.

`n64_cad_compile console` reports `grip_roll_mm` at P1 before placing the shared grip. [Inspection](inspection.omg) casts 288 rays on both shoulders at eight axial positions between modelled stations, every 5° starting at 2.5°. The first entry must be within 0.075 mm of the specified arc on every ray. A negative result means invalid metrology. The previous fixed-X chords missed the roll by 0.439 mm on this check. The revised sweep measures 0.060 mm. These are design tolerances for the intended prototype profile. Physical moulding tolerance, shrinkage and agreement with an original handpiece are unverified.

## Inspect the masters

- The two closed housings each contain six stepped through bores and one open-ended protective tunnel. Their expected Euler characteristic is −12 after finishing. Each terminal has one closed conductor with Euler characteristic 2 and a positive-volume join between strip and turned head. A terminal group has six disjoint bodies. All three forms undergo pairing. The housings and terminal groups also undergo a non-neighbor separation screen.
- Section rays check the open guide axes, annular shoulders, carrier face, shroud floor, one to four round indexing pockets, board supports, pin tips and solder feet after CSG. The shoulder intentionally touches the rear wall. Measure each strip against the complete housing before uniting it to its headed pin.
- Check the [loopj chord ends and crowns](../../../consoles/n64/hardware/enclosure/peripherals/joybus.md#mouth-carrier-and-identification-marks) independently of the nested clearances in `test_joybus_mating_sections`. The final housing checks straddle the mouth at Y −4.70 and −4.30, the carrier at −2.40 and −2.00, and the side arcs at (±8.20, −3.40). A recess must reach full depth 0.48 mm from centre along each axis and return to face level 0.58 mm above, below and to the right. These rays reject the old oblong even at the correct pitch and depth.
- Retaining flanges leave at least 1.00 mm between the two barrel envelopes before the saddle joins them. After cleanup, 48 rays along each port axis verify 1.50 mm of axial flange stock at the [inclined bearing](#seat-the-flanges-against-the-apron), on a contour 1.50 mm beyond the case cut. The first −5.90 mm seat passed the open-port reviews but leaked at P3 with the loaded camera. Moving the same 1.50 mm section forward 0.70 mm stopped that ray. The broader test below found additional paths. Run [the loaded and sealed studies](../../n64_mechanics/README.md) after changing either mating part.
- The straight side bearing extends to 4.10 mm below the pin axis, then returns on a 7.00 mm radius. The former 10.70 radius left an oblique sightline past P1. In assembled millimetres, the ray from (290.49011, 1162.11460, 1005.42054) along (−0.243148, −0.752390, −0.612199) reached the board near (−80.03, 15.59, 72.52). Parallel offsets of ±0.10 mm along X still passed the gap in the welded FCAD. The flat −5.20 mm flange intercepted these three rays through 0.52, 0.87 and 1.22 mm of stock in order of increasing X. Check both shoulders with axial stock casts at local X ±13.30, Y −4.00 and mirrored inclined casts through the flange. This is a sampled check.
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

## Seat the flanges against the apron

At the two outer sockets the inside skin behind the top of the opening reaches about Z = −3.36 mm in socket coordinates. At the inner pair the corresponding skin reaches roughly −4.39 mm. The panel retreats with increasing Y. Use a plane at Z = −3.53 − 0.070 Y on P1 and P4 and Z = −4.33 − 0.070 Y on P2 and P3. Y here is relative to the pin axis. Project the two D profiles onto each plane along the socket axis with [Fabrica project_station](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/solid_kernel/ops/solid_sweep.omg), then offset the entire station backwards 1.50 mm along the same axis. Preserve the barrel, moving plug, pin locations, housing split and 0.50 mm radial case allowance.

The [whole bench](../../n64_mechanics/README.md) exposed the CPU board at (−82.90, 16.80, 72.02) mm through the outer edge of P1. Both raster resolutions showed one sample. Check both outer sockets in the compiler with five additional oblique lines per side. Rebuild the inspector against the newly compiled FCAD and run `apertures`. The 672,768-line check disclosed paths the original cameras had missed.

| Bearing | P1 open | P2 open | P3 open | P4 open |
|---|---:|---:|---:|---:|
| Flat, Z = −5.20 | 357 | 108 | 39 | 357 |
| Flat, outer pair advanced to −4.10 | 0 | 116 | 47 | 0 |
| Inclined, separate outer and inner offsets | 0 | 0 | 0 | 0 |

With the inclined design and rounded bezel, lower bounds to the upper and lower shells were 0.468 and 0.442 mm respectively, previously 0.497 and 0.498 mm. All four installed sockets still blocked every sampled path in `apertures`. These are nominal checks. Test mould shrinkage, warped stock and clearance during assembly with actual housings.
