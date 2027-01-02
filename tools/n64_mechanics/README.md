# Console mechanics tests

Run from the Nostalgia root with Fabrica checked out beside it. Use the project Omega revision.

```sh
omega build --offline --build-dir build/n64-mechanics --compare-tests \
  --group ConsoleMechanicsTests::run --psi-work-budget 1000000000 \
  tools/n64_mechanics/build.omg
```

This plan isolates the [console model](../../consoles/n64/hardware/enclosure/console/README.md) from emulator execution. The tests compare crown and shoulder slopes across transitions, triangulate the drilled substrate, check its dimensions, texture and four socket axes, and check six connector envelopes. The [Joybus tests](../../consoles/n64/hardware/enclosure/peripherals/joybus.md) check the shroud, headed pin and split sleeve at their seated positions. Pad offsets, exchanged data nets and an undersized land must all fail. The [socket compiler](../n64_cad_compile/joybus/README.md) checks the carrier surface, stepped bores, contact strips, housing, case fit and extraction. Moving all four Joybus footprints by 0.20 mm must trip four clearance violations. The interpreter can take several minutes to triangulate the board.

The hardware audit in `consoles/n64/hardware/tests_audit.omg` covers DRC, connectivity, assembly exports and decoded mesh bounds. The CAD compiler checks the post and screw cross-sections on the generated solids.

Run the independent [switch and indicator regression](supply_tests.omg) with the same command and `--group SupplyTests::run`. See the [source and limits](../../consoles/n64/hardware/board/supply.md) for the reference designators and state table.

For [memory lid travel](cartridge_tests.omg) use `--group MemoryBayTests::run`. The tests measure the transformed spring axis and withdrawal toe through a service cycle, reject a frozen actuator and check torque and shear in the proposed torsion pin. The [console compiler](../n64_cad_compile/console/expansion/README.md) separately checks the manufactured shapes.

For [Game Pak hinge travel](cartridge_tests.omg) use `--group CartridgeTests::run`. The test follows the hinge axes and leaf tips through insertion and disassembly. Moving the rear door off its guide must fail the test. The [CAD compiler](../n64_cad_compile/console/cartridge_guide.omg) separately probes the through bores, rails and roof clearance on the finished solids.

The [seated door check](edge/door_contact.omg) applies the resolved part matrices to both packed shells and the exported leaf in each hand. The tip and wall must lie on opposite sides of Z −26.90 and −44.10 mm, within 0.00005 mm for float conversion. At Y 37.985745 mm, the interrupted wall section must total 94.08 mm and both parts must reach X ±40 mm. Moving the door 0.01 mm into or away from the wall and shifting it clear of one land must fail. Each tip contacts the shell along a line. The angled return next to that line enters the 0.001 mm G13 proximity band. Keep those partial overlaps in the report. This checks rigid contact at rest. It does not measure material deflection or prove continuous contact during insertion.

Run `--group GamePakContactTests::run` for the [CPU J1 connection](../../consoles/n64/hardware/enclosure/console/edge/README.md). The negative controls exchange a net, flip and shift a finger, move an SMT pad, allow the earlier loose guide, restore the rectangular card, remove an entry chamfer, taper one rail, offset the tongue and move a collar drill. The [cartridge compiler](../n64_cad_compile/cartridge/terminals.omg) also inspects the formed solids, including the free contact.

The `loaded` capture also checks the actual opaque terminal mesh. It selects the gold material on the edge connectors, groups triangles by shared edges in the resolved scene and requires eight connected components supported to within 0.002 mm of the CPU pad plane. The earlier exposed-land model in `d23dc134` left eight components unsupported by 6.465 mm. An injected break across the new eight tails left eight unsupported upper pieces. The compiler separately checks the footprint, contact shape and spring motion.

Run `loaded` and check [GAME_REAR](view/game_rear.omg) after the Game Pak seats. The six installed pairs compare the guide and each shell half with the A/V and PSU jacks. The two numbers for each jack count indexed plastic and metal triangles respectively. Require both materials on each jack and expect `pairs=6 crossings=0 PASS`. Reusing the earlier full-width guide and unrelieved A/V housing at a 25.30 mm lip gives 157 crossing triangle pairs including the rear cartridge shell. The test detects piercings in the three resolved triangle streams. Check positive running clearance, wholly enclosed solids and fabrication tolerances separately.

