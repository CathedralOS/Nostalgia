# NUS-005 qualification

[Compiler and toolchain](../README.md) · [Geometry](../controller/README.md) · [Board sources and license](../../../consoles/n64/hardware/board/controller_reference.md) · [Fabrica API](https://github.com/CathedralOS/Fabrica/tree/main/source/factory/qualification)

**Mechanical prototype. Manufacturing release is blocked.** This adapter applies Fabrica’s general checks to one controller. All dimensions are millimetres unless a unit is shown. Y is up and +Z points toward the player. The controller has its own origin.

All reported witness positions use the **assembly frame** of the
exported STL. Face indices address those same triangles. [The fixed
fixture](../controller/fixture.omg) projects a copy of each finished
shell into the drawing frame for the archived grip, crown and deck
comparisons. Relative drops, reach and section errors refer to those
original drawing directions. Axis 2 in the deviation array denotes drawing Y
and axis 3 denotes drawing Z. Draw, shadow, motion, tool access and
board fit continue to use the physical assembly.

## Run headlessly

Use the [pinned Omega compiler](../README.md#toolchain) with sibling repositories. Run from the Nostalgia root to resolve the board references. Use a clean output directory for comparison. A failed run may leave partial files.

```sh
omega build --offline --build-dir build/n64-compiler tools/n64_cad_compile/build.omg
build/n64-compiler/n64_cad_compile qualify
build/n64-compiler/n64_cad_compile verify
```

- `references` checks [the raw paired targets](shape/README.md#check-the-targets-before-fitting-a-symmetric-part) before allocating the CAD workspace. It writes no files. Exit 0 means no conflict detected, 1 means conflicting targets, and 2 means invalid input. The archived deck currently returns 1. Both qualification modes print the same comparison and proceed with the original checks when targets conflict.
- `qualify [sheet]` exits 0 when it writes a complete report, including failed or unresolved checks.
- `verify [sheet]` writes the same report and exits 1 with `QUALIFICATION_BLOCKED` unless all obligations are proven and a donor is identified. A single measured article remains sampled. The current prototype is expected to block.
- Both check the length and SHA-256 of the pinned KiCad and STEP references before writing any part. A missing or changed file prints `QUALIFICATION_INPUT_INVALID` and its path. The report binds the same bytes read at startup. Existing output files may belong to an older run.
- Both exit 2 on bad input, compilation or output errors. Keep the original measurement log outside `build/`. Discard outputs from an unsuccessful execution.
- `controller` and `all` still compile geometry without the qualification phase. No checking code or report buffers run in the emulator.

| Investigation | Source | What to inspect |
| --- | --- | --- |
| Reproduce a candidate | [run.omg](run.omg) | Exported files, hashes, exit conditions and outstanding requirements |
| Check tool survival | [features.omg](shape/features.omg) | Expected roles on finished faces after every operation |
| Follow the finished face and its boundary | [Surface relationships](shape/deck.omg), [independent STL regression](../review/README.md) | Continuous front, left and right turns, reach to the shoulder |
| Investigate a crease or wall | [Shape checks](shape/README.md) | Unresolved triangle pairs, limiting wall faces and archive registration |
| Check the substrate | [board.omg](board.omg) | Reviewed KiCad and STEP bytes, stock and all ten NPTH positions |
| Reconcile fit and strength | [Joint map](joints/README.md), [locator.omg](joints/locator.omg) | Separate H2/H7 location, H1/H6 clamp and mean pressure |
| Trace the whole PCB outline | [perimeter.omg](joints/perimeter.omg) | Every edge through the stock band, including rotation and part tolerances |
| Bound moving surface clearance | [rocking.omg](joints/rocking.omg) | D-pad sweep with free and coupled plunge |
| Follow a hinged shoulder | [Paddle, sockets and motion](../controller/shoulder/README.md), [evidence](joints/shoulder.omg) | Whole-stroke shell and bare-board separation, sampled bearing material, axial overlap and assumed wear, switch plate insertion, J3/J4 leads and local wall sections |
| Inspect the shoulder walls and arch lips | [Local sections](joints/films.omg) and [split outline](../controller/deck/registration.md#refining-the-split-outline) | 4228–4229 and 4260–4261 share a spatial index on each finished shell |
| Inspect seats and travel | [assembly.omg](joints/assembly.omg) | All seven screws, pilot, radial paths, H1/H6, rocker to contact plane |
| Inspect the screw wall | [web.omg](joints/web.omg) | Three bearing sections, mouths at axes 6 and 7, common seat widths and mean pressure |
| Compare processes | [process.omg](process.omg) | PA12 printing, ABS tooling, locator pitch and load assumptions |
| Compare the exterior | [metrology.omg](shape/metrology.omg) | Archived stations, signed sections, projected tips, turning angle and distances both ways |
| Inspect locator spacing | [fixture.omg](joints/fixture.omg) | Analytic bored STEP gauge based on the reference drill coordinates |
| Conduct a physical trial | [trial.omg](trial.omg) | 58 required observations and the bench protocol |

## Interpret the files

`build/features.json` identifies every STL and faceted STEP for 22 finished controller and Controller Pak parts. It also lists one oversize lower pin blank, two [board reference files](../../../consoles/n64/hardware/board/reference/) and two analytic gauges for the locator and [upright shoulder guides](../controller/shoulder/interface.omg). The reference files remain in the board directory. The compiler re-encodes the six indexed meshes and the five corresponding finished STEP files while their paired geometry is resident. The indexed meshes retain feature ranges. The [delivery check](deliveries.omg) then rereads all 44 finished files after the last export, verifies each against the writer’s SHA-256 receipt and rejects missing, duplicate, unexpected or changed outputs. The other 17 pairs carry file digests only. A digest does not validate mechanical fit.

`n64_ctrl_lower_stock.stl` is an alternative machining blank for the lower shell. Its pins cannot enter the board until machined. A STEP exporter may renumber faces. The report’s face numbers are zero-based STL indices. For rocker sweeps the first face belongs to part 3 and its neighbor belongs to part 1.

`build/qualification.json` binds every check to the exact manifest. The same digest appears on `build/trial.blank`. Preserve all bytes and line endings. Change the plan revision in [run.omg](run.omg) when acceptance semantics change. The datum and tolerance choices are engineering proposals. The counts overlap when multiple statistics describe one feature. A sampled success leaves the corresponding obligation unresolved.

| IDs | Meaning |
| --- | --- |
| Part 1, 2, 3, 4, 5, 6 | Upper shell, lower shell, D-pad rocker, unpowered PCB gauge, locator gauge, lower machining blank |
| Part 7, 8 | Left and right shoulder keys in [assembly coordinates](../controller/shoulder/README.md) |
| Artifact 26 | `shoulder-gauge.step` is the unpowered contact plate gauge for both lower shell channels. See [installation](../controller/shoulder/README.md). |
| Artifacts 27–42 and 43–58 | STL and STEP respectively for part IDs 9–24, from the [grommet through the Pak card](deliveries.omg). |
| Artifacts 59, 60 | STL and STEP respectively for part 25, the bare [Z board coupon](../controller/controls/rear/README.md). |
| Feature 0, 1–7 | Whole part, screw axes in [fastener order](../../../consoles/n64/hardware/enclosure/controller/fasteners.omg) |
| 8–9 | H2 and H7 locating posts on the lower and its blank |
| 10–15 | D-pad, stick, Pak, PCB, Z, START |
| 16–21 | C up, down, left, right, A and B |
| 22–24 | Left and right inspection paths, central grip and spine. The two inspection paths lie on one continuous face. |
| 25–28 | C groove, left and right shoulder, cable |
| 29, 30 | Continuous exterior control deck and interior relief |
| 31–44 | [SW1–SW11 support lands, rocker pivot and second lands at SW4 and START](joints/README.md#switch-support) |
| 45, 46 | Z signal and return wire paths |
| 50–52 | Recessed badge seat, wordmark and C inscription |
| 53 | Stepped parting joint |
| 54–55 | Left and right arch lips on each finished shell. 4260 gives the sampled lower bound. 4261 checks usable measurements and unambiguous rays. A successful probe set can include misses and grazing exits. |
| 54–56 | Rear identification field, raised wordmark and model code |
| Checks 5192–5195 | [Lower support stock, registration reserve, underside clearance and Z wire paths](joints/backing.omg) |
| Checks 5201–5204 | [Front](../controller/controls/legends.omg) and [rear](../controller/controls/rear_legend.omg) stamp width, first backing exit and supplier resolution |
| Checks 5205–5206 | [Opposing walls](process.omg) of the D-pad well, C engraving and remaining stock |
| Check 5207 | [Straight pull](run.omg) of the three front marks |
| Checks 5208–5209 | [Directed withdrawal](run.omg) of the three front and three rear marks against the entire finished shell |
| Checks 6300–6309 | Drop, interruption, reach and registration to the archived contour |
| Checks 6310–6311 | Historical fixed targets for the deck face and two seams |
| Checks 6316–6317 | Connected face and seams at the [finished rim](shape/README.md#reach-the-side-of-the-finished-part) |
| Checks 6312–6315 | [Sampled front profiles](shape/front.omg) for lip concentration, arch lean limits and arch bow. The design limits are recorded as assumptions. |
| Checks 6318–6319 | [Horizontal bend sections](shape/README.md#measure-the-front-arches) on both sides of the upper |
| Checks 6320–6325 | Non-neighbor separation, housing and engraving wall bounds |
| Checks 4100–4251, 5100–5199, 6100–6299 | Assembly, process, archival comparison |
| 7101, 7200–7203, 7300–7317, 7400–7405, 8100–8157 | Feature survival, gauge, screw wall, open scope, trial |

For the patch witness, face and neighbor identify the right and left anchor faces on the same component. For each return seam they identify the two meeting surfaces at the outside anchor. The [form contract](shape/deck.omg) uses independently declared regions, a face-normal limit, constrained paths and the [rail checks](shape/deck_trace.omg). The limits describe design intent and do not establish an OEM manufacturing tolerance.

### Limits on interpretation

- The r20 plan registers the drawing against the board, checks both the slope and height of the rocker, and measures contact travel, wire clearance and stock at the switch supports. Inspect the [joint checks](joints/README.md) and the [blank](joints/locator.omg) before selecting a machining setup.

- The board has no copper or components. The pinned 140 × 60 × 1.60 mm KiCad gauge preserves 26 lines, eight arcs and ten drills. Match drills by dimension and position because the gauge renumbered its holes. H1/H6 in the donor correspond to screw axes 6 and 7. Board stock, solder mask, populated geometry and drill tolerances need supplier data. The [electrical reference](../../../consoles/n64/hardware/board/reference/electrical.md) has unresolved DRC findings. Simulation Gerbers cannot be ordered as this controller.
- Each bearing web is checked at 0.02 mm, one quarter and half the head height from the seat. The outer end of the nominal head has a separate continuity check for a 3 mm radius ring at axes 6 and 7. Measure head protrusion directly. The annular check alone cannot establish it.
- The r18 trial plan adds 5106 for blocked centroids and 5107 for uncertain orientations. The stratified 5104 may find no obstructions while 5106 records thousands. Both stay in the report. The oriented sample count excludes parallel and uncertain faces.
- Inspect `build/draw-upper.json` and `build/draw-lower.json` after `qualify`. Match `stl_sha256` against the corresponding shell before following a triangle index. Each [Fabrica diagnostic](https://github.com/CathedralOS/Fabrica/blob/main/source/factory/qualification/README.md) covers every centroid and groups obstructions and unsigned draft by feature. Check parallel and uncertain faces separately. A contact-free distance is an air gap. The tooling plan still needs a draw direction for each slide and release paths between samples.
- `build/shadow-upper.json` and `build/shadow-lower.json` independently clip opposing face projections along +Y for the same verified shell bytes. The [shadow report](https://github.com/CathedralOS/Fabrica/blob/main/source/factory/qualification/README.md#locate-trapped-tool-faces) retains every pair and rejects results above its 65,536-pair capacity. Check the STL digest and resolve both face indices through `features.json`. Inspect the largest `radius_mm` rows first, including `neither_centroid` pairs. Long air gaps can have very narrow projections. The radius describes one projected pair at its reported point and depends on triangulation.
- A line through two spans contributes once to the shadow area. Three spans contribute three pairs. Inspect the first entry before assigning a tool change. Keep the raw draft, obstruction, parallel and uncertain results. In particular the rear identification field and raised marks (54–56) may require a separate −Z action. The table always includes their Y shadows.
- The [process screen](process.omg) probes features 55 and 56 along −Z. It probes feature 51 in −Y from its inclined face. Four unmarked lands of the badge recess determine the plane for projecting the backing thickness. Check 5201 uses a nominal flank width at least as large as the rise of 0.22 mm at the rear and 0.24 mm at the front. This is a design assumption. Checks 5202 and 5203 compare PA12 and ABS tolerance floors with wall limits after discounting the stamp down to its lowest tagged vertex plane. Check 5204 leaves supplier resolution open. For any 5101 or 5102 failure, look up **both** face indices in the corresponding shell's feature manifest. Opposing flanks of the same stroke can be narrower than a structural section. These witnesses remain in the original survey with their original limits.
- Checks 5205 and 5206 use a 3 mm search along every shell centroid's inward normal. The first exit must be opposed within 30°. Only same-stamp pairs use 5201–5204 instead. Check the D-pad recess against the inner crown (10 and 30), the material inside the engraved C (52 to 52), and each shell's remaining material (feature 0). The latter includes mixed or untagged pairs. Before evaluating the cavity at signed X, the old upper measured a PA12 floor of 0.982 mm under the D-pad. The 96-stratum screen missed this failure. Probe spacing and grazing surfaces still limit coverage.
- Check 5207 uses the same one-degree ABS draw census as the whole part. Features 50, 51 and 52 each require every centroid to clear in the local sense of the Y axis and sufficient draft on every face. Parallel, blocked or below-draft faces count once. Uncertain orientation never produces a sampled pass. The whole-part count and the tooling limitations remain separate.
- Checks 5208 and 5209 test a [single withdrawal direction](https://github.com/CathedralOS/Fabrica/blob/d0ca91f/source/design/process/README.md#check-a-single-withdrawal-direction) for each finished marking against the rest of its own shell. The front uses +Y and the rear uses −Z. Read each `WITHDRAW` row for the least signed normal component, its face, obstruction count, area and unresolved cases. Check 5208 counts reversed, parallel and below-draft faces at one degree. Check 5209 counts positive projected blocking pairs including unmarked obstructions. An ambiguous result remains unknown. Neither check models tool bodies, parting surfaces, shutoffs or slider travel. Retain every whole-shell Y finding.
- The process screen uses 96 area strata and two-sided Y pull. The provisional axial case uses 10 N per screw, factor 2, thread shear 4 MPa and net tension 12 MPa. Mechanical stack and material limits are separate. Run coupons for pilot sizing, pullout and torque. ABS mold draft and obstruction results apply only to the proposed straight-pull tool.
- `upper-sections.svg` and `lower-sections.svg` show 153 sampled residuals in total. The archive at `ee3d767e` is a quantized historical reconstruction with asymmetric ledges. It supplied some original design stations. Keep this as regression evidence. Only independent metrology can establish actual errors. Blank areas carry no data. Preserve the registration and masks when comparing candidates.

## Physical trial

1. Follow the [machining, inspection and alignment procedure](joints/README.md). Calibrate the [locator plate](joints/fixture.omg) before use. Verify availability of the H2/H7 holes and approach the board from below. Record all datum and switch offsets after torque.
2. Identify a single donor, board revision and article. Keep individual observations, instruments, calibration, conditions, screw type and torque in the bench log. Copy `trial.blank` to a separate file. Replace `DONOR ?` with the donor token and replace each pair of question marks with unsigned integer micrometres and positive absolute uncertainty, or a 0/1 flag and zero uncertainty. Keep the ASCII format and the exact rows. The [protocol](trial.omg) defines contact points and extrema.
3. Record all seven head-seat gaps, support and bow, full button and stick travel, return and input events over ten cycles. Check five insertions, retention and removal of the donor Pak with the case closed. Measure seam openings and steps. Machining the specified stock is part of this route. Log any subsequent filing, shimming, rescaling, rework or cracking as a failure.
4. Run `build/n64-compiler/n64_cad_compile qualify path/to/completed.trial`. A stale, blank, partial or edited contract is rejected. An interval crossing a limit is unknown. Missing observations cannot be replaced by simulator values. A completed trial does not authorize a production order.
