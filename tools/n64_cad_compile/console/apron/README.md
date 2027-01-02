# Front plate and power indicator

| Goal | Start here |
|---|---|
| Change the adhesive space, rim or slope | [badge.omg](badge.omg) defines the plate and cutter in one millimetre frame. |
| Change ink paths, layer order or substrate size | [jewel.omg](../../../../consoles/n64/hardware/manufacturing/jewel.omg) owns the print and film outlines. |
| Review stock or make separations | [transfer.omg](transfer.omg) finishes each connected stroke at 0.001 mm and tests all layers together for unresolved face pairs. |
| Trace the indicator from D1 to the apron | [light_pipe.omg](light_pipe.omg) makes the clear elbow and diffuser. [optical_fit.omg](optical_fit.omg) tests both finished solids against the [board](../../../../consoles/n64/hardware/board/supply.md) and two shell halves. |
| Check both ends of the stepped shelf | [returns.omg](returns.omg) refines continuous windows of the original perimeter grid and reports the steepest fold on the exposed return. Use [survey.omg](survey.omg) to detect a groove above either ledge on the finished solid or exported STL. See the [reference dimensions](../../../../consoles/n64/hardware/enclosure/console/README.md#inner-end-of-the-shelf). |
| Change the case interlock | [joint.omg](joint.omg) sets the gap and edge break. See the [closure and sightline budgets](../../../../consoles/n64/hardware/enclosure/console/README.md#front-corner-shoulders). |
| Locate the installed parts | [n64_console_details.omg](../../../../consoles/n64/hardware/enclosure/console/n64_console_details.omg) uses the compiled solids in their assembly coordinates. |

Run [the compiler](../../README.md) in `console` mode for the shell and the print stock. The compiler checks the uncut stock and the finished rebate at its centre and 48 outline stations. The test uses the original shell coordinates along Z and requires more than 1.20 mm of sampled wall. An independent surface separation checks the proposed 0.150 mm bond allowance on the final meshes. The proposed plate stock is 2.00 mm, with a 0.25 mm nominal allowance around the outside and a rolled outer edge.

### Panel and registration

The central [apron](../shoulder.omg) follows a continuous draft between the P2 and P3 axes. Set the flat seat through X = 0, Y = 48.50, Z = 88.87 mm. Z falls 0.073 mm per mm of rise. Add `2.05 − 0.00085 X²` mm in Z to form the bowed outer panel before cutting the pocket. Blend the profile out by the socket axes. The plate is 45.20 mm wide at nominal midspan. Its 26.95 mm high profile has 11 mm of total flare, R6.6 corners and a 2.38 mm quartic bow across the top. The formed part reaches |X| = 24.12 mm and spans Y = 34.14 to 63.51 mm.

The [direct Wesk conversion](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) has openings in the panel. At X = 0 the floor still reads Z = 89.339 and 88.012 mm at Y = 42.125 and 60.125, while the surrounding wall reaches 92.081 and 89.695 at Y = 32.125 and 65.125. Compare additional stations with the [scattered section check](../../axial.omg). It takes the greatest Z on the finished upper and retains the two sides separately. The [oblique camera](../../../n64_mechanics/landmarks.omg) excludes this part from its fit. Inspect `loaded` and `fascia` to review the fitted result. Camera residuals around 9 px RMS and the uncertainty of the archive preclude using either as calibrated tooling data.

For a separate contour check, start at |X| = 12 and step outward in 0.40 mm increments. Read the first Z more than 0.65 mm above the fitted floor at each height, starting at Y = 34.125 and stepping 2 mm through 62.125. The half-width agrees to one station on both sides at 13 of 15 heights. At the lower tangent the replacement reaches 15.60 instead of 12.40–13.20. At Y = 58.125 it reaches 24.00 instead of 24.80–25.20. The upper corners leave room for the plugs. The archive has a rounded transition to the recess, so this threshold depends on the edge treatment.

### Backing and fit

Cutting a 2.05 mm recess into a 2.20 mm blank alone would leave only 0.15 mm of nominal stock at the centre. Fuse a chamfered backing to the inside before cutting. Taper it from 1.40 mm at the seat datum by 0.0075 mm per millimetre of local rise. The first 1.50 mm constant-thickness trial left only about 0.15 mm between the backing and the upper screw tower at X = 12, Z = 82.30. A narrow connecting web would leave two similarly restricted passages. The revised screw at Z = 78.00 retains the taper and leaves room for core access.

Check the passage with a physical sample before selecting a manufacturing process. It opens up again above the backing. Verify wash access and complete resin removal for a print. For moulding, review the undercut, core access, shrinkage, sink and stress around the post. The nominal gaps below exclude process tolerances.

| Console diagnostic | What it checks |
|---|---|
| `BADGE_PROFILE` | 14 sections per side with RMS below 0.20 mm and peak below 0.40 mm. Left and right RMS fell from 0.771 and 0.786 on [the 0.68 mm pocket](https://github.com/CathedralOS/Nostalgia/tree/46e00a0a/consoles/n64/hardware/enclosure/assets) to 0.053 and 0.042 mm. Peak errors fell from 1.362 and 1.407 to 0.098 and 0.079 mm. |
| `BADGE_LAND` | Project the widest plate section into the narrowest cutter section. Require at least 0.20 mm normal to each edge and at least 0.50° of cutter draft. The minimum inset was 0.219 mm and the minimum taper was 0.053 mm in 3.00 mm. |
| `BADGE_BACKING` | Keep the full backing at least 0.30 mm ahead of the [upper post](../fastener_stack.omg) before forming their unions. The Z intervals give 4.648 mm of separation. |
| `BADGE_STOCK` | 97 additional normal sections on the finished shell. Trace the centre, all corners of a profile 0.03 mm inside the cutter allowance, and the midpoints. The first continuous wall must exceed 1.20 mm. The measured minimum was 1.286 mm. |
| `JOYBUS badge` | Screen each finished two-port housing against the plate. The [plug tests](../../joybus/inspection.omg) also reserve 0.35 mm outside its X extent along all four extraction paths. |
| `TRANSFER_FACE` | Require every finished stroke to lie at least 2.00 mm inside the flat face. Check its contact plane and 0.08 mm dry height within 0.001 mm. The measured minimum inset was 5.362 mm. |

### Print stock

Use `transfer` to regenerate the five film meshes and `build/nus001_jewel.svg` alone. Each path in the SVG represents one colour with even-odd fill for the counters. Preserve the 44 × 22 mm canvas at 1:1. Align the sheet centre with the centre datum of the plate, viewed from the front. Transfer the artwork onto the flat face. The SVG is the print deliverable in the fit export. Only the plate is an STL. The film solids use 0.08 mm dry thickness, an estimate pending measurement. Validate registration, minimum printable details, bond preparation, shrinkage and cure on stock before assembly.

The tests cover nominal geometry. They cannot select an adhesive or prove environmental durability.

## Power indicator

The proposed assembly couples a clear PMMA elbow to a separate neutral grey diffusion moulding. `console` emits `n64_light_pipe` and `n64_diffuser` as STL, faceted STEP and FCAD. Use `LIGHT_PIPE` in the compiler log to find the limiting measurements. The installed parts in the fit archive are `nus001_light_pipe.stl` and `nus001_diffuser.stl`.

1. Polish the clear intake, outlet and 45° miter. Leave the reflecting surface exposed to dry air. Keep adhesive and optical grease off the miter.
2. Insert the 3.60 × 2.35 mm outlet tongue into the diffuser socket from within the assembly. The 3.00 mm engagement leaves 0.15 mm each side for perimeter bonding and a 0.20 mm dry gap across the output window. Fixture both parts parallel during cure. The compiler checks the 4 mm insertion and requires at least 0.10 mm surface separation.
3. Install the CPU board and five of its screws. Leave the front centre screw out. Lower the bonded pair into the **bottom** shell, 6 mm back from its seat, then slide it along +Z. The 10.00 × 1.82 mm nose fits an 11.20 × 2.35 mm elliptical throat at Y = 20.85 mm. Use removable pressure-sensitive strips across the 13.60 × 4.40 mm flange above and below the opening. The nominal gap is 0.279–0.293 mm at 32 stations across |X| = 0.45–2.85 and 1.40–1.85 mm from the centre height. The former 14.4 mm flange could foul the post at X = 12 mm during insertion.
4. Install the last centre screw from above, then lower the upper shell. The compiler checks 16 mm of descent followed by 6 mm of insertion, the last 16 mm of shell closure, head envelopes and the roofs of all top-side footprints over the swept region. The intake at Y = 17.80 sits 0.415 mm above D1 on its [raised lands](../../../../consoles/n64/hardware/board/supply.md#power-indicator). The earlier 0.45 gap omitted top copper. Confirm the gap and diffuser projection with the actual PCB, tape and solder stack.
5. For service, open the shell and remove that centre screw first. Release the pads, slide the indicator back 6 mm and lift it away before removing the board. The exploded view illustrates this order locally. Other parts separate for inspection without a complete collision-checked teardown sequence.

In the Evan-Amos three-quarter view the lamp lies below the seam, about halfway down the front apron. At a width of 1600 pixels, the seam, lamp and lower apron edge are near image rows 529, 554 and 576 at column 924. The chosen height centres the lamp on an approximately 18.5 mm wall. Perspective and a rounded edge make this a placement estimate. Verify it on an original shell.

The unpowered window looks neutral in the [installed reference](../controls/README.md). Its exact resin, tint and transmission are unknown. Use a neutral smoke diffuser for a trial. The unpowered display swatch is `#474A50`, the HEX field for RAL 7024 graphite grey in [ral-colors 1.0.1](https://registry.npmjs.org/ral-colors/-/ral-colors-1.0.1.tgz). The board specifies a [red D1](../../../../consoles/n64/hardware/board/supply.md). Its red display primary feeds both the LED lens and the coupled diffuser, independent of the generic 0603 package's green default. The diffuser is represented by its opaque scattering surface. Measure a real sample for spectrum, brightness and transmission before specifying the material.

The [console pose](../../../../consoles/n64/hardware/enclosure/n64_mesh.omg) moves the switch and enables D1 emission together. The diffuser emits only while the guide is coupled. [Supply tests](../../../n64_mechanics/supply_tests.omg) check both switch detents, the source colour and resolved states during disassembly. The [loaded views](../../../n64_mechanics/README.md) exercise this on the resulting display image.

The optical check traces 25 rays from five positions on D1 through the finished clear solid. It uses refractive indices of 1.00 for air and 1.49 for PMMA. At the dry miter the critical angle is about 42.2°. The lowest sampled margin in sin² incidence above the critical value is 0.037. Each ray must cross the receiving window, with an axial projection through the front opening. Diffusion, spectral losses, angular distribution, flux and brightness remain unverified. The scene approximates clear PMMA by the glass material and the diffusely transmitting ruby output by a solid colour. Emission tracks the power switch on D1 and on the diffuser while assembled. This display state does not simulate optical transport.

Check adhesive compatibility, crazing, cure shrinkage, mold release, tolerances, heat, shock and lifetime on physical stock. The part geometry and optical test are engineering proposals.

### Window sections

On the [archived lower](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_bottom_asset.omg), cast along Z ahead of Z = 73. Keep the first and last Y with no material on a 0.05 mm grid. The empty interval bounds the clear opening through the whole wall. The asymmetry includes coarse, uncalibrated facets. Preserve the separate readings.

| Absolute X (mm) | Left clear Y (mm) | Right clear Y (mm) |
| ---: | ---: | ---: |
| 0 | 19.70–21.80 | 19.70–21.80 |
| 2.4 | 19.60–21.45 | 20.00–22.10 |
| 4.0 | 19.80–21.20 | 20.30–21.75 |
| 4.8 | 20.35–21.10 | 20.45–21.25 |
| 5.2 | 20.60–21.00 | 20.55–21.05 |

The outer rim in a separate frontal view spans about 76 × 19 pixels at a port width of about 142 pixels. With a nominal 21.6 mm rim this suggests roughly 11.6 × 2.9 mm. Perspective, port variant, pixel selection and the uncertain inner edge limit this estimate. The previous 8.8 mm rounded rectangle was too short, flat through the middle and 0.65 mm higher. Use a [common ellipse](light_pipe.omg) at 48 angular stations for the bore, lead, diffuser and flange. The break starts at Z = 91.70. The front surface at Z ≈ 92.10–92.14 leaves an opening of about 12.0 × 3.2 mm. The left and right limits on the archived opening do not establish the bevel angle.

The [finished check](optical_fit.omg) takes the first entering face in each direction from inside the cut at Z = 90.40. Compare both sides with the bilateral mean centres and half heights above. Require less than 0.20 mm centre error and 0.25 mm half-height error. At Y = 20.75 require each half-width to be 5.2–5.8 mm here and 5.7–6.3 mm at Z = 92.06, gaining 0.25–0.55 mm. The old aperture fails even though its own guide passes optical and insertion checks. These thresholds are design comparisons. Recheck the rendered rim, including the powered and disconnected states, and measure a donor before specifying tolerances.

The first 6 mm high mounting flange reached the 0.12 mm insertion limit at 5.975 mm of travel. The 4.40 mm high flange with upper and lower bonding strips reaches the full 6.00 mm. The final surface separation bound is 0.257 mm. Keep the strips off the nose and verify bond strength, peel access and local compression on the actual materials.

## Front pedestals

The [profile](../shoulder.omg) carries an inclined shelf from the lower perimeter through the drafted upper wall. Use [the section notes](../../../../consoles/n64/hardware/enclosure/console/README.md#inner-end-of-the-shelf) to locate the cuts and the two cases of outward recovery. Recheck either a compiled upper or an earlier anonymous STL in the assembly frame, in millimetres.

```sh
omega build --offline --build-dir build/trace tools/n64_cad_compile/trace_build.omg
build/trace/n64_deck_trace --shelf build/n64_cad_top.stl
```

| Diagnostic | Inspect |
| --- | --- |
| `SHELF` | The old wall flared outward by 7.530 mm between the shelf and roof. Check both sides and the front for outward travel. |
| `SHELF_Z` | A flat ledge can pass the preceding check. Inspect RMS and peak deviations from 46 archived forward sections at each of five heights. |
| `SHELF_PROFILE` | Compare all 1,288 [archived readings](pedestal_reference.omg). Review the largest Z discrepancy at constant height as well as the two point-to-segment distances. |
| `SHELF_PULL` | Look inside the shelf tip as well as outside. The early sloping profile had 0.570 mm of reverse travel on the inner face. Check winding and coverage if the result is incomplete. |

Use `console` for the radial cuts, minimum stock, offsets and assembly. `APRON_RETURN` checks adjacent faces in the specified volume. `REFINED_RETURN` follows every face touched by the two subdivision passes and checks the turn into its neighbours even beyond that volume. The trace checks the supplied surface and assumes a correctly wound upper. It cannot qualify draft or thickness on other surfaces.
