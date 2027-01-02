# NUS-001 control tooling

The [mechanical compiler](../../README.md) generates the case, actuators and [memory cover](../expansion/cover.omg). The [assembly notes](../../../../consoles/n64/hardware/enclosure/console/README.md) describe the switch seats and how the two-piece actuators engage their posts.

| Tool | Responsibility |
| --- | --- |
| [Guides](guides.omg) | Sample the roof, join the two wells, cut the cap and stem profiles, and verify the stepped seats |
| [Finger relief](relief.omg) | Check the inside offset, then section each finished approach |
| [Approach](approach.omg) | Place the shared recess tool in the switch frame and sample the roof at the prescribed stations |
| [Rim](rim_check.omg) | Test actual edges after machining or after STL readback |
| [Facet departure](departure.omg) | Check face inclination and height on both uncut recesses |
| [Actuators](actuators.omg) | Loft the cap and link, form the thumb ridge, engrave the cap, and check the moving envelope |
| [RESET pad](reset_crown.omg) | Set the continuous crown and check its sections before and after engraving |
| [Legends](legends.omg) | Place drafted cuts in the shell, caps and memory cover, then probe the actual finished letter strokes |

## Reference and design choices

[Evan-Amos’s N64-Console-Set photograph](https://commons.wikimedia.org/wiki/File:N64-Console-Set.jpg) ([1600 px rendition](https://github.com/miguel-grz/press-start/blob/main/public/assets/nintendo-64/console-1600.webp)) shows a single arched rib, a short mark ahead of it, two adjacent switch positions, and a one-line mark near the leading edge of the cover. The photograph informs feature layout. It does not establish lettering depth, exact type or measured dimensions. POWER is our reading of the small slider mark. The proposed detents and cap stroke come from [the assembly datums](../../../../consoles/n64/hardware/enclosure/console/nus001_datums.omg).

Compare the installed slider in both detents. The exposed well lies ahead of the crown in the photograph. The former design shortened the power crown to 20.20 mm to provide 7 mm of travel inside the RESET opening. That left only 0.65 mm of nominal overlap at the end of the through slot. The [earlier control model](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/console/n64_console_details.omg) used equal 15.6 × 27.5 mm crowns. We use the current 15.20 × 27.20 mm reset envelope for both crowns, extend the power guide through its full sweep and measure the finger relief from the rear detent. Confirm these dimensions on a physical unit before claiming interchangeability.

The ridge narrows through successive sections in the mould draw direction. Each end drops away from the thumb contact. Check the crest, two flanks and both approaches independently against the local roof camber. The index points lie on the transverse axis of the ridge at each end of travel.

The NOSTALGIA maker mark behind the cartridge opening replaces the previous floating oval. Its 39.60 × 9.20 mm centerline and 4.34 mm lettering are brand design choices. Register the 0.42 mm groove to the actual roof skin, including ten intervals on each long straight. Both the grooves and letter punches have 0.12 mm of lateral draft per millimetre in the draw direction. Probe each groove station and one point per letter after finishing. The design depth is 0.20 mm.

## Rear approach to each control

The two thumb recesses in the [Evan-Amos view](https://commons.wikimedia.org/wiki/File:N64-Console-Set.jpg) and this [second view](https://github.com/KevinDaCruz/antunes-front/blob/c87df4c2bfb15190f00d478a599d624f963086c3/public/products/nintendo-64.webp) end near a common shoulder. The long fade of the former design followed the moving cap. The new [roof field](../../../../consoles/n64/hardware/enclosure/console/n64_console_surface.omg) rounds each approach behind the rear POWER detent. A circular pocket rises continuously from its centre, then rounds into the deck on a 1.25 mm radius. The sag is 2.06 mm across a 9.50 mm radial run. The end of the straight portion is 17.10 mm behind the housing centre. Confirm these design choices on a measured case before tooling.

Compare the uppermost Y of each exported FCAD to the [archived Top conversion](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) in the existing assembly frame. Sample every 2 mm across U = −10…10 and V = 20…30 for POWER or 16…30 for RESET. Reducing the exterior sag from 2.23 to 2.06 mm lowered the RMS difference from 0.320 to 0.275 mm on POWER and 0.539 to 0.472 mm on RESET. A second grid offset 1 mm on both axes within the same bounds improved from 0.308 to 0.267 mm and 0.560 to 0.489 mm. Peak vertical differences on the first grid remain 0.726 and 1.101 mm respectively. The archive is a reduced mesh. These heights include deck camber and guide registration errors. They do not establish the original tooling depth.

For a photographic cross-check, project the old deck on a 1 mm grid in the canted guide frame. Measure from the rear detent, 3.50 mm behind the housing centre for POWER and coincident for RESET. For each row compare the green channel to the row 34 mm back at the same offsets from −15 through +15 mm. Take the largest absolute change among the 31 samples, in 8-bit counts.

| View | POWER at 22 and 24 mm | RESET at 24 and 26 mm |
| --- | --- | --- |
| Evan-Amos, 1600 × 859 | 24, 4 | 41, 5 |
| Second view, 520 × 520 | 9, 4 | 10, 6 |

Treat those changes as clues about the extent of the feature. They also depend on the camera and lighting. Landmark RMS was 9.37 px in the first frame and 2.00 px at 800 × 800 in the second fit. The resulting station uncertainty is several millimetres. Reprojecting the first photo on the earlier quintic roof moves the POWER contrast at 22 mm from 24 to 3 counts without changing a pixel of the source. Neither image establishes pocket depth.

Run `n64_cad_compile console` and inspect both `ramp` records. The 15 and 19 mm probes remain relative to the rear detent. The return is now checked in the fixed housing frame on both sides. Require 0.20–1.20 mm drop at 25 mm and recovery to within 0.25 mm at 27.50 mm and at the old POWER probe 25 mm beyond the detent. At the new 27.50 mm probe the [previous roof](https://github.com/CathedralOS/Nostalgia/blob/1a35b45c/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) retained 0.954 mm at POWER and 0.367 mm at RESET. Both failed recovery. The two drops now measure −0.001 mm at 27.50 mm.

A second check measures **where the side steepens**. At a fixed 19 mm behind each guide centre, measure height above the bottom of the pocket after subtracting the surrounding camber. On each side the first 4 mm must rise by more than 0.25 mm. From 7 to 9 mm the rise must exceed 0.62 mm and beat the rise from 5 to 7 mm by more than 0.04 mm. These bounds distinguish the intended form. They are design checks pending measurement.

The [previous 3 mm flat and 8 mm quintic return](https://github.com/CathedralOS/Nostalgia/blob/a67e9f2f/consoles/n64/hardware/enclosure/console/n64_console_surface.omg) passed the end probes. Its POWER centre rises only 0.148 and 0.154 mm in the first 4 mm. On both sides its steepest interval comes too early. The new four sections rise 0.376–0.378 mm near the centre, 0.574–0.576 mm from 5 to 7 mm and 0.775 mm from 7 to 9 mm.

The [Fabrica section](https://github.com/CathedralOS/Fabrica/blob/d93bb032/source/geometry/solid_kernel/sections/profile.omg) uses tangent circular arcs. The cavity reference follows the same stations with a 9.85 mm run, 2.25 mm sag and 3.50 mm return radius. The exposed return would be too tight for a constant-thickness inside offset. Compare the normals before cutting, then check stock between both surfaces. The full blank has a 1.825 mm separation bound before machining.

## Recess sampling and acceptance

The interior and exterior share sample positions through the offset check. Then cut out the selected exterior patch. The [track](https://github.com/CathedralOS/Fabrica/blob/32cb4e6/source/geometry/solid_kernel/sections/recess_track.omg) has 14 intervals on each straight rail and 36 on the semicircular end. Ten angular steps follow the bowl and six follow the tangent return. Keep the rim and an extra row 1.25 mm beyond it. Use another 1.25 mm beyond the outer row for [patch selection](approach.omg). This gives a 12 mm replacement window radius. The old 11.4 mm window failed to join the [corrected deck](../../../../../consoles/n64/hardware/enclosure/console/README.md#front-rise-and-nose-roll). Join this last row to the retained roof by replacing diagonals only within the connecting annulus. Changes to a single height-error threshold cannot recover that connectivity.

Run `n64_cad_compile console` and inspect the following records for **both** controls. Coordinates in mm use the canted housing frame, with U transverse and V rearward. All tolerances compare the solid to the proposed design.

- `relief` checks every upper face whose centroid is within |U| ≤ 10.50 and V = 0…28. Require height error below 0.030 mm and inclination error at most 3° against the local field gradient. Evaluate the gradient by centred differences at ±0.005 mm. A centroid sample cannot bound departure everywhere inside a face.
- `rim` requires a mesh edge within 0.020 mm of each of 641 points along the 64.045 mm U, including the rail ends. Use `n64_deck_trace --rims build/n64_cad_top.stl` for the same check on the exported upper. The four-pass height refinement in [R31](https://github.com/CathedralOS/Nostalgia/tree/af03198e) met the old height and slope limits but passed only 0 POWER and 4 RESET stations. Both new tracks pass all 641. These are discrete distances to nearby edges, not a proof of continuity or a survey of an original console.
- `ramp` measures finished Y sections at 41 transverse positions spaced by 0.50 mm and 16 rearward positions from 18.25 through 29.50 mm spaced by 0.75 mm. Require more than 1.70 mm of vertical stock and less than 0.075 mm departure at each of the 656 samples per control.
- `lip` makes the same height and stock checks at 176 additional finished sites per control. Take |U| = 8.25, 8.75, 9.25 and 9.75 on both sides of the aperture and V = 2.25…18 in 0.75 mm steps. Compare 132 transverse chord angles with the corresponding angles of the design. The maximum difference must be below atan(0.075 / 0.50).

| Control | Peak blank angle | Peak rear error | Min rear Y span | Peak lip error | Min lip Y span | Peak lip angle error |
| --- | --- | --- | --- | --- | --- | --- |
| POWER | 1.92° | 0.022 mm | 2.210 mm | 0.015 mm | 2.220 mm | 1.68° |
| RESET | 2.13° | 0.019 mm | 2.209 mm | 0.015 mm | 2.222 mm | 1.68° |

Slope and change of slope describe the recess after subtracting deck camber. The Y span does not certify normal thickness, stock between probes or freedom from hidden voids.

The [earlier two rear passes](https://github.com/CathedralOS/Nostalgia/blob/e66270c9/tools/n64_cad_compile/console/controls/relief.omg) passed the ramp probes at 0.041 and 0.047 mm. They left the blank 16.80° and 18.93° off the intended normal at the worst centroids. In a second trial, extending both passes over the full approach and adding two more at 0.009 mm reduced the peak blank height errors to 0.071 and 0.048 mm. Without exchanging diagonals the worst normal errors grew to 58.71° and 49.47°. Long thin triangles crossed the roll even where neighbouring height samples looked good. The inclination check rejects both trials.

## RESET crown

The earlier ring loft filled the centre with a fan and left one chord spanning each straight side. Even on sections designed to be symmetrical, the straight chords missed the deck camber. At V = 0 the cap stood 0.660 mm above the nominal deck at U = −7 mm and 0.580 mm above it at U = +7 mm.

Keep the 0.56 mm height where the roll meets the pad and the 0.89 mm centre height above the nominal deck. The proposed [crown](reset_crown.omg) tapers smoothly with squared distance from the stadium centreline and has zero additional slope on the boundary. The weaker longitudinal curvature is a design choice. Preserve the 48 angular stations of the slot and [split each straight chord](https://github.com/CathedralOS/Fabrica/blob/0bbcaded3aa3755525aa11536f608f0eb3c48e3e/source/geometry/solid_kernel/ops/solid_csg_builder.omg) into nine intervals to follow the deck. Use five cosine-spaced intervals from rim to centre, concentrating stations at the shoulder. This retains the planar footprint and the mating post. The surface is a proposed fit pending physical measurement.

Run `n64_cad_compile controls` and inspect both crown reports. Probe the pad on a 0.50 mm grid through the centre, to within 0.35 mm of the roll. Check 1,225 heights and 2,372 horizontal and longitudinal chords before engraving. Repeat after reduction on 1,099 heights and 2,093 chords outside the lettering envelope. The separate die probes verify the cuts. Require 1.50 mm of stock in Y, height error below 0.025 mm (5% of the roll radius) and chord inclination error below atan(0.025 / 0.50), or 2.86°. Compare angles after subtracting nominal deck camber.

| Loft | Peak error | Peak chord error |
| --- | --- | --- |
| [Original blank](https://github.com/CathedralOS/Nostalgia/blob/e66270c9/tools/n64_cad_compile/console/controls/actuators.omg) | 0.127 mm | 4.49° |
| Rebuilt blank | 0.015 mm | 1.30° |
| Finished RESET | 0.015 mm | 1.30° |

## Previewing engraved controls

The [compiler](../../main.omg) measures ambient access on each moving cap with [Fabrica’s triangle sampler](https://github.com/CathedralOS/Fabrica/blob/0bbcaded3aa3755525aa11536f608f0eb3c48e3e/source/platform/headless/solid/README.md). Use 24 hemisphere directions per corner with a 2.8 mm falloff, matching the controller keys. Each finger rib or letter occludes its own surface. The case stays outside this calculation because its relation to the cap changes during travel.

Compare `reset.png`, `rise.png` and `power.png` from `n64_inspect fascia` against the same geometry exported without the visibility plane. Inspect the stroke floors from above. A low angle can conceal a missing floor shadow behind the drafted sidewalls. FCAD v3 carries one additional byte per welded vertex. The STL and STEP outputs are unchanged.

## Verification

Run `n64_cad_compile controls` to isolate the caps and links. Run `n64_cad_compile console` for the installed motion check, case and lid. The [build instructions](../../README.md#regenerate-and-inspect) cover asset comparison.

- A local secant plane follows the actual triangles beneath each glyph. The two die sections stay parallel and draw along +Y, with 0.12 mm of draft per millimetre of height and 0.20 mm nominal engraving depth. Each cut must remove material without changing the Euler characteristic.
- One interior stroke per die is sampled before cutting and after the final mesh reduction. Require all 32 samples across the four parts, depth between 0.12 and 0.28 mm and at least 1.50 mm of vertical stock at each sample. This measures the local Y span. It does not bound thickness at every contour edge or exclude internal voids.
- Section the ends of each pocket 0.12 mm inside and outside the opening at 32 angles. A standard rounded rectangle left nearly 0.72 mm around the diagonal corners of this 0.45 mm clearance. The [stepped stadium](guides.omg) translates the same semicircular profiles as the cap. Both profiles use 48 angle samples, so their straight segment endpoints fall slightly inside nominal. The radial loss is below 0.018 mm on the pocket. Require the seat height to within 0.06 mm at the inner probe and at least 1.50 mm of rise above the floor at the outer probe. Verify the finished caps at the two ends and two sides. At each site sample the 0.50 mm roll at four insets after removing the nominal deck camber. Three 30° intervals approximate the draw section within 0.018 mm before mesh reduction. The probes distinguish a rolled edge from a flat bevel and reject a shortened crown.
- The capped slider moves 7 mm at 4° yaw and the reset plunger moves down 0.40 mm. The distance between surfaces changes by at most the translation. Fabrica advances by less than the measured separation after reserving 0.10 mm of running clearance. Check for successful arrival at 7.00 mm and 0.40 mm respectively. The last distance printed is the endpoint bound. `controls` does not have a case to test against.
- Check the old link sightline on the centre plane at both detents. Let `v` run from the pocket centre towards the exposed end, in mm. Trace from `v = 40` towards `v = 5.85` at a height `0.50 × (v − 5.85)` above the pocket floor. The former cap let that ray reach the link at `v = 0.85`. Require the installed cap to intercept it before the shell with at least 1.50 mm of material along the ray before the opening. This probes two directions only.
- Inspect the compiled model under oblique light. All marks have the material of their parent surfaces. Verify legibility and minimum tool width on a process coupon before ordering tooling. Adhesive, mould release, fillet radii and finger comfort need physical trials.
