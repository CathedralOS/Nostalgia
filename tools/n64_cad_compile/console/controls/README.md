# NUS-001 control tooling

The [mechanical compiler](../../README.md) generates the case, actuators and [memory cover](../expansion/cover.omg). The [assembly notes](../../../../consoles/n64/hardware/enclosure/console/README.md) describe the switch seats and how the two-piece actuators engage their posts.

| Tool | Responsibility |
| --- | --- |
| [Guides](guides.omg) | Sample the roof, join the two wells, cut the cap and stem profiles, and check the finger ramps |
| [Actuators](actuators.omg) | Loft the cap and link, form the thumb ridge, engrave the cap, and check the moving envelope |
| [Legends](legends.omg) | Place drafted cuts in the shell, caps and memory cover, then probe the actual finished letter strokes |

## Reference and design choices

[Evan-Amos’s N64-Console-Set photograph](https://commons.wikimedia.org/wiki/File:N64-Console-Set.jpg) ([1600 px rendition](https://github.com/miguel-grz/press-start/blob/main/public/assets/nintendo-64/console-1600.webp)) shows a single arched rib, a short mark ahead of it, two adjacent switch positions, and a one-line mark near the leading edge of the cover. The photograph informs feature layout. It does not establish lettering depth, exact type or measured dimensions. POWER is our reading of the small slider mark. The proposed detents and cap stroke come from [the assembly datums](../../../../consoles/n64/hardware/enclosure/console/nus001_datums.omg).

The ridge narrows through successive sections in the mould draw direction. Each end drops away from the thumb contact. Check the crest, two flanks and both approaches independently against the local roof camber. The index points lie on the transverse axis of the ridge at each end of travel.

The NOSTALGIA maker mark behind the cartridge opening replaces the previous floating oval. Its 39.60 × 9.20 mm centerline and 4.34 mm lettering are brand design choices. Register the 0.42 mm groove to the actual roof skin, including ten intervals on each long straight. Both the grooves and letter punches have 0.12 mm of lateral draft per millimetre in the draw direction. Probe each groove station and one point per letter after finishing. The design depth is 0.20 mm.

## Verification

Run `n64_cad_compile controls` to isolate the caps and links. Run `n64_cad_compile console` for the installed motion check, case and lid. The [build instructions](../../README.md#regenerate-and-inspect) cover asset comparison.

- A local secant plane follows the actual triangles beneath each glyph. The two die sections stay parallel and draw along +Y, with 0.12 mm of draft per millimetre of height and 0.20 mm nominal engraving depth. Each cut must remove material without changing the Euler characteristic.
- One interior stroke per die is sampled before cutting and after the final mesh reduction. Require all 32 samples across the four parts, depth between 0.12 and 0.28 mm and at least 1.50 mm of vertical stock at each sample. This measures the local Y span. It does not bound thickness at every contour edge or exclude internal voids.
- The capped slider moves 7 mm at 4° yaw and the reset plunger moves down 0.40 mm. The distance between surfaces changes by at most the translation. Fabrica advances by less than the measured separation after reserving 0.10 mm of running clearance. Check for successful arrival at 7.00 mm and 0.40 mm respectively. The last distance printed is the endpoint bound. `controls` does not have a case to test against.
- Inspect the compiled model under oblique light. All marks have the material of their parent surfaces. Verify legibility and minimum tool width on a process coupon before ordering tooling. Adhesive, mould release, fillet radii and finger comfort need physical trials.
