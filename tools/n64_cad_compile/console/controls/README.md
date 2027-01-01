# NUS-001 control tooling

The [mechanical compiler](../../README.md) generates the case, actuators and [memory cover](../expansion/cover.omg). The [assembly notes](../../../../consoles/n64/hardware/enclosure/console/README.md) describe the switch seats and how the two-piece actuators engage their posts.

| Tool | Responsibility |
| --- | --- |
| [Guides](guides.omg) | Sample the roof, join the two wells, cut the cap and stem profiles, and check the finger ramps |
| [Actuators](actuators.omg) | Loft the cap and link, form the thumb ridge, engrave the cap, and check the moving envelope |
| [Legends](legends.omg) | Place drafted cuts in the shell, caps and memory cover, then probe the actual finished letter strokes |

## Reference and design choices

[Evan-Amos’s N64-Console-Set photograph](https://commons.wikimedia.org/wiki/File:N64-Console-Set.jpg) ([1600 px rendition](https://github.com/miguel-grz/press-start/blob/main/public/assets/nintendo-64/console-1600.webp)) shows a single arched rib, a short mark ahead of it, two adjacent switch positions, and a one-line mark near the leading edge of the cover. The photograph informs feature layout. It does not establish lettering depth, exact type or measured dimensions. POWER is our reading of the small slider mark. The proposed detents and cap stroke come from [the assembly datums](../../../../consoles/n64/hardware/enclosure/console/nus001_datums.omg).

Compare the installed slider in both detents. The exposed well lies ahead of the crown in the photograph. The former design shortened the power crown to 20.20 mm to provide 7 mm of travel inside the RESET opening. That left only 0.65 mm of nominal overlap at the end of the through slot. The [earlier control model](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/console/n64_console_details.omg) used equal 15.6 × 27.5 mm crowns. We use the current 15.20 × 27.20 mm reset envelope for both crowns, extend the power guide through its full sweep and measure the finger relief from the rear detent. Confirm these dimensions on a physical unit before claiming interchangeability.

The ridge narrows through successive sections in the mould draw direction. Each end drops away from the thumb contact. Check the crest, two flanks and both approaches independently against the local roof camber. The index points lie on the transverse axis of the ridge at each end of travel.

The NOSTALGIA maker mark behind the cartridge opening replaces the previous floating oval. Its 39.60 × 9.20 mm centerline and 4.34 mm lettering are brand design choices. Register the 0.42 mm groove to the actual roof skin, including ten intervals on each long straight. Both the grooves and letter punches have 0.12 mm of lateral draft per millimetre in the draw direction. Probe each groove station and one point per letter after finishing. The design depth is 0.20 mm.

## Verification

Run `n64_cad_compile controls` to isolate the caps and links. Run `n64_cad_compile console` for the installed motion check, case and lid. The [build instructions](../../README.md#regenerate-and-inspect) cover asset comparison.

- A local secant plane follows the actual triangles beneath each glyph. The two die sections stay parallel and draw along +Y, with 0.12 mm of draft per millimetre of height and 0.20 mm nominal engraving depth. Each cut must remove material without changing the Euler characteristic.
- One interior stroke per die is sampled before cutting and after the final mesh reduction. Require all 32 samples across the four parts, depth between 0.12 and 0.28 mm and at least 1.50 mm of vertical stock at each sample. This measures the local Y span. It does not bound thickness at every contour edge or exclude internal voids.
- Section the ends of each pocket 0.12 mm inside and outside the opening at 32 angles. A standard rounded rectangle left nearly 0.72 mm around the diagonal corners of this 0.45 mm clearance. The [stepped stadium](guides.omg) translates the same semicircular profiles as the cap. Both profiles use 48 angle samples, so their straight segment endpoints fall slightly inside nominal. The radial loss is below 0.018 mm on the pocket. Require the seat height to within 0.06 mm at the inner probe and at least 1.50 mm of rise above the floor at the outer probe. Verify the finished caps at the two ends and two sides. At each site sample the 0.50 mm roll at four insets after removing the nominal deck camber. Three 30° intervals approximate the draw section within 0.018 mm before mesh reduction. The probes distinguish a rolled edge from a flat bevel and reject a shortened crown.
- The capped slider moves 7 mm at 4° yaw and the reset plunger moves down 0.40 mm. The distance between surfaces changes by at most the translation. Fabrica advances by less than the measured separation after reserving 0.10 mm of running clearance. Check for successful arrival at 7.00 mm and 0.40 mm respectively. The last distance printed is the endpoint bound. `controls` does not have a case to test against.
- Check the old link sightline on the centre plane at both detents. Let `v` run from the pocket centre towards the exposed end, in mm. Trace from `v = 40` towards `v = 5.85` at a height `0.50 × (v − 5.85)` above the pocket floor. The former cap let that ray reach the link at `v = 0.85`. Require the installed cap to intercept it before the shell with at least 1.50 mm of material along the ray before the opening. This probes two directions only.
- Inspect the compiled model under oblique light. All marks have the material of their parent surfaces. Verify legibility and minimum tool width on a process coupon before ordering tooling. Adhesive, mould release, fillet radii and finger comfort need physical trials.
