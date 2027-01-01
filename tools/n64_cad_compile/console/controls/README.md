# NUS-001 control tooling

The [mechanical compiler](../../README.md) generates the case, actuators and [memory cover](../expansion/cover.omg). The [assembly notes](../../../../consoles/n64/hardware/enclosure/console/README.md) describe the switch seats and how the two-piece actuators engage their posts.

| Tool | Responsibility |
| --- | --- |
| [Guides](guides.omg) | Sample the roof, join the two wells, cut the cap and stem profiles, and verify the stepped seats |
| [Finger relief](relief.omg) | Refine shared edges of the roof before offsetting and section each finished approach |
| [Actuators](actuators.omg) | Loft the cap and link, form the thumb ridge, engrave the cap, and check the moving envelope |
| [Legends](legends.omg) | Place drafted cuts in the shell, caps and memory cover, then probe the actual finished letter strokes |

## Reference and design choices

[Evan-Amos’s N64-Console-Set photograph](https://commons.wikimedia.org/wiki/File:N64-Console-Set.jpg) ([1600 px rendition](https://github.com/miguel-grz/press-start/blob/main/public/assets/nintendo-64/console-1600.webp)) shows a single arched rib, a short mark ahead of it, two adjacent switch positions, and a one-line mark near the leading edge of the cover. The photograph informs feature layout. It does not establish lettering depth, exact type or measured dimensions. POWER is our reading of the small slider mark. The proposed detents and cap stroke come from [the assembly datums](../../../../consoles/n64/hardware/enclosure/console/nus001_datums.omg).

Compare the installed slider in both detents. The exposed well lies ahead of the crown in the photograph. The former design shortened the power crown to 20.20 mm to provide 7 mm of travel inside the RESET opening. That left only 0.65 mm of nominal overlap at the end of the through slot. The [earlier control model](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/console/n64_console_details.omg) used equal 15.6 × 27.5 mm crowns. We use the current 15.20 × 27.20 mm reset envelope for both crowns, extend the power guide through its full sweep and measure the finger relief from the rear detent. Confirm these dimensions on a physical unit before claiming interchangeability.

The ridge narrows through successive sections in the mould draw direction. Each end drops away from the thumb contact. Check the crest, two flanks and both approaches independently against the local roof camber. The index points lie on the transverse axis of the ridge at each end of travel.

The NOSTALGIA maker mark behind the cartridge opening replaces the previous floating oval. Its 39.60 × 9.20 mm centerline and 4.34 mm lettering are brand design choices. Register the 0.42 mm groove to the actual roof skin, including ten intervals on each long straight. Both the grooves and letter punches have 0.12 mm of lateral draft per millimetre in the draw direction. Probe each groove station and one point per letter after finishing. The design depth is 0.20 mm.

## Rear approach to each control

The two thumb recesses in the [Evan-Amos view](https://commons.wikimedia.org/wiki/File:N64-Console-Set.jpg) and this [second view](https://github.com/KevinDaCruz/antunes-front/blob/c87df4c2bfb15190f00d478a599d624f963086c3/public/products/nintendo-64.webp) end near a common shoulder. The long fade of the former design followed the moving cap. The new [roof field](../../../../consoles/n64/hardware/enclosure/console/n64_console_surface.omg) rounds each approach behind the rear POWER detent. A circular pocket rises continuously from its centre, then rounds into the deck on a 1.25 mm radius. The sag is 2.23 mm across a 9.50 mm radial run. The end of the straight portion is 17.10 mm behind the housing centre. Confirm these design choices on a measured case before tooling.

For a photographic cross-check, project the old deck on a 1 mm grid in the canted guide frame. Measure from the rear detent, 3.50 mm behind the housing centre for POWER and coincident for RESET. For each row compare the green channel to the row 34 mm back at the same offsets from −15 through +15 mm. Take the largest absolute change among the 31 samples, in 8-bit counts.

| View | POWER at 22 and 24 mm | RESET at 24 and 26 mm |
| --- | --- | --- |
| Evan-Amos, 1600 × 859 | 24, 4 | 41, 5 |
| Second view, 520 × 520 | 9, 4 | 10, 6 |

Treat those changes as clues about the extent of the feature. They also depend on the camera and lighting. Landmark RMS was 9.37 px in the first frame and 2.00 px at 800 × 800 in the second fit. The resulting station uncertainty is several millimetres. Reprojecting the first photo on the earlier quintic roof moves the POWER contrast at 22 mm from 24 to 3 counts without changing a pixel of the source. Neither image establishes pocket depth.

Run `n64_cad_compile console` and inspect both `ramp` records. The 15 and 19 mm probes remain relative to the rear detent. The return is now checked in the fixed housing frame on both sides. Require 0.20–1.20 mm drop at 25 mm and recovery to within 0.25 mm at 27.50 mm and at the old POWER probe 25 mm beyond the detent. At the new 27.50 mm probe the [previous roof](https://github.com/CathedralOS/Nostalgia/blob/1a35b45c/consoles/n64/hardware/enclosure/assets/n64_console_top_asset.omg) retained 0.954 mm at POWER and 0.367 mm at RESET. Both failed recovery. The two drops now measure −0.006 mm at 27.50 mm.

A second check measures **where the side steepens**. At a fixed 19 mm behind each guide centre, measure height above the bottom of the pocket after subtracting the surrounding camber. On each side the first 4 mm must rise by more than 0.25 mm. From 7 to 9 mm the rise must exceed 0.62 mm and beat the rise from 5 to 7 mm by more than 0.04 mm. These bounds distinguish the intended form. They are design checks pending measurement.

The [previous 3 mm flat and 8 mm quintic return](https://github.com/CathedralOS/Nostalgia/blob/a67e9f2f/consoles/n64/hardware/enclosure/console/n64_console_surface.omg) passed the end probes. Its POWER centre rises only 0.148 and 0.154 mm in the first 4 mm. On both sides its steepest interval comes too early. The new four sections rise 0.401–0.410 mm near the centre, 0.626–0.642 mm from 5 to 7 mm and 0.778–0.829 mm from 7 to 9 mm.

The [Fabrica section](https://github.com/CathedralOS/Fabrica/blob/d93bb032/source/geometry/solid_kernel/sections/profile.omg) uses tangent circular arcs. The cavity reference follows the same stations with a 9.85 mm run, 2.25 mm sag and 3.50 mm return radius. The exposed return would be too tight for a constant-thickness inside offset. Compare the normals before cutting, then check stock between both surfaces. The assembled blank retains at least 1.86 mm of stock in the separation check.

Refinement uses midpoint errors on the blank. After checking the paired offset, run two additional 0.012 mm midpoint passes on the exposed approach. This preserves the inside profile. Then check separation before cutting the cavities and opening the guides. The independent checks use finished Y sections at 41 lateral positions spaced by 0.50 mm and 16 rearward positions from 18.25 through 29.50 mm spaced by 0.75 mm. Require more than 1.70 mm of vertical stock and less than 0.075 mm departure from the continuous field at each of the 656 samples per control. The following values are measured on the generated shape.

| Control | Max departure, mm | Min Y span, mm | Max cross slope | Max turn per 0.50 mm |
| --- | --- | --- | --- | --- |
| POWER | 0.041 | 2.197 | 25.26° | 17.36° |
| RESET | 0.047 | 2.198 | 25.09° | 18.73° |

Slope and change of slope describe the recess after subtracting the camber of the deck. The Y span does not certify normal thickness, stock between probes or freedom from hidden voids.

## Verification

Run `n64_cad_compile controls` to isolate the caps and links. Run `n64_cad_compile console` for the installed motion check, case and lid. The [build instructions](../../README.md#regenerate-and-inspect) cover asset comparison.

- A local secant plane follows the actual triangles beneath each glyph. The two die sections stay parallel and draw along +Y, with 0.12 mm of draft per millimetre of height and 0.20 mm nominal engraving depth. Each cut must remove material without changing the Euler characteristic.
- One interior stroke per die is sampled before cutting and after the final mesh reduction. Require all 32 samples across the four parts, depth between 0.12 and 0.28 mm and at least 1.50 mm of vertical stock at each sample. This measures the local Y span. It does not bound thickness at every contour edge or exclude internal voids.
- Section the ends of each pocket 0.12 mm inside and outside the opening at 32 angles. A standard rounded rectangle left nearly 0.72 mm around the diagonal corners of this 0.45 mm clearance. The [stepped stadium](guides.omg) translates the same semicircular profiles as the cap. Both profiles use 48 angle samples, so their straight segment endpoints fall slightly inside nominal. The radial loss is below 0.018 mm on the pocket. Require the seat height to within 0.06 mm at the inner probe and at least 1.50 mm of rise above the floor at the outer probe. Verify the finished caps at the two ends and two sides. At each site sample the 0.50 mm roll at four insets after removing the nominal deck camber. Three 30° intervals approximate the draw section within 0.018 mm before mesh reduction. The probes distinguish a rolled edge from a flat bevel and reject a shortened crown.
- The capped slider moves 7 mm at 4° yaw and the reset plunger moves down 0.40 mm. The distance between surfaces changes by at most the translation. Fabrica advances by less than the measured separation after reserving 0.10 mm of running clearance. Check for successful arrival at 7.00 mm and 0.40 mm respectively. The last distance printed is the endpoint bound. `controls` does not have a case to test against.
- Check the old link sightline on the centre plane at both detents. Let `v` run from the pocket centre towards the exposed end, in mm. Trace from `v = 40` towards `v = 5.85` at a height `0.50 × (v − 5.85)` above the pocket floor. The former cap let that ray reach the link at `v = 0.85`. Require the installed cap to intercept it before the shell with at least 1.50 mm of material along the ray before the opening. This probes two directions only.
- Inspect the compiled model under oblique light. All marks have the material of their parent surfaces. Verify legibility and minimum tool width on a process coupon before ordering tooling. Adhesive, mould release, fillet radii and finger comfort need physical trials.
