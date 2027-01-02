# NUS-001 control tooling

The [mechanical compiler](../../README.md) generates the case, actuators and [memory cover](../expansion/cover.omg). The [assembly notes](../../../../consoles/n64/hardware/enclosure/console/README.md) describe the switch seats and how the two-piece actuators engage their posts.

| Tool | Responsibility |
| --- | --- |
| [Registration](axis.omg) | Share the [housing locations](../../../../consoles/n64/hardware/enclosure/console/nus001_datums.omg) among seats, guide tools, caps and legends |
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

Compare the installed slider in both detents. The exposed well lies ahead of the crown in the photograph. The former design shortened the power crown to 20.20 mm to provide 7 mm of travel inside the RESET opening. That left only 0.65 mm of nominal overlap at the end of the through slot. The [earlier control model](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/console/n64_console_details.omg) used equal 15.6 × 27.5 mm crowns. The previous 15.20 × 27.20 mm crowns moved in slots 16.10 mm wide. The POWER stroke was 7.00 mm, giving opening lengths 35.10 and 28.10 mm. Those dimensions failed the independent plan checks below.

The ridge narrows through successive sections in the mould draw direction. Each end drops away from the thumb contact. Check the crest, two flanks and both approaches independently against the local roof camber. The index points lie on the transverse axis of the ridge at each end of travel.

The NOSTALGIA maker mark behind the cartridge opening replaces the previous floating oval. Its 39.60 × 9.20 mm centerline and 4.34 mm lettering are brand design choices. Register the 0.42 mm groove to the actual roof skin, including ten intervals on each long straight. Both the grooves and letter punches have 0.12 mm of lateral draft per millimetre in the draw direction. Probe each groove station and one point per letter after finishing. The design depth is 0.20 mm.

### Opening registration

Use the [Wesk Top.stl conversion](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) as a dimensional witness. The exported FCAD v1 has 36,276 triangles, with unknown local reduction error. Keep the original assembly frame. For the **survey only**, use the former housing centres (X, Z) = (−63.0, 57.8) and (+63.2, 57.8) and 4° splay. With U outboard, V rearward and C equal to the magnitude of the centre X coordinate, sample the uppermost Y at |X| = C + U cos(4°) + V sin(4°), Z = 57.8 + U sin(4°) − V cos(4°). Use 0.125 mm intervals. Locate each threshold crossing halfway between the samples that bracket it.

* For each of 41 rows V = −5…5 every 0.25 mm, use Y < 54.9 − 0.215 U for POWER's sloping floor and Y < 51 for RESET. The mean edge pairs in |X| are 54.735…72.138 and 54.926…72.298 mm. Moving those thresholds by ±0.5 and ±2 mm gives width ranges 17.327…17.655 and 17.269…17.470 mm. Fitted centreline yaw stays within 0.51° of straight ahead.
* Use 21 lines U = −1.25…1.25 every 0.125 mm at Y < 54 and Y < 51. The mean ends along V are −15.438…19.092 and −15.491…14.920 mm. The two noses nearly coincide. Vary the POWER threshold from 53.8 to 54.6 and RESET from 49 to 53 to obtain lengths 34.46…35.02 and 30.286…30.518 mm.

