# NUS-01 Game Pak

Build a mechanical prototype of the two case halves around the [96 × 56 × 1.2 mm board](../../../consoles/n64/hardware/board/layout/cartridge.omg). All dimensions use millimetres. The mouth sits at Y = 25.30 and the card edge at Y = 26.80 in the console assembly. Use Z = −35.50 for the split plane. Positive Z faces the label.

| Task | Start here |
|---|---|
| Change the capsule, roof, grooves or label pockets | [Body and tools](body.omg) |
| Check die cut, adhesive support and door clearance | [Laminate checks](laminate.omg), [stock and pocket outlines](../../../consoles/n64/hardware/manufacturing/trial_stock.omg) |
| Check the installed lip against both archived surfaces | [Opening measurements](opening.omg) and [limits](../../../consoles/n64/hardware/enclosure/console/README.md#game-pak-assumptions) |
| Check insertion through the roof and guide | [Chute and withdrawal](chute.omg), [guide and hinge travel](../console/cartridge_guide.omg) |
| Trace the measured case and label clearances during withdrawal | [Lower seat study](withdrawal.md) |
| Inspect the CPU J1 spring, toe and insertion sweep | [Terminal checks](terminals.omg), [mating dimensions and evidence](../../../consoles/n64/hardware/enclosure/console/edge/README.md) |
| Compare assembled heights above the PCB | [Portable slot and cartridge registration](seating.md) |
| Move the screw seats or change the probes | [Assembly and release checks](assembly.omg) |
| Change the mounting pattern | [Board drills](../../../consoles/n64/hardware/board/layout/cartridge.omg), [shared datums](../../../consoles/n64/hardware/enclosure/console/nus001_datums.omg) |
| Change the RF sheets, fasteners or spacers | [Sheet punches](../../../consoles/n64/hardware/enclosure/peripherals/nus01_shield.omg), [turned parts](../../../consoles/n64/hardware/enclosure/peripherals/nus01_fasteners.omg) |
| Review the stack or disassembly | [Scene assembly](../../../consoles/n64/hardware/enclosure/peripherals/n64_cartridge_mesh.omg), [travel tests](../../n64_mechanics/cartridge_tests.omg), [guide and doors](../../../consoles/n64/hardware/enclosure/console/README.md#game-pak-assumptions) |

Run the [pinned compiler build](../README.md#regenerate-and-inspect) from Nostalgia. Use `build/n64-compiler/n64_cad_compile cartridge` for this pair. The `all` target includes it. Inspect `build/n64_cart_front` and `build/n64_cart_rear` as STL or faceted STEP. Promote both generated `_asset.omg` files together to [assets/cartridge](../../../consoles/n64/hardware/enclosure/assets/cartridge/). Both halves must pass connected shell and non-neighbor separation checks. Independent sections measure the crest and rolled lip, parting edge, blind pilot, through bore, head seat, recesses and grooves on the finished solids.

The `cartridge` target also checks the two boards, lateral registration throughout the inserted band of the 64.50 mm tongue and fastener clearance over the parallel stroke. It exports one unloaded console J1 contact at X = −28.00 in `build/n64_j1_contact.stl` and `.step`. Review the 51,712-position CPU_J1 tolerance sweep, seven nominal travel reports, heel and tip positions and [stock tolerances](../../../consoles/n64/hardware/enclosure/console/edge/README.md). The free solid is a forming target. The loaded preview uses the same strip at seated deflection. Compile the `console` target for the mating guide.

## Evidence and departures

The [installed-cartridge photo by Céréales Killer](https://commons.wikimedia.org/wiki/File:Nintendo_64_with_Mario_Kart_64_cartridge_20040725.jpg) shows the crown, paired flutes, rounded ends and exposed height. The [SummerCart64 enclosure](https://github.com/Polprzewodnikowy/SummerCart64/tree/a1e7996d2cbece686820a5c785029c68514f17b0/hw/shell) is an independent hardware design. Cross-sections of its published front shell show an overall width of 116, height of 75.99, half-depth of 9.00, label bed inset of 0.20, grooves near X = ±34, a crest drop of 5.66 at X = 42 and an approximately 0.80 radius edge return. These are comparisons with that revision. No source mesh or artwork is embedded. Factory dimensions remain unverified.

Our 114 × 76 × 17.20 body leaves 0.35 lateral and 0.50 front and rear clearance in the lower guide, before tolerances. The 159 radius crown blends into the two faces with a 0.80 radius return. Each half has a 0.18 edge break on the crown. The front bed is 57.40 wide with rounded shoulders. The rear bed is 62 × 31. Both are 0.30 deep. The five-degree draw and three-chord 0.24 floor radius are proposed tooling choices. Six finished sections per half check the transition to the flat bed. The 0.015 allowance is a geometry regression tolerance. Confirm the draw and the transfer fit on physical coupons. Nominal wall thickness is 2.00 away from pockets, grooves, edge breaks and fasteners.

### Measure the rolled ends

The previous intersection trimmed off the round as each broad face turned toward the split. At 85.5° around the end, the crest fell by just 0.003 mm where the [independent front shell](https://github.com/Polprzewodnikowy/SummerCart64/blob/a1e7996d2cbece686820a5c785029c68514f17b0/hw/shell/sc64_shell_front.stl) fell by 0.167 mm. The [body](body.omg) now carries the door cam and the crown around the capsule in the same 41 sections. Each corner profile meets the local slope of the crown. The station roots spread from the end of the flat face to the split tangent. Use Fabrica’s `loft_turning` here. A fixed diagonal folded one triangle of each terminal band into the split wall despite a successful halfedge check. Check the finished halves for self-intersection after hollowing and trimming.

To repeat the [finished-section check](assembly.omg), read the uppermost and lowest Y at both ends. Measure height h upwards from the mouth on each shell.

1. For the donor front use X = ±(49 + r sin θ), Z = −r cos θ with r = 9 − inset. The mouth is at −12, so h = Y + 12. SHA-256 of the binary STL is `f7ffb27e53ab95321665bec0255cc70de8e6329c25c01822331bb97c0b5b4968`.
2. For the seated exports use h = Y − 25.30, X = ±(48.4 + r sin θ), Z = −35.5 ± r cos θ with r = 8.6 − inset and positive depth toward the front. Sample θ from 4.5° to 85.5° every 9°. Use the same insets on both designs. This compares local curvature independently of the different envelopes.
3. Compute the departure from the crown as `sqrt(159² − X²) − 83 − h`. Subtract its value 1.2 mm inboard at the same angle. At 0.125 mm inset the ten donor averages rounded to 0.01 mm are 0.38, 0.35, 0.31, 0.28, 0.25, 0.23, 0.20, 0.19, 0.17 and 0.17. Both proposed halves must stay within 0.09 mm at each end. At the mouth measure the rise from 1.2 to 0.125 mm inset directly. Require 0.30–0.52 mm. The original checks at the X = ±40 door contact lands still apply.

Across 60 front STL measurements at insets of 0.05, 0.125 and 0.25 mm, the RMS difference from the donor went from 0.237 to 0.082 mm and the maximum from 0.440 to 0.154 mm. The comparison includes faceting error near the silhouette. The rear uses the same outer round by design. The donor rear has a different profile. These are prototype checks against an independent design, without OEM tolerance data.

### Fit the cartridge labels

Run the [prototype exporter](../../../apps/workbench/nus001/export_cli.omg) to make `trial_front.svg`, `trial_rear.svg` and the matching `_die.svg` cutting silhouettes. Both sides use the same 64 × 56 mm sheet frame for print and cut. Print the [artwork](../../../consoles/n64/hardware/manufacturing/trial_print.omg) at 100% from the outward face. Cut along the die perimeter once. The [mesh](../../../consoles/n64/hardware/enclosure/peripherals/nus01_film.omg) mounts the same runs against the two seats and reverses the rear frame so the text reads from behind. Verify registration, adhesion and edge lift with actual stock.

The [unlabelled donor](https://github.com/Polprzewodnikowy/SummerCart64/blob/a1e7996d2cbece686820a5c785029c68514f17b0/assets/sc64_finished_example.jpg) shows the lip in front of a bare pocket. Use the two published shell STLs in the mouth registration above. At h = 68, 69 and 70, sample outwards on the front at 0.05 mm pitch. The last X on the 8.80 mm plane is 26.10, 21.35 and 15.05. The previous pocket gave 28.35, 27.75 and 24.75 on its plane, despite following the bend of the cartridge roof.

Use R115 at the cut mouth with a peak at h = 71.25 and tangent R3.20 shoulders. Check the centre and both sides at the donor stations on the [finished pocket](laminate.omg). Each must reach the support plane 0.15 below the donor edge and the outside wall 0.45 above it. The rectangular print field moves 2 mm down the face to fit the new arc. The printed runs keep their original dimensions and colours. All measurements include the 0.14 mm blank only where stated.

Two departures remain intentional. The donor's 0.20 recess would leave just 0.06 between the film and the passing door. Preserve at least 0.15 on both sides. Its rear recess is about 82 wide from h ≈ 13 to 53. Keep our 62 × 31 rear trial bed clear of the vertical flutes and the warning text within its existing cut. Neither donor label identifies a retail tooling revision.

Keep the assembly unpowered. Seat the front Nostalgia 64 artwork and the rear **DO NOT POWER** identification label directly on the flat floors. Total film, print and adhesive thickness is 0.14. The front blank is 55.60 wide from h = 15.40 to the crown at h = 70.35, with R114.10 top and R2.30 corners. The rear is 60.20 × 29.20 about h = 32.00 with R1.10 corners. Both centre on X = 0. The [die and pocket](../../../consoles/n64/hardware/manufacturing/trial_stock.omg) share this local frame. Add the mouth height only when positioning the die on the case. At a mouth height of 25.30, the lower edges lie at Y = 40.70 and 42.70.

| Side | Bed Z | Exposed Z | Flat land at CAD edges | Flat land at full radii | Door plane clearance |
|---|---:|---:|---:|---:|---:|
| Front | −27.20 | −27.06 | 0.627 | 0.625 | 0.160 |
| Rear | −43.80 | −43.94 | 0.646 | 0.637 | 0.160 |

Read both `LAMINATE` lines from the cartridge compiler. [The check](laminate.omg) verifies centre seating, extracts every directed boundary edge of the finished bed and checks the inward half-planes against both the CAD vertices and independently calculated die radii. Each must retain at least 0.60 of flat land, including corners. Every triangle above the bed must also clear the label laterally. A blank cut to the pocket mouth overruns the floor blend.

The label must stay at least 0.15 inside the wall that stops the folded door. At nominal fit and ±0.245 play, both X ±40 strips still support the tip when the lower label edge clears the swept hub by 0.25. The specified 0.25 margin occurs at 7.40 of lift on the front and 5.40 on the rear. The check rejects a raised blank, excessive thickness, an overhanging bridge and a lower edge that outlasts wall contact. Clearances describe rigid nominal parts. Verify cut size, placement, adhesion, edge lift and repeated insertion on coupons.

### Register the mouth to the board

Use the published [back shell](https://github.com/Polprzewodnikowy/SummerCart64/blob/a1e7996d2cbece686820a5c785029c68514f17b0/hw/shell/sc64_shell_back.stl) and [matching board](https://github.com/Polprzewodnikowy/SummerCart64/blob/a1e7996d2cbece686820a5c785029c68514f17b0/hw/pcb/sc64v2.kicad_pcb#L10063-L10241). In a mouth-to-crown section of that shell, the lower rim lies at −12.00 and the Ø2.50 bores at X = ±47.50 are centered at −3.25. On the donor board these mounting axes lie at drawing Y = 128.25 and the finger edge at 125 + 10.50. The 8.75 shell distance minus the 7.25 board distance gives **1.50 of recession**. This registers the pair using physical holes. It provides no OEM tolerance.

The earlier board protruded 7.70 below our shell. The first recessed design put the card edge at Y = 30.50 and the lip at Y = 29.00. Lowering both by 3.70 preserves the 1.50 setback and places the crest at Y = 101.30. Retain the trial board’s Ø3.00 drills at X = ±42, 40.80 above the card edge. The bosses, spacers and RF holes meet at Y = 67.60. The [J1 receiver](../../../consoles/n64/hardware/enclosure/console/edge/README.md#routed-mating-edge) supports the tongue inside the shell.

### Check the exposed height

Use [`n64_inspect loaded`](../../n64_mechanics/README.md) and compare both installed views. The fitted landmarks include both walls at deck level and exclude the crest. Read first and last neutral samples in the outside wing away from the grooves, decal and specular edges. In the upper 285 rows require alpha above 180, red in 91–224 and an absolute red to blue difference under 23. The observations below use the single-sample images.

| View | Landmark RMS | Columns | Model crest | Model base | Excess height |
|---|---:|---|---|---|---:|
| [Evan-Amos](../console/controls/README.md), `loaded-unplugged.png`, 1600 × 859 | 7.56 px | 1270–1300 every 10 | 21–23 px above | 12–13 px above | 8–10 px |
| [Second camera](https://github.com/KevinDaCruz/antunes-front/blob/c87df4c2bfb15190f00d478a599d624f963086c3/public/products/nintendo-64.webp), `alternate.png`, 800 × 800 | 1.55 px | 410–430 and 565–575 every 5 | 0–1 px below | 6–8 px below | 6–8 px |

Before the throat revision the same columns showed 13–15 px of excess height in the Evan-Amos view and 8–9 px in the second view. Both views still show too much exposed height. The base moves in opposite directions between the registrations. The [guide floor](../../../consoles/n64/hardware/enclosure/console/README.md#game-pak-assumptions) already ends 0.25 mm below the lip. Measure board height, J1 seating depth and front deck height together on hardware before moving the assembly.

### Separate exposed height from insertion depth

For a second reading of the same views, follow each vertical flute from its top shoulder to the deck. Use the single-sample images with the three visible port marks at Y = 31.40, as in the comparison above. Coordinates start at pixel (0, 0) in the top left. At three columns either side of each point, find the last descending crossing of the red threshold within ten rows. Interpolate between adjacent rows, average the two readings and subtract top from bottom. Use top and bottom thresholds 153 and 70 on the first photo, 125 and 70 on the second, 169 and 104 on the renders.

| View | Left top → bottom | Right top → bottom | Left / right span (px) |
|---|---|---|---:|
| Evan-Amos | (1049,58) → (1050,188) | (1261,134) → (1260,264) | 126.31 / 128.25 |
| `loaded-unplugged.png` | (1050,40) → (1054,178) | (1269,113) → (1268,253) | 140.03 / 141.43 |
| `heldout.png` | (1047,37) → (1051,180) | (1270,109) → (1270,253) | 144.22 / 145.49 |
| Second photo | (440,196) → (434,254) | (561,200) → (550,255) | 58.34 / 57.02 |
| `alternate.png` | (439,193) → (431,258) | (561,196) → (549,260) | 66.32 / 66.26 |
| `heldout-alternate.png` | (438,195) → (431,259) | (560,196) → (549,260) | 65.57 / 65.31 |

Moving the columns two through six pixels from centre and shifting both thresholds by −5, 0 and +5 leaves over 8.5 px excess on the first view and 6.6 px on the second. The [four pinhole fits](../../n64_mechanics/landmarks.omg) project a 1 mm drop from (±34, 100.922, −27.1) as 3.05–3.18 px and 1.45–1.49 px respectively. Dividing the nominal excesses by those local scales gives roughly 4–6 mm. This estimates the size of a visible discrepancy. Reflections, perspective, the shape of the opening, lens distance, and the shared walls used to fit these cameras can all affect it.

The [populated OpeN64 comparison](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/images/FullyAssembledComparison.jpg) gives a useful counterexample. In its 3343 × 1735 frame the two slot centres are near (858.5, 438) and (2549.5, 422). Assume each lies normal to the [drill midpoint](../../../consoles/n64/hardware/board/motherboard_reference.md#what-the-available-data-establishes) at drawing (137.85, 46.065). Register each board independently to the same eight planar holes and vary the assumed image centre and distance. Solve for height along that normal by minimizing image distance to each slot centre.

| Assumed principal point | Focal lengths (px) | Drill RMS (px) | Apparent lip heights above PCB (mm) |
|---|---|---|---|
| (1791, 787) | 2100, 2102 | 1.86, 1.08 | 14.30, 13.91 |
| (1671, 867) | 2674, 2673 | 2.50, 1.38 | 22.57, 15.62 |
| (1831, 947) | 3050, 3053 | 1.44, 0.87 | 21.77, 22.49 |

Each pair reprojects the slot centres within 1.8 px. The left board is a different revision. The crop, lens distortion, drill match, bracket height and internal stop depth remain unverified. Even an accurate lip height would leave insertion depth unknown.

<details>
<summary>Repeat the parallax comparison</summary>

Use [Fabrica registration](https://github.com/CathedralOS/Fabrica/blob/main/source/rendering/diagnostics/registration.omg) with drawing (u, v) mapped to (u, 0, v). Subtract the principal point's offset from (1671, 867) from every observed pixel. Start at (137.85, 0, 94) with back direction (0.03, 1, −0.09). Fix near, initial and far distances at the same value. In the three rows above use 220, 280 and 320 mm respectively for the left board. Multiply each by 1.0142 for the right to approximate the same focal length. These are three sensitivity trials. The image contains no camera calibration.

| Drawing mm | Left board px | Right board px |
|---|---|---|
| 63.00, 53.09 | 184.8, 522.3 | 1787.8, 514.4 |
| 212.85, 52.98 | 1647.5, 510.9 | 3219.4, 488.3 |
| 62.96, 103.84 | 219.4, 1012.7 | 1795.2, 994.5 |
| 212.85, 103.66 | 1655.1, 991.8 | 3205.3, 969.8 |
| 152.88, 154.07 | 1103.6, 1466.5 | 2634.0, 1439.9 |
| 212.88, 132.59 | 1660.0, 1258.1 | 3195.0, 1238.0 |
| 212.90, 59.93 | 1648.0, 577.9 | 3219.0, 555.1 |
| 85.93, 36.22 (slot midpoint) | 400.0, 351.3 | 2003.0, 348.8 |

</details>

Measure the receiving board surface, blade carrier, tongue stop, guide floor, hinge and deck on one assembled donor. The [installed trial](seating.md#installed-trial) puts the board, carrier, tongue stop, guide floor and hinge at Y = 16.80, 33.30, 26.80, 25.05 and 47.20 respectively. The roof height varies across the opening. The keyed collar reaches 34.25. The [jaw](../../../consoles/n64/hardware/enclosure/console/edge/assembly.omg) stops the tongue. Lowering the shell alone by only 0.25 would spend the entire lip gap.

## Seated and split views

The two shells use a shared local coordinate system. Each FCAD contains paired visibility with and without the opposite half, estimated from 32 hemispherical samples per corner up to 9 mm away. [Pose setup](../../../consoles/n64/hardware/enclosure/peripherals/n64_cartridge_mesh.omg) switches channels when the fasteners release and the halves separate. The calculation omits the board and guide. Use the [independent tracer](../../n64_mechanics/README.md) for the assembled view. Check groove and bed dimensions on the STEP or STL, which are independent of the visibility calculation.

## Fit trial

1. Put a 0.40 sheet against the two front bosses. Punch 3.40 square holes at the board drill centres, X = ±42, Y = 67.60. The [RF sheets](../../../consoles/n64/hardware/enclosure/peripherals/nus01_shield.omg) extend from 10 above the card’s leading edge to 2 above its upper edge. This gives Y = 36.80–84.80 on the 56 mm card.
2. Use 1.20 nominal support stock. Verify the bare core and finished stack separately against the [contact screen](../../../consoles/n64/hardware/enclosure/console/edge/README.md#incoming-dimensions-and-residual-risks). Sandwich the board between insulating spacers with 5.80 outside diameter and 2.30 inside diameter. The label side takes two 4.60 spacers. The rear takes two 2.80 spacers. Add the second punched sheet and close the screw half.
3. Fit two M2 × 14 fastener envelopes from the rear. The nominal head is 4.00 × 1.90 with a 1.50 hex drive. Head seats are 4.50 across and 2.25 deep. Check 2.05 nominal engagement and 0.20 remaining depth in the blind 1.70 pilots. Only the thread root is modeled inside the pilot. In each finished half probe Z at X = ±42, Y = 67.60. The rear bore passes through. The front retains 0.75 of stock from Z = −27.65 to −26.90. Move up 1.50 to check the rear head seats at Z = −41.85.
4. Confirm insertion and dust door travel with the unpowered board gauge. The workbench moves the entire cartridge vertically before separating the members along their screw axes. Screw envelopes travel with the rear cover and insulating spacers with the board.

Review driver access, thread form, insert or tapping process, clamping load, creep, RF bonding, clearances under tolerance and retention at the mouth before manufacture. Spacers, screws and punched sheets are assembly geometry and are outside the two printed case exports. The electrical example has eight representative contact axes. Verify the pinout and connector independently before wiring or applying power.
