# Opposed-bank contact study

[Mechanical inspector](../../README.md) · [Donor stations](../README.md) · [Passive gauge](../gauge/README.md) · [Trial mechanism](../../../../consoles/n64/hardware/enclosure/console/edge/README.md)

**Keep power disconnected.** The two rows here are a proposal for a loose bench receiver. There is no connection to a powered board, no production carrier and no change to the workbench’s eight-blade circuit. The study uses the measured P6 *hole centres*. Actual OEM crown, spring, stock, wear and finished-hole data remain unknown.

Build [n64_inspect](../../README.md) and run from the Nostalgia root.

```sh
build/inspect/n64_inspect pressure
omega build --offline --compare-tests --group ContactStudyTests::run \
  --psi-work-budget 1000000000 --build-dir build/contact-study tools/n64_mechanics/build.omg
```

[The report](report.omg) prints three comparisons and checks the last one against selected dimensions. A successful exit leaves the earlier failures visible. The [regressions](test.omg) independently change the routed profile, blade width, gap, window, bore allowance, artwork location, skew and bank orientation.

## Why a pitch change fails

1. The earlier [8-way study](../../../../consoles/n64/hardware/enclosure/console/edge/README.md) used 1.14–1.26 mm **bare core**. At 1.14 and the far rail the straight-beam estimate gives 42.419 mN. Integrating the formed centreline gives 40.227 mN. Just 0.254 µm more loss of preload at that stiffness would cross the 40 mN screen. The revised routed trial rejects 1.14 and uses 1.18–1.22. The old endpoint remains a negative control.
2. The gauge stack assumes 1.11 mm bare core, 35 µm per face and 10 µm masks. The 1.20 mm dimension includes both masks. The wipe path is open. Keeping the old 1.36 slot gives ±0.125 mm travel on bare rails. At the far rail the estimated minimum falls to **13.409 mN**. A copied 1.70 window would foul a 1.50 finger by 0.020 at the nominal guide limit.
3. Even on a new 2.50 pitch and nominal ±4.330 through-hole rows, a 0.70 × 0.15 rectangular strip projects 0.013 outside the Ø1.10 bore at pin 20. For each tail the [projection](clearance.omg) subtracts the radius to the farthest rectangular corner from the bore radius. It registers the entire donor once at the midpoint of the two mounting holes. There is no per-pin shift.

## Bench dimensions

All lengths below are in millimetres. These are proposed sorting and measurement limits for experiments. Confirm tolerances with actual stock and processes.

| Dimension | Target and variation |
| --- | --- |
| Gauge core between the windows | 1.110 ± 0.020 |
| Total metal buildup on either face | 0.035 ± 0.005 |
| Half slot at the bare rail | 0.620 ± 0.005 |
| Free crown from centre plane | 0.400 ± 0.010 |
| Strip width and thickness | 0.480 ± 0.015 and 0.150 ± 0.005 |
| Effective modulus | 110 ± 5 GPa |
| Seated depth to crown | 3.400 ± 0.150, including front artwork and seating errors |
| Opening around each contact | Half width 1.020 ± 0.010, centre ±0.020 |
| Plated finger | 1.500 ± 0.030 width, location ±0.050 |
| Lateral play | 0.120 nominal per side from the actual routed profile, allow another 0.020 |
| Tail fit | Ø1.050 minimum finished hole and 0.040 radial placement allowance after measured P6 scatter |

[The pair](pair.omg) uses the 4.10 spring span and 1.50 lead with the earlier 0.55 clamp. Keep the opposing banks independent of the routed SMT trial’s clamp and crown changes. A 5.00 jog reaches the straight tail, which projects 1.00 below the motherboard plane. The 4.330 row offset is half the measured 8.6592 mean row spacing rounded to 0.001. The narrower constant-width stock improves hole clearance without moving the crown. Recalculate a new width against **both** tail fit and force.

[Readback](metal.omg) builds all 50 closed stampings free, centred on the seated card and at both rails. The 200 solids contain 28,000 triangles in total. The check reads every crown vertex and all four end corners of each tail in the assembly frame. It requires the right pad, face, axis, gap and bore and compares the worst tail clearance against the analytical projection. These bodies exist only during inspection.

## Results and failure limits

The [Fabrica stroke check](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/mechanics/structural/card_screen.omg) exercises 128 combinations of the first seven independent limits (strip width and thickness vary separately). It runs both rail stops and both depth limits over 0–5 withdrawal at 0.05 spacing. All 51,712 sampled positions must retain the required first 2.00 of wipe, leave the copper only once, release cleanly and respect the 40 mN working minimum and 450 MPa stress screen.

The seated calculation uses [Fabrica’s formed strip compliance](https://github.com/CathedralOS/Fabrica/tree/main/source/geometry/mechanics#fit-a-spring-contact-to-a-beveled-card). The minimum is 43.400 mN with **6.659 µm** equivalent preload reserve at fixed compliance. Peak normal force over the sweep is 211.456 mN per strip. Peak estimated bending stress is 437.407 MPa. A 0.010 increase in the limiting free gap drops below the minimum force. A 0.010 decrease in the highest-stress case exceeds the stress screen. Normal force does not predict insertion drag without friction and ramp data.

With 0.20° in-plane skew, the full 64.50 edge can give up 0.225 in depth and the band from the 7.45 collar to the seat can require another 0.026 laterally. The earlier 3.25-depth, 2.00-window proposal passed a parallel check and failed both conditions under skew. The revised dimensions retain 2.025 calculated wipe, 0.251 contact edge margin, 0.009 rail margin, 0.400 web and 0.021 tail margin. The rail and wipe checks fail again at 0.30°. The bounds apply throughout the registered portion of insertion. They assume a fixture holds the card within the stated errors.

These are small reserves. Measure actual core, plating, gap, etched position, rail and bore dimensions before attempting insertion. Verify parallelism in both planes, capture at the mouth, out-of-plane twist, card bow, force and fatigue on physical samples. The linear models omit local forming strain, nonlinear load migration, residual set and friction. No tested spring temper, production bend radii, plating life, terminal retention, structural web strength, shield or EXT interfaces are supplied. A complete housing and board redesign remain necessary.