Choose an axial 17.40 mm opening, 34.60 long at X −63.45, Z 55.95 and 30.40 long at X +63.60, Z 58.10. Their front ends lie at Z 73.25 and 73.30. With a proposed 0.45 mm edge clearance and equal 16.50 × 29.50 mm crowns this implies 4.20 mm travel for the slider. The switches and their actual travel need physical measurement. See [post fit](../../../../consoles/n64/hardware/enclosure/console/README.md#power-and-reset) for the effect on the board.

Check the depth separately. At survey U = 0, V = −12 and +12 mm, the archive gives Y = 52.18 and 52.61 on POWER and 43.56 and 43.50 on RESET. Some nearby vertical lines miss the archive altogether. The proposed flat guide floors sit at Y = 50.15. The printed guide captures a stem and flange above the board, with a different underside and through slot. Verify the bearing stack and openings on a physical assembly before attempting interchange.

For a plan cross-check, collect both transverse crossings within U ±12.5 at V −14…17.5 for POWER and −14…13.5 for RESET, every 0.25 mm. Also collect both longitudinal crossings within V −18.5…20.25 at U −4…4 every 0.25 mm. Use Y < 54.5 − 0.215 U and Y < 51 respectively. Compare to each drawing's stadium using distance to its straight centre segment minus the radius. These are fit residuals against the same archive.

| Opening | Points | Prior RMS / peak | Axial RMS / peak |
| --- | --- | --- | --- |
| POWER | 320 | 1.164 / 2.243 mm | 0.131 / 0.376 mm |
| RESET | 288 | 1.008 / 2.159 mm | 0.076 / 0.358 mm |

## Rear approach to each control

The two thumb recesses in the [Evan-Amos view](https://commons.wikimedia.org/wiki/File:N64-Console-Set.jpg) and this [second view](https://github.com/KevinDaCruz/antunes-front/blob/c87df4c2bfb15190f00d478a599d624f963086c3/public/products/nintendo-64.webp) end near the shoulder. The long fade of the former design followed the moving cap. The new [roof field](../../../../consoles/n64/hardware/enclosure/console/n64_console_surface.omg) rounds each approach from its own fixed housing centre. A circular pocket rises continuously from its centre, then rounds into the deck on a 1.25 mm radius. The radial run is 9.50 mm. Use a 1.96 mm sag at POWER and 1.74 mm at RESET. End the straight rails 17.10 mm behind the POWER housing centre and 18.20 mm behind RESET. Confirm these design choices on a measured case before tooling.

In the original survey frame above, compare the uppermost Y of each exported FCAD to the [archived Top conversion](https://github.com/CathedralOS/Nostalgia/blob/465c0294/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) in the existing assembly frame. Sample every 2 mm across U = −10…10 and V = 20…30 for POWER or 16…30 for RESET. Reducing the exterior sag from 2.23 to 2.06 mm lowered the RMS difference from 0.320 to 0.275 mm on POWER and 0.539 to 0.472 mm on RESET. A second grid offset 1 mm on both axes within the same bounds improved from 0.308 to 0.267 mm and 0.560 to 0.489 mm. Peak vertical differences on that former design were 0.726 and 1.101 mm respectively. The archive is a reduced mesh. These heights include deck camber and guide registration errors. They do not establish the original tooling depth.

The upper transition to the pitched wing originally started at |X| = 44 mm near the control noses. This lowered the surrounding roof too early. Start it at 60 mm and finish at 76 mm in front, keeping the existing 60…81 mm interval at Z ≤ 21 and interpolating over 20 mm in Z. To check this choice, use U −13…13 every 1 mm at V = −21, −19, 30, 32 and 34, plus U ±13 at V −16…26 every 2 mm. Across those 179 exterior sites per side, RMS for POWER and RESET changed from 0.235 and 0.351 to 0.167 and 0.216 mm.

The [pre-axial export](https://github.com/CathedralOS/Nostalgia/blob/5c77bc7f/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) used the 2.06 mm sag. Keep the survey frame and sample locations fixed across both exports. The first axial guide (2.00 mm sag and 17.10 mm rails on both sides) reached farther back at POWER, increasing vertical RMS despite lower peaks. The mechanical profile bounds still apply.

| Approach | Points | Prior RMS / peak | Revised RMS / peak |
| --- | --- | --- | --- |
| POWER | 66 | 0.275 / 0.726 mm | 0.314 / 0.649 mm |
| POWER offset grid | 50 | 0.267 / 0.669 mm | 0.334 / 0.652 mm |
| RESET | 88 | 0.472 / 1.101 mm | 0.298 / 0.743 mm |
| RESET offset grid | 70 | 0.489 / 1.061 mm | 0.303 / 0.715 mm |

### Compare the end turns

The two openings have different lengths. Giving them identical rails put the strongest return on RESET 1.625 mm forward of its witness even though the drawing checks passed. Use the axial housing frames above. Take the uppermost Y in mm and keep each side fixed to its assembly coordinates. Compare the direct conversion with the anonymous `n64_cad_top.stl` export. Round the sampled heights to 0.001 mm.

* On the centreline find the greatest height above a 4 mm chord. Use centres at V = 20…30 every 0.125 mm. Compare Z at this bend and the peak slope angle over a 1 mm chord at the same centres. These slopes include the pitch of the deck.
* At U = −12…12 every 2 mm, use V = 18…29 for POWER and V = 16…29 for RESET every 1 mm. These grids avoid the open guide and bearing floors. At each witness use [Fabrica proximity](https://github.com/CathedralOS/Fabrica/blob/9870c1e/source/geometry/solid_kernel/relations/proximity.omg) to find the unsigned 3D distance from the archived point to the closest finished triangle. Require a valid result on the exterior. The smallest Y component of the selected normals was above 0.79 in both exports.

| Control | Form | Bend Z, mm | Peak angle | Height above chord, mm | Distance RMS / peak, mm |
|---|---|---:|---:|---:|---|
| POWER | Direct conversion | 29.950 | 14.9° | 0.210 | — |
| POWER | First axial | 29.575 | 24.9° | 0.362 | 0.272 / 0.639 |
| POWER | Revised | 29.575 | 24.5° | 0.355 | 0.261 / 0.607 |
| RESET | Direct conversion | 30.100 | 15.8° | 0.230 | — |
| RESET | First axial | 31.725 | 24.6° | 0.359 | 0.271 / 0.709 |
| RESET | Revised | 30.600 | 22.0° | 0.313 | 0.237 / 0.544 |

The revision shortens the POWER depth slightly and moves the RESET bend toward the shoulder. Both turns still rise more abruptly than the archived sections. Preserving the switch clearance checks constrains reductions in depth. For example, on the current POWER rail a 1.90 mm sag gives about 1.33 mm drop at V = 22.25, below the 1.35 mm minimum. Survey a complete original with the buttons removed before changing these limits.

For a photographic cross-check, project the old deck on a 1 mm grid in the canted guide frame. Measure from the rear detent, 3.50 mm behind the housing centre for POWER and coincident for RESET. For each row compare the green channel to the row 34 mm back at the same offsets from −15 through +15 mm. Take the largest absolute change among the 31 samples, in 8-bit counts.

| View | POWER at 22 and 24 mm | RESET at 24 and 26 mm |
| --- | --- | --- |
| Evan-Amos, 1600 × 859 | 24, 4 | 41, 5 |
| Second view, 520 × 520 | 9, 4 | 10, 6 |

Treat those changes as clues about the extent of the feature. They also depend on the camera and lighting. Landmark RMS was 9.37 px in the first frame and 2.00 px at 800 × 800 in the second fit. The resulting station uncertainty is several millimetres. Reprojecting the first photo on the earlier quintic roof moves the POWER contrast at 22 mm from 24 to 3 counts without changing a pixel of the source. Neither image establishes pocket depth.

Run `n64_cad_compile console` and inspect both `ramp` records. Probe 0.95 and 4.95 mm behind the opening, preserving the previous offsets from the rear edge. The former 15 mm station lies 0.20 mm inside the longer crown opening. Require drops of 1.70…2.50 mm and 1.35…2.20 mm respectively. The return is now checked in the fixed housing frame on both sides. Require 0.20–1.20 mm drop at 25 mm and recovery to within 0.25 mm at 27.50 mm and at the old POWER probe 25 mm beyond the detent. At the new 27.50 mm probe the [previous roof](https://github.com/CathedralOS/Nostalgia/blob/1a35b45c/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) retained 0.954 mm at POWER and 0.367 mm at RESET. Both failed recovery. At 27.50 mm the revised drops are 0.000 mm on POWER and 0.017 mm on RESET.

A second check measures **where the side steepens**. At a fixed 19 mm behind each guide centre, measure height above the bottom of the pocket after subtracting the surrounding camber. On each side the first 4 mm must rise by more than 0.25 mm. From 7 to 9 mm the rise must exceed 0.62 mm and beat the rise from 5 to 7 mm by more than 0.04 mm. These bounds distinguish the intended form. They are design checks pending measurement.

The [previous 3 mm flat and 8 mm quintic return](https://github.com/CathedralOS/Nostalgia/blob/a67e9f2f/consoles/n64/hardware/enclosure/console/n64_console_surface.omg) passed the end probes. Its POWER centre rises only 0.148 and 0.154 mm in the first 4 mm. On both sides its steepest interval comes too early. The four sections now rise 0.317–0.359 mm at the centre, 0.483–0.548 mm from 5 to 7 mm and 0.654–0.737 mm from 7 to 9 mm.

The [Fabrica section](https://github.com/CathedralOS/Fabrica/blob/d93bb032/source/geometry/solid_kernel/sections/profile.omg) uses tangent circular arcs. The cavity reference follows the same stations with a 9.85 mm run, 2.25 mm sag and 4.50 mm return radius. The exposed return would be too tight for a constant-thickness inside offset. Compare the normals before cutting, then check stock between both surfaces. The full blank has a 1.825 mm separation bound before machining.

## Recess sampling and acceptance

A height-based split before offsetting folded the POWER cavity at X −54.12, Y 55.94, Z 36.60. Increasing the inner return from 3.50 to 4.50 mm alone left one unresolved pair. Use the regular [Fabrica track](https://github.com/CathedralOS/Fabrica/blob/32cb4e6/source/geometry/solid_kernel/sections/recess_track.omg) before offsetting. Both skins share the core tool's pattern of 10 intervals per rail, 24 on the half circle, six on the bowl and three on the roll. Project each onto its own height field. Require both sets of normals to retain orientation after offset and retain at least 1.80 mm between skins. Then replace the exterior patch for the tighter roll. The exterior grid has 14 intervals on each straight rail and 36 on the semicircular end. Ten angular steps follow the bowl and six follow the tangent return. Keep the rim and an extra row 1.25 mm beyond it. Use another 1.25 mm beyond the outer row for [patch selection](approach.omg). This gives a 12 mm replacement window radius. The old 11.4 mm window failed to join the [corrected deck](../../../../../consoles/n64/hardware/enclosure/console/README.md#front-rise-and-nose-roll). Join this last row to the retained roof by replacing diagonals only within the connecting annulus. Changes to a single height-error threshold cannot recover that connectivity. Outside the 9.50 mm rim, two midpoint passes with 0.014 mm triggers refine the adjoining deck. Keep a 0.50 mm guard around the rim to avoid moving its edges.

Run `n64_cad_compile console` and inspect the following records for **both** controls. Coordinates in mm use the new axial housing frame, with U toward +X and V rearward. All tolerances compare the solid to the proposed design.

- `relief` checks every upper face whose centroid is within |U| ≤ 10.50 and V = 0…28. Require height error below 0.030 mm and inclination error at most 3° against the local field gradient. Evaluate the gradient by centred differences at ±0.005 mm. A centroid sample cannot bound departure everywhere inside a face.
- `rim` requires a mesh edge within 0.020 mm of each of 641 points along the U, including the rail ends. Its length is 64.045 mm for POWER and 66.245 mm for RESET. Use `n64_deck_trace --rims build/n64_cad_top.stl` for the same check on the exported upper. The four-pass height refinement in [R31](https://github.com/CathedralOS/Nostalgia/tree/af03198e) met the old height and slope limits but passed only 0 POWER and 4 RESET stations. Both new tracks pass all 641. These are discrete distances to nearby edges, not a proof of continuity or a survey of an original console.
- `opening` uses 96 circular and 32 straight wall samples at Y = 51 mm, above the 50.15 mm seat and below the lowest approach. Use the drawing in [rim_check](rim_check.omg) and require a nearest triangle within 0.020 mm at every sample. A 7.5° chord on an 8.70 mm radius loses 0.01863 mm. The [former seats](https://github.com/CathedralOS/Nostalgia/blob/5c77bc7f/tools/n64_cad_compile/console/controls/guides.omg) used a narrower guide and splayed axes. The earlier 4° STL missed by 1.088 and 1.094 mm. Both axial openings peak at 0.019 mm on STL readback.
- `ramp` measures finished Y sections at 41 transverse positions spaced by 0.50 mm and 16 rearward positions from 18.25 through 29.50 mm spaced by 0.75 mm. Require more than 1.70 mm of vertical stock and less than 0.075 mm departure at each of the 656 samples per control.
- `lip` makes the same height and stock checks at 176 additional finished sites per control. Take |U| = 8.90, 9.40, 9.90 and 10.40 on both sides of the aperture, retaining the initial 0.20 mm offset from the new wall, and V = 2.25…18 in 0.75 mm steps. Compare 132 transverse chord angles with the corresponding angles of the design. The maximum difference must be below atan(0.075 / 0.50).

| Control | Peak blank angle | Peak rear error | Min rear Y span | Peak lip error | Min lip Y span | Peak lip angle error |
| --- | --- | --- | --- | --- | --- | --- |
| POWER | 1.82° | 0.030 mm | 2.180 mm | 0.008 mm | 2.180 mm | 0.87° |
| RESET | 1.98° | 0.012 mm | 2.185 mm | 0.011 mm | 2.187 mm | 1.29° |

Slope and change of slope describe the recess after subtracting deck camber. The Y span does not certify normal thickness, stock between probes or freedom from hidden voids.

The [earlier two rear passes](https://github.com/CathedralOS/Nostalgia/blob/e66270c9/tools/n64_cad_compile/console/controls/relief.omg) passed the ramp probes at 0.041 and 0.047 mm. They left the blank 16.80° and 18.93° off the intended normal at the worst centroids. In a second trial, extending both passes over the full approach and adding two more at 0.009 mm reduced the peak blank height errors to 0.071 and 0.048 mm. Without exchanging diagonals the worst normal errors grew to 58.71° and 49.47°. Long thin triangles crossed the roll even where neighbouring height samples looked good. The inclination check rejects both trials.

## RESET crown

The earlier ring loft filled the centre with a fan and left one chord spanning each straight side. Even on sections designed to be symmetrical, the straight chords missed the deck camber. At V = 0 the cap stood 0.660 mm above the nominal deck at U = −7 mm and 0.580 mm above it at U = +7 mm.

Keep the 0.56 mm height where the roll meets the pad and the 0.89 mm centre height above the nominal deck. The proposed [crown](reset_crown.omg) tapers smoothly with squared distance from the stadium centreline and has zero additional slope on the boundary. The weaker longitudinal curvature is a design choice. Preserve the 48 angular stations of the slot and [split each straight chord](https://github.com/CathedralOS/Fabrica/blob/0bbcaded3aa3755525aa11536f608f0eb3c48e3e/source/geometry/solid_kernel/ops/solid_csg_builder.omg) into nine intervals to follow the deck. Use five cosine-spaced intervals from rim to centre, concentrating stations at the shoulder. This retains the planar footprint and the mating post. The surface is a proposed fit pending physical measurement.

Run `n64_cad_compile controls` and inspect both crown reports. Probe the pad on a 0.50 mm grid through the centre, to within 0.35 mm of the roll. Check 1,225 heights and 2,372 horizontal and longitudinal chords before engraving. Repeat after reduction on 1,099 heights and 2,093 chords outside the lettering envelope. The separate die probes verify the cuts. Require 1.50 mm of stock in Y, height error below 0.025 mm (5% of the roll radius) and chord inclination error below atan(0.025 / 0.50), or 2.86°. Compare angles after subtracting nominal deck camber.

| Loft | Peak error | Peak chord error |
| --- | --- | --- |
| [Original blank](https://github.com/CathedralOS/Nostalgia/blob/e66270c9/tools/n64_cad_compile/console/controls/actuators.omg) | 0.127 mm | 4.49° |
| Rebuilt blank | 0.020 mm | 1.57° |
| Finished RESET | 0.020 mm | 1.57° |

## Previewing engraved controls

The [compiler](../../main.omg) measures ambient access on each moving cap with [Fabrica’s triangle sampler](https://github.com/CathedralOS/Fabrica/blob/0bbcaded3aa3755525aa11536f608f0eb3c48e3e/source/platform/headless/solid/README.md). Use 24 hemisphere directions per corner with a 2.8 mm falloff, matching the controller keys. Each finger rib or letter occludes its own surface. The case stays outside this calculation because its relation to the cap changes during travel.

Compare `reset.png`, `rise.png` and `power.png` from `n64_inspect fascia` against the same geometry exported without the visibility plane. Inspect the stroke floors from above. A low angle can conceal a missing floor shadow behind the drafted sidewalls. FCAD v3 carries one additional byte per welded vertex. The STL and STEP outputs are unchanged.

## Verification

Run `n64_cad_compile controls` to isolate the caps and links. Run `n64_cad_compile console` for the installed motion check, case and lid. The [build instructions](../../README.md#regenerate-and-inspect) cover asset comparison.

- A local secant plane follows the actual triangles beneath each glyph. The two die sections stay parallel and draw along +Y, with 0.12 mm of draft per millimetre of height and 0.20 mm nominal engraving depth. Each cut must remove material without changing the Euler characteristic.
- One interior stroke per die is sampled before cutting and after the final mesh reduction. Require all 32 samples across the four parts, depth between 0.12 and 0.28 mm and at least 1.50 mm of vertical stock at each sample. This measures the local Y span. It does not bound thickness at every contour edge or exclude internal voids.
- Section the ends of each pocket 0.12 mm inside and outside the opening at 32 angles. A standard rounded rectangle left nearly 0.72 mm around the diagonal corners of this 0.45 mm clearance. The [stepped stadium](guides.omg) translates the same semicircular profiles as the cap. Both profiles use 48 angle samples, so their straight segment endpoints fall slightly inside nominal. The radial loss is below 0.019 mm on the pocket. Require the seat height to within 0.06 mm at the inner probe and at least 1.50 mm of rise above the floor at the outer probe. Verify the finished caps at the two ends and two sides. At each site sample the 0.50 mm roll at four insets after removing the nominal deck camber. Three 30° intervals approximate the draw section within 0.018 mm before mesh reduction. The probes distinguish a rolled edge from a flat bevel and reject a shortened crown.
- Keep each cap and link together at the nominal assembly position. Check at least 0.10 mm separation across the empty bond gap in both `controls` and `console`. The nominal radial allowance is 0.15 mm. Measure material and bond properties on test coupons.
- The capped slider moves 4.20 mm along Z and the reset plunger moves down 0.40 mm. In `console`, retain the finished upper while checking each cap and each retaining flange through that same stroke. The distance between surfaces changes by at most the translation. Fabrica advances by less than the measured separation after reserving 0.10 mm of running clearance. Check for successful arrival at 4.20 mm and 0.40 mm respectively. The last distance printed is the endpoint bound. `controls` does not have a case to test against.
- Check the old link sightline on the centre plane at both detents. Let `v` run from the pocket centre towards the exposed end, in mm. Trace from `v = 40` towards `v = 5.85` at a height `0.50 × (v − 5.85)` above the pocket floor. The former short cap let that ray reach the link at `v = 0.85`. Require the installed cap to intercept it before the shell with at least 1.50 mm of material along the ray before the opening. This probes two directions only. The revised cap gives a 6.577 mm chord from each end.
- Run the [supply tests](../../../n64_mechanics/supply_tests.omg) against the installed FCAD links. Check the two driven walls, 0.40 mm free play opposite contact, 0.25 mm clearance above SW1, the SW2 post face and 0.20 mm behind each cap stem. These are distances at six design points per link. A separate scene test checks that the posts and caps reach the specified detents.
- Inspect the compiled model under oblique light. All marks have the material of their parent surfaces. Verify legibility and minimum tool width on a process coupon before ordering tooling. Adhesive, mould release, fillet radii and finger comfort need physical trials.
