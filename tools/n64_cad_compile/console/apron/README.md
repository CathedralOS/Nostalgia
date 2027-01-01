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

Run [the compiler](../../README.md) in `console` mode for the shell and the print stock. The compiler checks the uncut stock and the finished rebate at its centre and 48 outline stations. The test uses the original shell coordinates along Z and requires more than 1.20 mm of sampled wall. An independent surface separation checks the proposed 0.150 mm bond allowance on the final meshes. The proposed plate stock is 1.10 mm, with 0.25 mm nominal clearance around the outside and a rolled outer edge.

### Panel and registration

The central [apron](../shoulder.omg) follows a continuous draft between the P2 and P3 axes. The same plane shapes the blank and the outside. Its Z coordinate falls 0.110 mm per millimetre of rise, with 0.68 mm reserved along Z for the rebate. Carrying the earlier step through the centre would leave too little stock under a taller plate. The new plate is 43.80 mm wide at nominal midspan, with 6.80 mm of total flare, 24.80 mm nominal height and a 1.80 mm top bow. Machine the floor through X = 0, Y = 46.95, Z = 89.57 with the same slope as the panel.

The [seven-landmark camera](../../../n64_mechanics/landmarks.omg) excludes the plate. The previous 39.80 × 19.40 mm profile left much larger borders than the reference view, especially at the bottom. Camera residuals of about 9 px RMS and the lack of a clean recess on the archived surface preclude using either as calibrated tooling data. These dimensions describe the replacement design.

| Console diagnostic | What it checks |
|---|---|
| `BADGE_STOCK` | 97 additional normal sections on the finished shell. Trace the centre, all corners of a profile 0.03 mm inside the cutter allowance, and the midpoints. The first continuous wall must exceed 1.20 mm. The measured minimum was 1.524 mm. |
| `JOYBUS badge` | Screen each finished two-port housing against the plate. The [plug tests](../../joybus/inspection.omg) also reserve 0.35 mm outside its X extent along all four extraction paths. |
| `TRANSFER_FACE` | Require every finished stroke to lie at least 2.00 mm inside the flat face. Check its contact plane and 0.08 mm dry height within 0.001 mm. The measured minimum inset was 3.869 mm. |

### Print stock

Use `transfer` to regenerate the five film meshes and `build/nus001_jewel.svg` alone. Each path in the SVG represents one colour with even-odd fill for the counters. Preserve the 44 × 22 mm canvas at 1:1. Align the sheet centre with the centre datum of the plate, viewed from the front. Transfer the artwork onto the flat face. The SVG is the print deliverable in the fit export. Only the plate is an STL. The film solids use 0.08 mm dry thickness, an estimate pending measurement. Validate registration, minimum printable details, bond preparation, shrinkage and cure on stock before assembly.

The tests cover nominal geometry. They cannot select an adhesive or prove environmental durability.

## Power indicator

The proposed assembly couples a clear PMMA elbow to a separate neutral grey diffusion moulding. `console` emits `n64_light_pipe` and `n64_diffuser` as STL, faceted STEP and FCAD. Use `LIGHT_PIPE` in the compiler log to find the limiting measurements. The installed parts in the fit archive are `nus001_light_pipe.stl` and `nus001_diffuser.stl`.

1. Polish the clear intake, outlet and 45° miter. Leave the reflecting surface exposed to dry air. Keep adhesive and optical grease off the miter.
2. Insert the 3.60 × 2.35 mm outlet tongue into the diffuser socket from within the assembly. The 3.00 mm engagement leaves 0.15 mm each side for perimeter bonding and a 0.20 mm dry gap across the output window. Fixture both parts parallel during cure. The compiler checks the 4 mm insertion and requires at least 0.10 mm surface separation.
3. Install the CPU board and five of its screws. Leave the front centre screw out. Lower the bonded pair into the **bottom** shell, 6 mm back from its seat, then slide it along +Z. The 8.10 × 2.12 mm nose fits an 8.80 × 2.80 mm aperture at Y = 21.5 mm. Use removable pressure-sensitive pads at the two 13.60 mm wide flange ends. The proposed clearance is 0.260–0.267 mm at 32 stations. The former 14.4 mm flange could foul the post at X = 12 mm during insertion.
4. Install the last centre screw from above, then lower the upper shell. The compiler checks 16 mm of descent followed by 6 mm of insertion, the last 16 mm of shell closure, head envelopes and the roofs of all top-side footprints over the swept region. Nominally the intake sits 0.45 mm above D1. Confirm the gap and diffuser projection with the actual PCB, tape and solder stack.
5. For service, open the shell and remove that centre screw first. Release the pads, slide the indicator back 6 mm and lift it away before removing the board. The exploded view illustrates this order locally. Other parts separate for inspection without a complete collision-checked teardown sequence.

In the Evan-Amos three-quarter view the lamp lies below the seam, about halfway down the front apron. At a width of 1600 pixels, the seam, lamp and lower apron edge are near image rows 529, 554 and 576 at column 924. The chosen height centres the lamp on an approximately 18.5 mm wall. Perspective and a rounded edge make this a placement estimate. Verify it on an original shell.

The unpowered window looks neutral in the [installed reference](../controls/README.md). Its exact resin, tint and transmission are unknown. Use a neutral smoke diffuser for a trial. The unpowered display swatch is `#474A50`, the HEX field for RAL 7024 graphite grey in [ral-colors 1.0.1](https://registry.npmjs.org/ral-colors/-/ral-colors-1.0.1.tgz). The board specifies a [red D1](../../../../consoles/n64/hardware/board/supply.md). Its red display primary feeds both the LED lens and the coupled diffuser, independent of the generic 0603 package's green default. The diffuser is represented by its opaque scattering surface. Measure a real sample for spectrum, brightness and transmission before specifying the material.

The [console pose](../../../../consoles/n64/hardware/enclosure/n64_mesh.omg) moves the switch and enables D1 emission together. The diffuser emits only while the guide is coupled. [Supply tests](../../../n64_mechanics/supply_tests.omg) check both switch detents, the source colour and resolved states during disassembly. The [loaded views](../../../n64_mechanics/README.md) exercise this on the resulting display image.

The optical check traces 25 rays from five positions on D1 through the finished clear solid. It uses refractive indices of 1.00 for air and 1.49 for PMMA. At the dry miter the critical angle is about 42.2°. The lowest sampled margin in sin² incidence above the critical value is 0.037. Each ray must cross the receiving window, with an axial projection through the front opening. Diffusion, spectral losses, angular distribution, flux and brightness remain unverified. The scene approximates clear PMMA by the glass material and the diffusely transmitting ruby output by a solid colour. Emission tracks the power switch on D1 and on the diffuser while assembled. This display state does not simulate optical transport.

Check adhesive compatibility, crazing, cure shrinkage, mold release, tolerances, heat, shock and lifetime on physical stock. The part geometry and optical test are engineering proposals.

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