Check the three `JOYBUS_STACK` rows in `loaded`. The [contact stack](view/contact_stack.omg) calls [Fabrica seating.layer](https://github.com/CathedralOS/Fabrica/blob/62e8c8b/source/design/assembly/seating.omg) on the resolved opaque triangles before the cartridge replaces the board record. Each row reports the largest absolute error over both faces and all 60 columns at the [CPU-04 lands](../../consoles/n64/hardware/board/motherboard_reference.md#check-the-seated-foil). A stale pair of terminal assets at the old 16.800 mm floor must fail the last row by 0.035 mm. Retain the 0.002 mm readback limit even when the same asset passes the shell and plug clearance checks.

## Inspect the assemblies

Build the native [inspector](inspect.omg) from the same checkout and assets as
the workbench. Use a clean output directory for each revision. The command
overwrites the named PNG files in the current directory.

```sh
omega build --offline --build-dir build/inspect tools/n64_mechanics/inspect_build.omg
mkdir -p build/review
(cd build/review && ../inspect/n64_inspect all)
```

Use `cutaway` for a positive control on the populated console. The [image pass](view/image.omg) captures the intact assembly, removes stock in front of the workbench Z plane and repeats the same camera. The roof must remain visible with reduced coverage and the previously hidden motherboard must become visible. The command supports `four-` and runs during raster `sealed`. The opaque tracer rejects cut planes. This replaces a 32 × 24 pixel comparison of a separate approximation with different cameras.

Use `reference` for the two matched controller views, `stick` and `face`
for close views, `shell` for eight controller angles including the underside
and rear shoulder, `ports` for the power switch, controller sockets and cartridge slot, and `console` for seven chassis views. Both console modes include the motherboard and closed cartridge doors. Use `bare` to repeat the four port views with the case empty. The isolated assemblies
omit the desk and connecting cable. The image names gray and blue identify
the reference camera. The material stays the same in both.

Use `joints` for the deck from the front and both shoulder keys at rest and fully pressed. The press command uses the controller motion solver. Both positions count in the closed assembly survey. Run `four-vents` on the assembled console to inspect the [exhaust return](../../consoles/n64/hardware/enclosure/console/README.md#vent-paths). Check the complete return from the rear (`vent-arc.png`), the central turn (`vent-crest.png`), the low right silhouette (`vent-graze.png`) both short outlets (`vent-end.png`, `vent-left.png`), the low left flank (`vent-left-slope.png`) and the projected opening pattern from above (`vent-top.png`). A smooth roll can miss the measured crest. Compare the compiler’s `GRILLE_CRESCENT` height and chord readings with `GRILLE_TURN` and the older `GRILLE_HOLDOUT` sections.

Prefix a rendered mode with `trace-` to compare the same cameras using full-scene ray tests. For example, run `joints` and `trace-joints` in different directories to check for light leaks in real time. The output names match.

Prefix a rendered mode with `four-` to cast four primary samples per pixel. For instance, `four-joints` repeats the five joint views and `four-trace-joints` traces them. The PNGs retain their original size. Ownership counts and first-hit locations use the doubled grid **before** colour averaging. Use `four-sealed` to reject even one exposed sample. Keep each run in its own directory.

Use `studio` to repeat the registered gray, blue and loaded views using the [offline triangle tracer](https://github.com/CathedralOS/Fabrica/tree/main/source/rendering/studio) in a separate directory. Use `marks` for close views of the rear controller and console lettering. Each hit samples three disk lights with 12 rays apiece and 24 sky rays over 25 mm. A traced hit reports its owner independently of raster depth offsets. These captures omit translucent parts and have one primary sample per pixel by default. Keep all mechanical and sealed checks in the review.

For views from more than 30° below horizontal, the Fabrica turntable applies a half turn to the resolved assembly and camera together under fixed studio lights. It restores the original pose immediately after rendering. Projected positions, albedo and mechanical measurements stay unchanged.

[Landmarks](landmarks.omg) pairs eight manually observed control centres
with switch datums and estimated cap heights. The two 800 × 800 frames are
[manette-n64.webp](https://github.com/KevinDaCruz/antunes-front/blob/c87df4c2bfb15190f00d478a599d624f963086c3/public/products/manette-n64.webp)
and [manette-n64-bleue.webp](https://github.com/KevinDaCruz/antunes-front/blob/c87df4c2bfb15190f00d478a599d624f963086c3/public/products/manette-n64-bleue.webp).
The [catalogue credits](https://github.com/KevinDaCruz/antunes-front/blob/c87df4c2bfb15190f00d478a599d624f963086c3/src/data/photoCredits.json)
identify the grey view as derived from Evan-Amos and the blue view as
unattributed. The photographs are external review material. Neither assets
nor design dimensions are generated from them.

Use `loaded` to inspect the populated console with a seated Game Pak and open doors at the angle of [N64-Console-Set](../n64_cad_compile/console/controls/README.md). Match the three unobstructed Joybus faces, two switch caps and the cartridge walls at the intersection with the deck. The initial 1600 × 859 fit had 9.37 px RMS and 15.40 px worst error. Cap centres and wall heights are estimates. Assess the perimeter, exhausts, badge, expansion lid and cartridge crown separately. This view also runs in `sealed`.

For an independent camera, `loaded` also writes `alternate.png` using the [800 × 800 view](https://github.com/KevinDaCruz/antunes-front/blob/c87df4c2bfb15190f00d478a599d624f963086c3/public/products/nintendo-64.webp). Use the three visible port faces, two cap centres and two cartridge walls at the deck as in the original view. The first registration gave 2.39 px RMS and 3.98 px worst error. Compare the width of the vent row and the two short outlets against the unobstructed grille. The controller in the photograph hides P1. Neither view supplies a calibrated scale for the slot ends.

### Measure cartridge exposure

The single-sample `loaded` run prints eight `GAME_PAK` lines, one per
flute and fitted or switch-holdout camera. [Cartridge height](view/cartridge_height.omg)
uses [Fabrica’s edge probe](https://github.com/CathedralOS/Fabrica/blob/22c625f/source/rendering/diagnostics/edge_probe.omg)
on the original RGBA buffer after each successful camera render. Both
fits use the base of the cartridge. Neither uses its top shoulder.
See the [photo readings](../n64_cad_compile/cartridge/README.md#separate-exposed-height-from-insertion-depth)
for the frozen comparison spans and the earlier experiment at different
port heights.

Each shoulder and deck sample averages the last descending red crossing
at X ±3 within a fixed 25-row window (thresholds 169 and 104). Four
crossings mean one per column. More can indicate a seam, slope or
reflection above the shoulder. Inspect the actual image for these.
A missing edge is reported explicitly. Positive `excess_px` means more
cartridge shows than in that photograph. Keep the two camera scales
separate. This is a visual diagnostic, with no mechanical pass threshold.

### Check the switches without fitting to them

Use `loaded` and inspect the four `HOLDOUT` rows. The [landmarks](landmarks.omg)
use P2–P4 and the two cartridge ends to register each camera once.
[Fabrica](https://github.com/CathedralOS/Fabrica/blob/43a1526/source/rendering/diagnostics/registration.omg)
then scores each control in both detents without moving the lens. X is
positive right and Y positive down. Each pair gives predicted minus observed
pixels. POWER and RESET centres use nominal heights of 55 and 54 mm. The
first view also compares the actual scene's highest POWER rib vertices
against the observation at (805, 282). The second lacks a separate rib reading.
The following baseline used socket X = ±63.20 and ±35.00 at Y = 31.40.

| View | Anchors RMS | Forward POWER | Rear POWER | RESET | Rib forward | Rib rear |
| --- | ---: | --- | --- | --- | --- | --- |
| Evan-Amos | 5.02 | −16.14, +9.69 | −7.34, +1.43 | +9.70, −2.08 | −18.56, +10.96 | −9.75, +2.72 |
| Alternate | 1.09 | −1.09, +4.30 | −1.58, −1.27 | −0.26, +1.27 | — | — |

Compare `heldout.png` and `heldout-alternate.png` to the two sources with
the unpowered slider at the rear. This stop is closer in both views. Inspect
the opposite horizontal offsets of the controls in the first view, along
with the outer corners and slot ends. The inferred distance changes from
1415 to 1774 mm in that view when excluding the two switches. Lighting,
uncertain heights, placement and camera assumptions still affect the result.
Keep using [independent sections](../n64_cad_compile/console/controls/README.md#opening-registration)
for dimensions. Use the seven-point views above to reproduce earlier comparisons.

### Check the port faces without fitting to them

Inspect the four `PORTS` lines in `loaded`. Each camera uses just the two caps
and two lower cartridge ends. The forward and rear hypotheses move one
training mark, so each has its own camera. Project the three visible
bezel centres at [FACE_Z](../../consoles/n64/hardware/enclosure/peripherals/joybus_contacts.omg)
and report their offsets from the photo and the RMS over those three points.
Moving the face centres must leave each training error and camera distance unchanged.

The earlier registration used the contact axis at Y = 31.40. The old
[case window](../../consoles/n64/hardware/enclosure/console/port_fit.omg)
was centred 1.15 higher. Treating that window as the face would give
Y = 32.55. The circular pilot at Y = 29.67 has concentric face and contact
datums. The observations estimate the centres of the outer light rims.
Pin tips sit behind the faces and the tilted case lies on a different plane.

| Rear detent | Outer / inner axis X (mm) | Four-anchor RMS (px) | Distance (mm) | Faces RMS at Y = 31.40 | At 32.55 | At 29.67 |
|---|---|---:|---:|---:|---:|---:|
| Evan-Amos | ±63.20 / ±35 | 6.62 | 2197 | 4.44 | 6.32 | — |
| Evan-Amos | ±64 / ±36 | 6.62 | 2197 | 5.12 | 6.64 | 6.75 |
| Alternate | ±63.20 / ±35 | 0.54 | 858 | 2.15 | 3.12 | — |
| Alternate | ±64 / ±36 | 0.54 | 858 | 2.37 | 3.36 | 2.37 |

For each pair of X stations, vary only the Y of the three socket marks in
[`observations`](landmarks.omg), keeping the yaw, face depth and pixel
readings. At the revised X and Y the held-out RMS increases in both views
relative to the original pin registration. With all seven points and the
forward detent, the same change reduces fitted RMS from 7.56 to 7.37 px and
1.55 to 1.12 px. In those fits the faces constrain the camera. With only
four nearly coplanar training marks, small changes to their location or
the assumed lens can shift the held-out projections appreciably.
Use these discrepancies for review and the measured aperture sections for
placement. The [PCB comparison](../../consoles/n64/hardware/board/motherboard_reference.md#what-the-available-data-establishes)
supplies a separate check on X. Keep the `facade` camera fixed across revisions.

### Inspect the pair

Run `pair` for the [two products in that same photograph](landmarks.omg). The seven console observations fix the camera. Settle the populated controller on its lower shell and solve only for its translation on the desk and yaw from eight button centres. Keep both devices at assembly scale. This view omits the flexible lead and plug. Use `connected` for the workbench harness and P1 inserted. Report samples of both boards before any reduction. The same commands support `four-` and `trace-` prefixes.

Keep all three grip ends out of both fits. Compare the bottom silhouette of the plastic with the observed tangencies, excluding the shadow. The inspection projects shell vertices before clipping, so tips outside the image still report a displacement. For the #922 shell, the button RMS is 8.29 px and the left, centre and right vertical errors are +30.23, +28.57 and +15.37 px. Two tips extend below the photograph. Pixel observations, perspective, button heights and the support pose all contribute uncertainty. These residuals cannot serve as machining dimensions.

Use `shared` to check sensitivity to lens distance in the same two-body photograph. The [Fabrica depth search](https://github.com/CathedralOS/Fabrica/blob/main/source/rendering/diagnostics/registration.omg) uses all fifteen observations. Console observations alone fix the orientation and offsets at each depth. Compare with `pair` before changing the stock. In the #926 assembly, the inferred distance changes from 1182 to 3000 mm. Console RMS rises from 9.37 to 9.85 px, control RMS drops from 8.29 to 2.20 px and the independent grip errors in Y are +12.41, +12.07 and +15.54 px. Neither view establishes the real lens distance. The shared view places a neutral 24 mm slab at the support plane. `trace-shared` measures occlusion on the slab with the same rays as the parts.

In the #937 assembly with the inclined Pak mouth, the shell alone settles at 12.99°. The photo shows the rear POWER detent and a dark diffuser. Only `shared` resolves this pose before fitting and measures the actual crest from the high vertices of the slider. Its image observation (805, 282) is approximate. The historical `pair` and `loaded` calibrations remain fixed for comparisons and visibility regressions. Console RMS falls from 9.80 to 6.80 px, controller RMS changes from 1.91 to 1.99 px and the inferred distance grows from 2771 to 3948 mm. The held-out vertical grip errors are +8.25, +0.26 and +11.82 px. The right wall extends past the frame. Do not trim the mold to a single fit.

With the [revised palms](../n64_cad_compile/controller/deck/README.md#lower-palm-sections)
the pitch is 12.71° and the three shared Y errors are +5.87, −0.60
and +9.50 px. The right tip moves laterally from +0.78 to −4.47 px.
The grey view moves the left tip about 2 px closer to the reference
and the right tip about 2 px higher. In the blue view the tip lengths
still differ by roughly 20–24 px. The original archived pair also
projects about this far past the tips. These cameras cannot establish
a millimetre correction to the plan outline.

The old 4 m clipping plane sliced this long-lens view diagonally through both the rear wall and the bench. The [inspection pass](view/image.omg) now fits depth to the actual resolved geometry and uses the same planes to locate visible board samples. This avoids truncation in depth. Horizontal and vertical framing are still fixed by the reference.

The three views `loaded.png`, `loaded-unplugged.png` and `loaded-on.png` exercise the same power tree as the workbench. Switch position drives the slider and the digital supply drives D1. The diffuser needs both the die and the attached guide. Read `diffuser_samples` and mean `rgb` before sample reduction. All three poses must show the same nonzero sample count. Both unlit states must remain neutral or cool and a powered diffuser must gain red and become predominantly red. On the single-sample camera the two dark states gave (71, 74, 82) and the lit state gave (255, 36, 36) over 183 samples. This checks state and visible response. It cannot measure optical efficiency.

### Compare the same camera with and without a Controller Pak

Run `n64_inspect supported` and `n64_inspect unloaded` in a clean directory.
Both use the loaded console. The former includes the complete accessory,
the latter omits its body, cap and board before solving for support.
Both measure the eight [control faces](view/optics.omg) on the assembled
controller. The [support audit](view/pak_support.omg) checks the resolved
shell, nonbearing components and installed accessory against the bench,
including contact distance from fastener bores. A stale accessory vertex
fails the empty case. Both assume the same provisional mass centre.
The photograph does not establish which accessory was present.

Keep the `pair` and `shared` runs as controls. The measured runs extend
the distance search to 24 m to distinguish a distant minimum from a fit
stopped at the previous 4.8 m bound. The imposed upper limit is a numerical
test of nearly parallel projection. It does not establish lens metadata.
These commands omit the cable between devices. Inspect the lead separately
with `connected`.

For each [omission](https://github.com/CathedralOS/Fabrica/blob/31b77b6/source/rendering/README.md)
read the distance, RMS of the fourteen retained observations and signed
error for the withheld one. Rows 0–6 are P2, P3, P4, POWER crest, RESET
centre and the two cartridge ends. Rows 7–14 are the D-pad, Start, B, A
and C up, down, left and right. All fifteen remain in the final fit.
None of the three grips is used for fitting.

| Load on the R44 shell | Pitch, rad | Lift, mm | Controls RMS, px | Left, centre, right tip error in Y, px |
| --- | ---: | ---: | ---: | --- |
| With Pak | 0.156 | 16.368 | 1.719 | +7.56, +8.55, +15.03 |
| Without Pak | 0.125 | 15.352 | 1.422 | +5.65, +3.53, +12.41 |

The installed view fits at 5693 mm. Omitting the left cartridge end takes
the fit to 24000 mm and leaves a (+16.52, −22.44) px error there. Omitting
the right end takes it to 2413 mm and leaves (−18.84, +12.89) px.
The deck intersections and the depth estimate need independent evidence.
The right grip still projects low in both load cases. Compare physical
sections before altering its length.

## Inspect key openings

Run `n64_inspect rocker` to trace every tip of the [directional rocker](view/rocker.omg) at rest and at the eight stops. At each corner use 21 stations along the lower arc and straights of the guide. Sample four offsets into the running gap. Trace both signs of a 20 × 20 grid of oblique slopes through each point. Each step descends one millimetre. The [resolved scene](view/openings.omg) extends the path 16 steps toward the viewer and 48 steps into the product. Count the first visible part and report misses separately. Require zero misses and zero PCB hits across all 4,838,400 paths. The previous release exposed 1,421 paths at rest. This test is included in `sealed`.

Run `n64_inspect keyholes` for the seven other face keys at rest and at full stroke. Each of 56 azimuths measures the roof beside the actual opening, then samples four radial offsets and 384 slopes. A reported exposure gives the switch, azimuth, point and direction indices. This audit found views of the board under the previous START, A, B and three C plungers. Repeat at finer and shifted sample positions before clearing a design. The `sealed` inspection now includes all 1,204,224 of these paths and 4,838,400 at the rocker. Also check the seven independent [stroke and annular coverage bounds](../n64_cad_compile/controller/controls/README.md) on the original uncompressed solids.

Run `n64_inspect shoulder-paths` (also part of `sealed`) to check the
[installed J6 board and its lands](../../consoles/n64/hardware/enclosure/controller/j6/assembly.omg)
from both shoulder seams. They move with the keeper on part 23, so
selection IDs alone cannot distinguish a visible contact from the shell.
The [inspection](view/shoulders.omg) records the original opaque index
range at assembly and checks its first hits through the full resolved
mesh. It runs with L and R released, then with both held.

At 840 × 640 and 118 mm distance, target (−62, 37, −44) mm in the
placed scene. Use yaw 120°…136° in 2° steps at pitches −10°, −7° and −4°.
Include pitch −8° and −12° at yaw 130°. Mirror X and yaw for the other
side. The 116 views include the low sill and the far end of the guide.
One trial closed every central sightline and exposed 77 pixels at
yaw 130° and pitch −4°. Account for all 537,600
sample centres per view. Trace every ray within the projected target
bounds plus a one-pixel guard and count all others as `outside`.
Require a hit on the isolated target and zero first hits on J6 in
the complete assembly. In the original
[7febbb15](https://github.com/CathedralOS/Nostalgia/commit/7febbb15)
the central left view exposed J6 in 18 pixels at rest and one held.
The first resting hit at (360, 204) was part 23, opaque triangle 30178.
The mirrored central view stayed clear. These are sampled sightlines.
Continue to inspect other poses and internal components independently.

## Inspect the console front

Use `fascia` to render the entire front at a low elevation in `elevation.png`. Compare the shelf and parting line on both sides, then use `socket.png` to compare the P3/P4 contact wells and the right front seam. Review the full switch recesses at low elevation in `reset.png` and `power.png` and from above in `rise.png`. Check the shelf at a shallow elevation in `corner.png` and nearly head-on in `throat.png`. The seam camera crops around the return at the console reference elevation. It also runs with `ports` and in the closed survey. Compare `four-fascia` and `trace-fascia` for subpixel coverage and independent light paths.

### Front cameras

`fascia` also captures the [continuous front rise](../../consoles/n64/hardware/enclosure/console/README.md#front-rise-and-nose-roll). Use `facade.png` to compare with a 1568 px front photograph. In that frame the outer socket centres are near (377,868) and (1185,868), giving 808 px over 126.896 mm between nominal face centres. Retain that scale at the midplane. The 1600 × 720 review frame centres the socket axes at (800,360). Add 19 to the original X and subtract 508 from Y for comparison. Edge span about 1566 px and a crest about 308 px above the port axes suggest a distance close to 310 mm and a viewing slope of 0.27. At this fit the feet appear roughly 10 px lower than in the photograph. The four socket centres are nearly collinear and the photograph lacks lens calibration. Width, camera distance and pitch trade off. Do not infer a change in foot height from this view alone.

Check the same edge at grazing incidence in `apron-rise.png` and the lid, thumb slot and front lip in `lid-seam.png`. These cameras are independent of the front fit. Repeat with `four-console` to check for an exposed motherboard through the assembled top.

Run `bench` to inspect the [complete assembly](view/system.omg) at the rear POWER detent. This uses the production P1 plug, routed lead and settled controller, a populated console and seated cartridge. [Fabrica framing](https://github.com/CathedralOS/Fabrica/blob/main/source/rendering/diagnostics/turntable.omg) solves the closest eye for this lens and orientation with a 48 px inset around every resolved vertex. The ground plane is added after fitting. Require a visible controller shell, cable group, cartridge and roof. Count the three board sample sets separately. Use `four-bench` for supersampling or `trace-bench` for independent shadows. Run in separate directories to retain both images. These views have their own camera. Use `shared` for the photographic comparison.

Run `apertures` to probe the installed [Joybus housings](../n64_cad_compile/joybus/README.md) before connecting the lead. Each [survey](view/clearance.omg) samples 73 positions at 1 mm intervals along each of four lines. Three lie on the board surface 0.50, 2.50 and 8.00 mm behind the front edge. The fourth lies at mid-thickness on the edge itself. Cross each with three stations on each profile segment at four offsets across the radial clearance. Cast from 0.002 mm off the board through a plane 1 mm behind the socket datum and continue 20 mm beyond the plane. Require 168,192 paths and zero open lines per socket. This is a geometric sample of the concealed region, independent of pixel sampling. `sealed` includes both the aperture survey and the complete bench.

Run `connected` to repeat both power positions and then add a third image with a complete controller plugged into P1 at its bench pose. Compare the two empty and occupied socket views with the identical camera.

The same `apertures` run checks the [closed dust leaves](../../consoles/n64/hardware/enclosure/console/README.md#bearing-clearances-at-assembly-limits).
Place 129 columns at 1 mm pitch and 17 rows at 2 mm pitch on the CPU
board surface around the J1 centre. Send each sample through five rows
of 115 targets at hinge height. Use X = −57 through +57, with row
offsets of −90%, −45%, 0%, 45% and 90% of the half gap in Z. Trace
from 0.002 mm beyond the source to 30 mm beyond the target. Require
`APERTURE leaf paths=1260975 exposed=0`. In a separate negative build,
setting the hidden flag on `PART_CART_SHROUD` immediately before scene
preparation opened 242,065 paths with all four socket checks still clear.
The first reached the seam near X −57, Z −35.610. This is a sampling
test of board visibility in the nominal pose.

In the first loaded view, pixel (1007, 536) hit the main board near (12.52, 16.80, 72.03) mm. Using the reported camera eye, a ray through the exported shell and port meshes missed the face and flange. Offsetting it laterally by −0.1 mm hit the upper shell. At +0.1 mm it hit the port. Keep this oblique view in the suite when adjusting the port profile or location.

Compare the shell boundary, arches, ridge transitions and stick independently
of the fitted controls. The original fits had 1.84 and 0.55 px RMS respectively.
The grey camera hit the 1800 mm search limit, so treat it as close to an
orthographic view with uncertain perspective. Pixel residuals cannot certify
dimensional accuracy or mechanical fit. Keep measured sections, interference
tests and physical measurements alongside the screenshots.

### Check camera sensitivity independently

Run `../inspect/n64_inspect optics` beside the two ordinary `reference` images. The [control survey](view/optics.omg) casts through each installed part at its nominal centre in the settled pose and checks the hit identity. The rocker uses the centre of its dish. Four extra offsets at 1.5 mm keep a cut legend from lowering a key measurement. The survey re-solves the lens at these heights, writes `keys-gray.png` and `keys-blue.png`, then repeats at seven distances from 280 to 4000 mm. It leaves the ordinary cameras fixed across revisions.

At revision 23 the height corrections reached 1.249 mm on C-Up. The grey fit improved from 1.84 to 1.19 px RMS and the blue fit from 0.55 to 0.52 px. The three grip ends remain outside the solve. In the blue image the plastic extends 19.6, 16.9 and 16.8 px below the observed ends at the best control fit. At 280 mm the corresponding excesses are 13.1, 11.1 and 10.8 px for an almost identical 0.54 px control fit. The grey view gives mixed signs. Check these against `shared` and independent sections before changing the handle lengths. Use the bottom two rows of each opaque tip for the comparison, allowing for a 16–24 px wide tangency in X.

### Check features outside the control fit

Read each `HOLD` line beside the three `TIP` rows in `optics`. Deltas are predicted minus observed, positive right and down in the 800 × 800 reference. The comparison uses three further points outside the eight control centres.

| Feature | Physical point in the model | Grey observation, px | Blue observation, px |
| --- | --- | --- | --- |
| Gate | Centre of the upper edge of the widest ring of the fixed skirt | 368, 377 | 402, 445 |
| Stick | Centre of the widest ring of the moving cap at rest | 365, 348 | 399, 448 |
| Badge | Upper surface at the centre of the lettering recess | 473, 209 | 400, 156 |

The [survey](view/optics.omg) reads the two turned FCAD solids in controller millimetres and checks the upper shell by ray at the [lettering datum](../n64_cad_compile/controller/controls/legends.omg). The image positions are visual estimates of the projected centres. Perspective, edge roll, the lighting of the recess and stick motion can shift the apparent centres by several pixels. Use the fixed gate as the primary witness near the stick.

Each `OMIT` row fits seven measured controls and reports the excluded key plus the same three witnesses. Indices 0 through 7 follow D-pad, START, B, A, C-up, C-down, C-left and C-right. A smaller training error alone can hide a large discrepancy elsewhere.

At `c39a3d1e` the grey gate missed vertically by +13.93 px with the old heights and +10.34 px with measured heights. It remained +10.31 to +10.80 px across the depth sweep and +8.85 to +11.38 px when omitting each key. The blue gate missed by +0.68 px with measured heights. Lens distance or a single suspect key cannot explain the grey residual in this model. Check control and rim heights together on a physical donor before moving the module. These observations supply no dimensional tolerance.

## Inspect and export a switch coupon

Run `n64_inspect lr-board` for the [unpowered L/R daughterboard](shoulder/README.md). Check its two plated terminations and open contact gap before fitting the web. The same bare board serves both shoulders.

Run `n64_inspect four-lr-wires` for the [open terminals, webs and formed leads](shoulder/README.md#inspect-the-mounted-webs-and-leads) on both shoulders.

Two vertical probes within the clear centre of the D-pad bearing measure the finished rocker and laminate from opposite directions. The proposed resting separation is 0.200 mm. This checks the assembled nominal geometry. The [bearing and switch report](../n64_cad_compile/qualification/joints/README.md) treats manufactured tolerances and the open margin separately.

Run `../inspect/n64_inspect switches` from an empty review directory. This explicit command writes twenty section images and two pairs of parts for bonding trials. The ordinary `all` image set excludes coupon export. Review the [proposed switch stack](../../consoles/n64/hardware/board/controller_reference.md#proposed-switch-stack) before fabricating anything.

| Output | What to inspect |
| --- | --- |
| `sw-rocker-ud.png`, `sw-rocker-lr.png` | Entire rocker and both corresponding recess lips at 0.032 mm pixel spacing. Up is to the right in the first cut. The second looks toward the cord with the A button side to the right. |
| `sw-1.png` through `sw-4.png` | D-pad resting on each head, two exposed electrodes and open gap beneath the conductive insert |
| `sw-5.png` through `sw-11.png` | Start, B, C-left, C-up, A, C-down and C-right in electrical order |
| `sw-load-a.png`, `sw-load-down.png` | Full A stack and one of two lower D-pad feet beneath SW4. Both show the seat, board underside and lower wall together. |
| `sw-load-start-left.png`, `sw-load-start-right.png` | Both START feet and Z leads in separate transverse sections. The left cut lies behind the stem. Use the right cut and `sw-5.png` for the stem. |
| `sw-z-web.png` | Through the right-hand Z electrode at X = 0.801 mm, showing the pill and paddle at rest |
| `sw-z-slide.png` | Across both shoes at Z = −13.03 mm, showing the 1.20 mm laminate in a 1.50 mm channel |
| `sw-z-rib.png` | Through the right support and end stop at X = 3.21 mm |
| `z-switch-web.step`, `z-switch-web.stl` | Rear silicone web, open at the seat |
| `z-switch-insert.step`, `z-switch-insert.stl` | Rear conductive insert in the web frame |
| `switch-web.step`, `switch-web.stl` | Hollow silicone web, matching 16-sided head and skirt |
| `switch-insert.step`, `switch-insert.stl` | Conductive disk in the same board frame as the web |

The four load sections look toward the cord, with the A side to the right. The [support datums](../../consoles/n64/hardware/board/layout/controller/backing.omg) place each plane 0.001 mm forward of the land axis. Pixel spacing is 0.027 mm. Compare the wire cross sections with the [continuous clearance checks](../n64_cad_compile/qualification/joints/README.md#switch-support).

The numbered front switch sections look along −X with the cord to the right. Each plane is 0.001 mm off the switch axis to avoid coincident vertices. Pixel spacing is 0.018 mm. The centre ray includes any lettering or recess. Compare it to a second height sample 0.35 mm beyond the nominal bore toward the cord, or beyond the end of each D-pad arm. Local slope and the choice of rim station affect the reported difference. [The inspector](key_coupon.omg) separately checks the decoded undersides with eleven upward rays. After assembling the board it checks both copper boundaries 0.010 mm to either side, the resting gap and bond height. A missing surface, 0.001 mm or greater position error, open row, reversed interval or overlap fails the command. The position threshold compares numerical geometry only.

For the front pair use the same origin at the centre of the laminate's upper face under the key, +Z toward the presser, +Y toward the cord. Use millimetres for the binary STL. Both STEP exports are faceted. Joining the web and disk at Z = 0.790 mm leaves the disk 0.455 mm above 0.035 mm copper. Keep the two imported parts in registration. Their surfaces match the resting workbench mesh. These coupons omit the carrier, counterface plating process, adhesive and tooling allowance. Measure the force, assembled height, resistance and return under the intended service conditions. An exported coupon does not qualify the controller for production.

For the [rear pair](../n64_cad_compile/controller/controls/rear/README.md), place the coupon origin at controller (0, 21.20, −13.50) mm. Local X, Y, Z correspond to controller +X, +Z, −Y. The bond plane is 1.185 mm from the board. Inspect the three rear sections at 0.022 mm pixel spacing. The [probe](key_coupon.omg) checks the split, both lands, insert, web head, board, shoes and paddle in the assembled scene. In the workbench the rear board travels with the keeper. Main PCB visibility counts for part 38 exclude that separate switch. Check these sections independently.

Use `n64_inspect z-board` for the [unpowered rear PCB, Gerbers, cut sheet and wire views](rear/README.md). The command checks the leads against the moving paddle, shell, installed Pak, mounting holes and actual J5 bores. Run `--group RearBoardTests::run` to check the split, isolated wiring, J5 holes, U1 connection, mask windows and a failed wire route.

Use `n64_inspect j6` to export the [unpowered six-way breakout](j6/README.md), run wire and spindle sweeps and inspect the adhesive joint, plated holes and probe lands. Use `--group StickBoardTests::run` for the regression tests.

## Inspect CPU and RCP probe cards

Run [`n64_inspect probe-cpu` and `probe-rcp`](donor/README.md) for separate unpowered boards with isolated terminals. The RCP design reaches a proposed 0.150 mm gap. The default 0.200 mm clearance fails on 156 adjacent pairs.

## Compare the Game Pak fixture with donor hardware

Run [`../inspect/n64_inspect pins`](edge/README.md#check-the-four-donor-exports) with the CPU-03 schematic and three board exports. Use `GamePakPinTests::run` for the corresponding synthetic regressions.

Run `../inspect/n64_inspect packages p6.d356` to [check a rigid lead pattern](../../consoles/n64/hardware/board/motherboard_reference.md#rigid-package-fit-on-the-reproduction) against the 280 CPU and RCP lands on the revision 03 reproduction. The proposed full-coverage gauge and two independent community drawing projections all fail. [Bank pitches and coupon dimensions](../../consoles/n64/hardware/board/motherboard_reference.md#compare-community-package-drawings) explain where the proposals differ.

Run [`../inspect/n64_inspect fingers`](edge/gauge/README.md) from a separate directory to generate the passive, two-sided 50-channel continuity coupon and its bench sheet. Pass a KiCad IPC-D-356A export to check the finished terminal geometry. Use [`../inspect/n64_inspect pressure`](edge/socket/README.md) for a separate proposed opposing spring pair, force estimates and limiting gauge dimensions.
Run `../inspect/n64_inspect receiver` to generate and verify the [passive P6 mounting coupon](edge/receiver/README.md). It preserves the complete drill pattern for a loose socket and keeps the bare terminals isolated. Keep power disconnected.

Use `../inspect/n64_inspect eight` in a separate empty directory to write the [keyed eight-position trial](edge/README.md). Keep it unpowered. The plain 50-channel gauge must stop at the bridge on this trial guide.

Run `../inspect/n64_inspect mating` from the review directory. It projects the fixture blades onto the dual-row card and checks measured drill strokes against the trial CPU routing. Read the [position map, voltage conflicts and survey limits](edge/README.md) before any fit trial. Keep both designs unpowered.

## Inspect J1 and the Pak

Run `../inspect/n64_inspect socket` from the review directory. The [mating study](../../consoles/n64/hardware/enclosure/controller/socket/README.md) explains the force estimate, guide offsets and manufacturing limits. The command verifies the 44 openings in the assembled substrate and reports contact registration over a 6 mm withdrawal. It is also included in `all`.

| Output | What to inspect |
| --- | --- |
| `j1-empty.png`, `j1-mated.png`, `j1-tails.png` | Unloaded guides, seated card, tab fit and unsoldered tail protrusion |
| `j1-free.png`, `j1-loaded.png`, `j1-alternate.png`, `j1-tab.png` | 16 µm row spacing through the staggered contacts and right ground tab |
| `j1-entry.png`, `j1-engaged.png` | 4 µm spacing through the bevel at 3.50 mm withdrawal and the plated land at full seating |
| `j1-installed.png`, `j1-locating.png` | 34 µm spacing through the shells, substrate, guide, carrier and right locator |

Section images look along −X with the cord to the right. Grey represents casing and shield, brown the controller board, dark plastic the socket, green the Pak and gold the contacts. The command rejects empty cuts, unclosed or reversed intervals and overlapping material on sampled rows. This is a selection of planes and heights. It cannot prove clearance everywhere, account for manufacturing variation or verify the spring stock.

## Find a board opening

Run `../inspect/n64_inspect visibility` from the same review directory. Use an empty directory to avoid old PNGs. It builds each populated device independently and prints the rest transform, count, first 16 hits in scene millimetres and unit ray directions. If a board is exposed it saves the first view in `controller-exposure.png` or `console-exposure.png`. The sampled line passes through the image centre. A subpixel gap may appear only at high magnification. No aperture exemptions apply. This command reports observations and returns a process error for missing geometry, failed scans or failed file writes. Check the exposure count itself for the design decision.

In `pak`, `sealed` and `all`, [PAK_SUPPORT](view/pak_support.omg) checks the loaded handset after resolving the joints. The removable cap projects below the inclined lip, so the [support solver](../../consoles/n64/hardware/enclosure/controller/n64_controller_loft.omg) uses every lower shell and cap vertex. The assumed mass centre is (0, 14, −12) mm in board coordinates. The three gravity reactions must each carry at least 1% in this idealised contact triangle. Match all three points within 0.001 mm to the placed shell or accessory. Require both parts to touch, every contact to remain 1 mm clear of its counterbores and all rigid non-bearing parts to clear by 0.25 mm. The cable may touch. Any penetration beyond 0.001 mm fails. [CartridgeTests](cartridge_tests.omg) exercise a moved cap, a trigger and cable touching the plane, missing witnesses, a lifted shell and an overly close counterbore. The open views hide the Pak in the assembled pose so the camera stays registered. The hardware audit separately solves the empty shell. Verify mass distribution, deflection, rocking and cable load on a specimen.

Use `pak` for a rear and quarter view with the Controller Pak installed and two views with it removed. Only the removable assembly is hidden in the open views. The turntable rotates both camera and model when the camera is below or inverted.

Use `detail` for the forehead, rear trigger, left board clamp and cable seat. Check the recessed cross and its surrounding rim in `drive.png` from both `four-detail` and `trace-detail`. Use `all` for the complete rotation and detail set. The separate `visibility` scan only saves images if a ray hits a board.

Run `../inspect/n64_inspect sealed` to check both ray surveys and the assembled views in one command. It omits the two open Pak views, where the exposed socket is intentional. Every populated view reports how many opaque pixels belong to the board or its mounted components. If there is a hit, inspect the first pixel and its approximate position in local millimetres reconstructed from raster depth. Missing targets, empty frames, failed writes, a ray hit or even one exposed board pixel fail the run. A clean result only covers those lines of sight. Inspect the PNGs against the reference views and try additional angles before accepting a change. Intentional external connector contacts, thermal paths and release clearances need separate checks.

## Export the rear connector inserts

Run `n64_inspect inserts` in a clean writable folder. The [exporter](inserts.omg) produces 42 binary STL and 42 faceted STEP files. Retain the assembly coordinates in millimetres, with +Y up, +Z towards the front, and the same origin as the [insulating housings](../n64_cad_compile/console/rear/README.md).

| Prefix | Pieces | Location |
| --- | ---: | --- |
| `p4-blade` | 6 | Power socket, numbered at the [board terminals](../../consoles/n64/hardware/board/layout/rear_terminals.omg) |
| `p7-blade` | 12 | A/V socket, including the six isolated contacts |
| `p7-spring` | 12 | Seated A/V plug leaves |
| `p4-insulator` | 6 | Insulating guides in the removable power plug |
| `p4-sleeve` | 6 | Square-bore sleeves in the guides |

Run `n64_inspect p7-free` to export another twelve STL and STEP pairs under `p7-free-01` to `p7-free-12`. These replace the seated leaves in a withdrawn plug at the same plug datum. Keep the housing and compare the clamped tail before moving the whole plug. The viewer instances one welded seated shape and moves it rigidly with the cable, including in exploded views. Use the [A/V spring study](../../consoles/n64/hardware/enclosure/console/rear/README.md) for loads and motion. Run the [regressions](edge/av_test.omg) with `--group AVLeafTests::run`.

The viewer and export use the same [formed stock](../../consoles/n64/hardware/enclosure/console/rear_contacts.omg). Export rejects open, degenerate or topologically inconsistent pieces. Inspect the metal as inserts within overmould envelopes. Do not subtract the entire insert from a housing and assume it will retain the metal. The assembly lacks fixation hardware for the six anchor positions, as well as a measured spring law, contact pressure, production fits and electrical qualification. Keep the [board and mating trials](../../consoles/n64/hardware/board/supply.md) unpowered.

## Inspect the plotted copper

The last line compares independently numbered J1 and EDGE1 positions with every terminal on each footprint, then verifies their circuit assignments. Expect eight for the proposed SMT fixture. The [50-position donor connector](../../consoles/n64/hardware/enclosure/console/edge/README.md) has different banks, contacts, spacing and wiring. A fully mapped trial patch gives no electrical interchangeability claim.

Run `build/inspect/n64_inspect copper` after building the inspector. This mode builds just the bare motherboard substrate mesh. It needs no assembled scene, capture directory or emulator. It constructs the controller, motherboard and cartridge boards, checks the model DRC and nominal connectivity, then emits and reopens Gerber copper and Excellon drill data in memory.

NUS-005 uses the [registered profile](../../consoles/n64/hardware/board/controller_profile.omg) for both the physical model and the electrical writers. Expect 106 chord edges. `edge_violations` counts features outside the footprint or too close to an edge. `first_kind` identifies pads (1), tracks (2), holes (3), vias (4), zones (5) or package boxes (6). `first_index` is zero-based in that collection.

For the [simulation motherboard](../../consoles/n64/hardware/board/motherboard_reference.md#via-bearing-surfaces), `solderable_lands` checks the copper edges of all 154 rectangular pads against all 128 barrels, including the ones on the same net. Require at least 250 µm on each side before mask expansion. `too_close` includes overlaps. A failure prints the first zero-based pad and via indices. The [package tests](../../consoles/n64/hardware/board/layout/packages_test.omg) also repeat this survey on the pre-escape geometry with 89 drill and 90 annulus hits.

The [drilled substrate survey](substrate.omg) checks the emitted mesh in board coordinates. Expect a 218 × 137 × 1.6 mm envelope, 14 open mounting bores and 128 open plated drills. It casts through each axis and measures the bore radius in four directions at mid-thickness, allowing the expected polygon chord loss and 1 µm of rounding. For the slotted anchor the inspector casts through both tool endpoints and the midpoint and measures both end radii and tangent walls. The old via locations at U1.6 and CE1.1 must now meet substrate. On the first bore failure the counts stop before that bore in its group. A packet larger than 18,432 vertices or 36,864 opaque indices fails. These samples check geometric registration. Plating and minimum wall stock require separate verification. The [Psi test](mechanics_tests.omg) keeps the full outline and all four Joybus axes but uses one mounting hole, a routing via and the slotted anchor for the mesh, then puts a drill back under U1.6 as a negative control.

The [diagnostic](copper.omg) samples connectivity at 25 and 10 µm. Each contact is one pad or one via on one copper layer. The command fails on a failed check or a change in contact or connected-component count between pitches. For a split net it reports the first open net ID. For unconnected copper it reports the first island's layer and grid coordinates. Layer indices follow Fabrica's board model with top, bottom, In1 and In2 numbered 0 through 3.

The controller also checks the [eleven elastomer contacts](../../consoles/n64/hardware/board/controller_reference.md#proposed-switch-stack). Require all 50 geometry checks, positive open and closure reserves and the intended 19 selected contacts. The crush figure is the deformation required of the head at a stroke endpoint. Verify compliance, electrical continuity and service life on hardware.

The model assumes plated via barrels. Sampling can miss defects smaller than the grid. A pass says nothing about supplier process limits, component sourcing, signal integrity or correct circuit function. The controller remains a prototype. Its [socket audit](../../consoles/n64/hardware/board/controller_reference.md#pak-socket-and-unresolved-wiring) checks 32 plated contacts and both slotted shield grounds. Plated and nonplated files are read back separately. The inspector rejects unfinished Pak signals, missing or misassigned U1 terminals and single-terminal nets. It also checks the installed clamp seats and rocker disk. Rebuild the [routed controller](../n64_routing/README.md) whenever the placement changes. Prototype export cannot establish a functional board.
