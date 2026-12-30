# Native performance and limits

Windows x86-64, Intel Core i9-12900K, 16 physical cores, 24 logical processors, RTX 4090. The compiler was Omega 0.1.0 dc282c62 with default optimization. These measurements came from a shared workstation with changing background load. They characterize the runs observed here. They do not certify a dedicated machine or any other host.

## Checking an idle display across two evaluation dots

During NTSC sprite evaluation the [scheduler](../../../consoles/nes/core/clocking.omg) can test once whether the display is idle for both settled dots. For starts on dots 65–253, neither dot loads new sprite output lanes. With no display receiver, packed pattern bits, countdown, delayed start or pending emphasis, the [display operation](../../../consoles/nes/core/video/ppu.omg) has no effect. OAM, background shifts, mapper fetches and both dot clocks still run. Interrupt inputs are sampled between the two dots. The deferred third dot checks the live state independently. The [paired cases](../../../consoles/nes/core/tests/board_tests.omg) compare observable state with the full dot path before that third dot.

The control was `3466b81`. Use `1 FIELDS 1 --run 1 tests/nes/fleet/run.pads --render 0 game.nes` on one worker pinned to logical CPU 6. Each row summarizes eight adjacent A/B pairs in balanced order, including process startup. The candidate used less CPU in seven of eight pairs for each game.

| US image | Fields | Mean CPU ms before | Mean CPU ms after | Mean elapsed ms before | Mean elapsed ms after |
| --- | ---: | ---: | ---: | ---: | ---: |
| Contra | 980 | 1382.81 | 1347.66 | 1441.49 | 1407.76 |
| Super Mario Bros. 3 | 900 | 1208.98 | 1181.64 | 1267.16 | 1246.83 |

The headless CPU reductions were 2.54% and 2.26% respectively. Reports agreed with separate `--reference` runs in each output mode, including the picture on two rendered pairs per game. The short rendered controls and single-board measurements do not establish display performance or fleet capacity.

## Sharing the NTSC visible-dot check

The [CPU clock](../../../consoles/nes/core/clocking.omg) checks once whether consecutive [PPU dots](../../../consoles/nes/core/video/ppu.omg) can use the settled visible path. For a cycle starting on dots 1–335, the interrupt sampler still runs between dots one and two. Starts through 334 can reuse eligibility for the deferred third dot. A scroll write can change fine X and temporary scroll before that dot, so the scheduler reads both values live. A pending PPU port change, PAL, pre-render, gun, video connector or reference execution keeps the normal per-dot checks. [Boundary tests](../../../consoles/nes/core/tests/board_tests.omg) compare the timing, bus, sprite and mapper state with the reference around OAM clear, evaluation, scroll reload, sprite fetch and prefetch.

On the shared Windows host, A was `f88ef78` and B added this change. Each process used one worker pinned to logical CPU 6. The command was `1 980 1 --run 1 tests/nes/fleet/run.pads --render N game.nes` with Contra (U). Times are means in milliseconds for the complete process, including startup.

| N | Order | CPU A | CPU B | Elapsed A | Elapsed B |
| --- | --- | ---: | ---: | ---: | ---: |
| 0 | ABBA BAAB then BAAB ABBA | 1376.95 | 1347.66 | 1447.47 | 1414.80 |
| 1 | BAAB then ABBA | 1707.03 | 1734.38 | 1840.40 | 1820.04 |

In the eight headless pairs, B used less CPU six times and tied twice at the process timer's resolution. Mean CPU time fell 2.1% and elapsed time fell 2.3%. Rendered CPU time rose 1.6% while elapsed time fell 1.1%, so the measurements support a benefit only for the headless workload. Ordered reports matched a separate uninterrupted `--reference` in each mode, including the rendered picture. A 720-field headless Super Mario Bros. 3 (U) control also matched its reference. These single-worker checks do not measure 128-board scheduling or deadline compliance.

## Headless sprite clocks

On settled NTSC visible dots the [PPU](../../../consoles/nes/core/video/ppu.omg) can omit the collision calculation when no countdown or delayed start is pending and both packed sprite planes are empty. In this state the sprite clock leaves all lanes unchanged and produces no opaque pixel. Emphasis still advances. Background shifts, sprite evaluation, sprite fetches, mapper edges, interrupt samples and audio retain their own schedules. A [dot test](../../../consoles/nes/core/tests/video_tests.omg) checks the dormant state, delayed start, last counter decrement, pattern shift and subsequent sprite-zero collision with both paths.

A is `4de90f2` and C changes the settled display path. Run Contra (U) with `1 980 1 --run 1 tests/nes/fleet/run.pads --render N game.nes`. Each process used one worker pinned to logical CPU 6. Results include launch and all 980 fields. The table lists process CPU milliseconds in execution order, then arithmetic means.

| N | Order | CPU ms in order | A mean | C mean |
| --- | --- | --- | ---: | ---: |
| 0 | ACCA CAAC | 2359, 2094, 1594, 1828, 1719, 1750, 1781, 1578 | 1929.7 | 1746.1 |
| 1 | CAAC | 1906, 1875, 1953, 1828 | 1914.1 | 1867.2 |

The four headless pairs each used less CPU with C, averaging a 9.5% decrease. The rendered pairs disagree on direction. Headless `1 240 1 --profile 740` with the same input in ACCA order measured the last 240 fields separately. Complete-board wall time averaged 2.82 ms per field on A and 2.84 on C. The individual A measurements were 3.58 and 2.06 ms per field. The different shared-host loads limit any inference about gameplay latency or fleet scaling.

All complete slot reports matched within each output mode, including independent `--reference` controls. Both modes reached PC 49243, 29,182,394 cycles, 963 polls and 782,643 samples with PCM digest 12189658740106160480. The rendered picture digest was 12933020947027449425. An earlier experiment that skipped pattern stores on waiting lanes was discarded after its overlapping component profiles failed to show a repeatable gain.

## Direct dispatch for four more discrete boards

Mappers 11, 66, 71 and 79 now share the direct reads and base clock dispatch. The original write path still handles the mapper 11 bus conflict, mapper 79 low register and BF9097 nametable select. Mappers with read latches, mixed CHR RAM/ROM or extra clocks retain their own paths.

Run `1 980 1 --run 1 tests/nes/fleet/run.pads --render N game.nes` on Windows with the Omega 0.1.0 SDK. A is b4ee754 and D extends the dispatch. Each cell gives mean process CPU milliseconds including launch, then the decrease. Processes used one worker on logical CPU 6 in ADDA order for headless and DAAD for rendered. A final D run with `--reference` checks each result separately.

| US image | Mapper | Headless A to D | Rendered A to D | Polls |
| --- | ---: | --- | --- | ---: |
| Challenge of the Dragon | 11 | 1898 to 1414 (25.5%) | 2391 to 1789 (25.2%) | 966 |
| Dragon Power | 66 | 1898 to 1328 (30.0%) | 2172 to 1609 (25.9%) | 912 |
| Bee 52 | 71 | 1758 to 1328 (24.4%) | 2227 to 1719 (22.8%) | 650 |
| Blackjack | 79 | 1625 to 1227 (24.5%) | 2102 to 1547 (26.4%) | 976 |

Across two opposite-order blocks the mapper 2 Contra control averaged 1402 to 1426 ms headless (1.7% more) and 1766 to 1672 ms rendered (5.3% less). The headless direction varied by block. All within-mode final reports agreed, including PCM and any picture. These are short single-worker runs.

A second comparison used the baseline reference and the optimized renderer for 192 fields with the raw headers. Of 60 candidate files, 50 decoded to the four new boards. Ten legacy headers decoded to mapper 2 or 7. All final slot reports agreed. Death Race jammed on both at field 15 under mapper 11. The other 59 completed. No sustained fleet or accuracy claim follows from these results.

## AxROM bus dispatch

Mapper 7 uses the same [direct bank reads](../../../consoles/nes/core/board.omg) as mappers 0–4. AxROM switches the 32 KiB PRG bank and single-screen nametable on writes. It has no post-read latch, M2 callback or expansion audio. The ordinary write decoder still resolves bus conflicts against the previous bank. Every CPU, PPU and APU clock and input poll still runs. Use `--reference` for the full decoder.

Windows x86-64, Omega 0.1.0, one worker pinned to logical processor 6 on the shared workstation. Run `1 980 1 --run 1 tests/nes/fleet/run.pads --render N game.nes`. A is `411871c`, C adds the AxROM dispatch. Times are mean process CPU milliseconds for all 980 fields including startup. Each order has two adjacent comparisons with reversed order.

| US image | Rendered | Order | A | C | CPU reduction |
| --- | --- | --- | ---: | ---: | ---: |
| Wizards & Warriors | No | CAAC | 1945.31 | 1515.63 | 22.1% |
| Wizards & Warriors | Yes | ACCA | 2296.88 | 1867.19 | 18.7% |
| Battletoads | No | ACCA | 2156.25 | 1664.06 | 22.8% |
| Battletoads | Yes | CAAC | 2359.38 | 2023.44 | 14.2% |

The Wizards & Warriors headless profile used `1 120 1 --profile 740 tests/nes/fleet/run.pads --render 0 game.nes` in ACCA order. The mean isolated PPU fell from 0.962 to 0.750 ms per field, bus cadence from 1.599 to 1.277 and the complete board from 2.416 to 1.965. Isolated audio was nearly unchanged at 0.317 and 0.316. The wall timers overlap and include preemption.

Wizards & Warriors matched the baseline and the reference decoder in both modes. All runs reached 29,182,395 cycles, 973 polls, 782,643 samples and PCM digest 10495313918731569405. Rendered runs matched picture digest 15055445612420751791. With `start.pads`, both builds instead produced PCM 12221060333282929159 and picture 8537924405917975439. Battletoads also matched the reference but polled only once, so those timings cover startup.

Contra (U), mapper 2, used the existing direct path in both builds. Slot reports agreed. Headless ACCA averaged 1421.88 ms on A and 1429.69 on C. Rendered CAAC followed by ACCA averaged 1714.84 and 1738.28 ms. These increases of 0.5% and 1.4% are small compared with the spread of the rendered samples. A small cost on previously optimized boards remains possible. These short single-board measurements do not establish gameplay accuracy or sustained fleet throughput.

## Audio timer and mixer edges

The pulse and triangle oscillators now report a possible DAC change when the timer expires. Each oscillator still runs on every CPU cycle. Length and linear-counter gating can suppress a mixer update without stopping a pulse sequencer. A separate clock fix lets delayed PPUMASK emphasis propagate during NTSC vertical blank. The comparison below includes that fix on both sides.

Windows x86-64, Omega 0.1.0, one worker pinned to logical CPU 6 on a shared host. Run a fixed Contra replay with `1 980 1 --run 1 tests/nes/fleet/run.pads --render N game.nes`. Within each row the order was A B B A A B B A. Times include process setup. A uses the original mixer edge detection at `e963c60`, B the oscillator result.

| Rendered | Mean CPU ms per 980 fields A | Mean B | Pairs favoring B |
| --- | ---: | ---: | ---: |
| No | 1,488.28 | 1,421.88 | 4/4 |
| Yes | 1,796.88 | 1,761.72 | 3/4 |

All slot reports matched the original `9eb5cda` reference, including 782,643 samples and the PCM digest 12189658740106160480. The rendered picture digest was 12933020947027449425. These short single-board comparisons do not establish sustained fleet throughput.

## Two-thread wall check

The SDL2 wall ran 32 resident consoles with 32 previews, one repeated image and a two-thread cap including the caller. On the shared Windows host, Contra reached 15.405 FPS per preview after 740 warm-up presentations. All 16 measured batches in the one-second sample missed 60 Hz. The p95 batch was 72.35 ms. The hidden accelerated window includes texture upload and presentation without speaker output. Visible compositor behavior and sustained capacity remain unmeasured in this check.

```sh
build/nes/wall/omega-program 32 32 1 --threads 2 --offscreen 740 tests/nes/fleet/run.pads game.nes
```

### Starting the wall at a checkpoint

A 32-preview Contra sample using `--offscreen-from 740` ran 740 setup frames in place of 23,680. Each board then executed one untimed presentation and 27 timed frames on the two-thread wall. The one-second interval averaged 26.902 FPS per preview with a 41.25 ms p95. All 27 batches missed 60 Hz. This checks setup cost and equivalence under a changing background load. The difference from the earlier sample does not demonstrate a steady-state speedup.

All 32 slots matched the uninterrupted single-board reference through frame 768, including CPU cycle and poll counts, PCM, memory, PPU status and picture digests. A second run started one frame before a controller transition, using four boards and alternating two cartridges. Both page changes occurred before the last presentation. All four slots matched their references through frame 388, including the final two pictures. Use the reported final frame when repeating a timed run.

~~~sh
build/nes/wall/omega-program 32 32 1 --threads 2 --offscreen-from 740 tests/nes/fleet/run.pads contra.nes
build/nes/fleet/omega-program 1 768 1 --run 1 tests/nes/fleet/run.pads --render 1 --reference contra.nes
build/nes/wall/omega-program 4 2 1 --threads 2 --offscreen-from 139 tests/nes/fleet/run.pads smb3.nes contra.nes
build/nes/fleet/omega-program 4 388 1 --run 1 tests/nes/fleet/run.pads --render 4 --reference smb3.nes contra.nes
~~~

## Short active-input checks with shared warm-up

On the Windows host above, pin one fleet process to logical processor 6 and request one thread. These checks use Contra (U) with [run.pads](../../../tests/nes/fleet/run.pads), including held Right and B at the checkpoint. For each command, only one board executes the 740-field intro. Every board runs the entire untimed practice span, restores its own state, and then executes every timed field. The 32 rendered boards generate palette frames in memory. No window or GPU upload is involved.

~~~sh
build/nes/fleet/omega-program 32 1 1 --scene 740 3 tests/nes/fleet/run.pads --render 32 contra.nes
build/nes/fleet/omega-program 128 1 1 --scene 740 2 tests/nes/fleet/run.pads --render 0 contra.nes
~~~

| Boards | Timed steps | Board fields | Elapsed ms | Mean ms per step | Reported p50 / p95 / p99 ms | Misses at 60 Hz |
|---|---:|---:|---:|---:|---|---:|
| 32 rendered | 13 | 416 | 1,038.394 | 79.88 | 80.50 / 90.20 / 90.20 | 13 |
| 128 headless | 3 | 384 | 1,452.852 | 484.28 | 541.059 / 541.059 / 541.059 | 3 |

A step completes one field on every board. Measured time includes four checkpoint restores for the rendered fleet and one for the headless fleet. Percentiles use 50 µs buckets. Ranks in the overflow bucket (409.55 ms and up) report the observed maximum, which accounts for all three headless percentile readings. These short shared-host checks verify replay at fleet size. They cannot predict sustained throughput or parallel scaling.

Both runs finished at field 741. Compare each slot against the pre-change fleet executable at `fa396c6` with `1 741 1 --run 1 tests/nes/fleet/run.pads --render N contra.nes`, using N = 1 or 0. All 160 slot lines matched after adjusting the index alone. The common observation was PC 49239, 22,064,853 cycles, 724 polls, 591,758 samples, memory digest 10975460127790920643 and PCM digest 2243205560201873342. [Start only](../../../tests/nes/fleet/start.pads) produced PC 49241 and different RAM, memory and PCM. The rendered picture digest was identical at this field for both tapes.

The [eight-board mixed example](README.md#independent-input-and-mixed-scenes) warmed six boards for two images and three tracks. After 37 timed steps all eight positions and reports at field 23 matched uninterrupted `--run 1` playback in both builds, including the four visible outputs.

## Repeated scenes and GPU checks

These runs used the optimized decoder, shared cartridge backing and 60 measured seconds. The jungle and castle rows repeat visually checked gameplay. The original Contra run includes the stage introduction and the original MMC5 run remains at name entry. Keep those two measurements for comparison. The four CLI rows exclude SDL. Replaying from power-on with the reference path gave the same final observations for each scene. The measured window includes restoring all boards between passes. Background load and the positions in the tapes changed, so the results cannot isolate the speed difference between menus and gameplay. The two mixed runs include the latest GPU upload and HUD, with a hidden accelerated window. The earlier visible measurements below remain the evidence for an actual visible window.

~~~sh
build/nes/fleet/omega-program 128 60 20 --scene 740 120 tests/nes/fleet/run.pads --render 0 contra.nes
build/nes/fleet/omega-program 32 60 16 --scene 1840 410 tests/nes/fleet/castle.pads --render 32 castlevania3.nes
build/nes/fleet/omega-program 128 60 20 --scene 610 300 tests/nes/fleet/run.pads --render 0 contra.nes
build/nes/fleet/omega-program 32 60 16 --scene 900 300 tests/nes/fleet/run.pads --render 32 castlevania3.nes
build/nes/wall/omega-program 32 32 60 --offscreen 420 tests/nes/fleet/run.pads game1 game2 game3 game4
build/nes/wall/omega-program 128 32 60 --offscreen 120 tests/nes/fleet/run.pads game1 game2 game3 game4
~~~

| Workload | Aggregate FPS | Each | 60 Hz factor | p50 / p95 / p99 ms | Missed / steps | CPU | Peak MiB | MiB / slot |
|---|---:|---:|---:|---|---|---:|---:|---:|
| 128 Contra, jungle, headless | 2017.3 | 15.76 | 0.263 | 59.55 / 110.25 / 126.50 | 946 / 946 | 31.59% | 33.82 | 0.26 |
| 32 Castlevania III, first level, rendered | 863.4 | 26.98 | 0.450 | 37.45 / 64.80 / 77.15 | 1288 / 1620 | 22.98% | 14.67 | 0.46 |
| 128 Contra, intro and jungle, headless | 3067.0 | 23.96 | 0.399 | 37.50 / 71.40 / 86.80 | 1438 / 1438 | 50.99% | 33.82 | 0.26 |
| 32 MMC5, name entry, rendered | 1353.7 | 42.30 | 0.705 | 20.25 / 41.50 / 54.20 | 2244 / 2539 | 34.62% | 14.68 | 0.46 |
| 32 mixed, hidden window | 1773.8 | 55.43 | 0.924 | 17.15 / 24.00 / 35.90 | 2083 / 3326 | 34.24% | 80.32 | 2.51 |
| 128 mixed, 32 rotating | 2319.1 | 18.12 | 0.302 | 48.45 / 95.75 / 119.70 | 1089 / 1089 | 37.27% | 164.28 | 1.28 |

The four-image residency check used `1024 3 16 --render 0` and reported 1,024 distinct slots at frame three. Peak working set was 55.21 MiB, about 55 KiB per slot. This is early, sparse page residency. The address space and commit charge are much larger because the legacy board layout reserves private storage even for unused facilities.

### Where the time goes

~~~sh
build/nes/fleet/omega-program 1 120 1 --profile 740 tests/nes/fleet/run.pads --render 0 contra.nes
build/nes/fleet/omega-program 1 410 1 --profile 1840 tests/nes/fleet/castle.pads --render 1 castlevania3.nes
build/nes/fleet/omega-program 1 300 1 --profile 610 tests/nes/fleet/run.pads --render 0 contra.nes
build/nes/fleet/omega-program 1 300 1 --profile 900 tests/nes/fleet/run.pads --render 1 castlevania3.nes
~~~

| Mean ms per sample | Full board | APU | PPU | Bus cadence including PPU and APU |
|---|---:|---:|---:|---:|
| Contra, jungle, headless | 5.78 | 0.59 | 2.35 | 3.40 |
| Castlevania III, first level, rendered | 8.22 | 0.79 | 3.64 | 5.89 |
| Contra, intro and jungle, headless | 6.79 | 1.05 | 3.10 | 4.84 |
| MMC5, name entry, rendered | 10.39 | 0.83 | 4.80 | 6.94 |

The [probe](../boards/cost.omg) takes a pre-frame copy outside the measured intervals, then clocks 29,781 audio cycles, 89,342 video dots or 29,781 complete bus cycles on scratch state. It advances the real game separately. The component tests omit concurrent CPU accesses. Their totals overlap and cannot be added. These are wall times including preemption. On a busier repeat the same Contra probe gave 10.65 ms full and 4.21 ms PPU with the same final observations.

The dominant isolated work is clocking the PPU, even with pixels disconnected. A 20-thread, 7,680 fps run allows only 2.60 ms per board under perfect scheduling. A single-thread CPU cost of 2.88 ms in the fixed-work mapper test below already exceeds that budget. The barrier also waits for slower cores. The optimized visible-dot branch and mapper 0–4 fast fetch preserve fetch timing, packed sprite counters and hit tests. MMC5 keeps its split-screen and extra fetch callbacks. A separate sprite collision implementation showed no repeatable gain over the existing packed lanes in alternating Contra trials (3.49 / 3.62 vs 3.49 / 3.68 ms), so it was removed. Wider clock batching must still honor CPU write strobes, mask changes and IRQ samples. Skipping those edges would invalidate the comparison.

## Earlier sustained measurements

Warm up 420 fields, then measure 60 wall seconds. The mix cycles through Contra, Super Mario Bros. 3, Gradius and Kirby's Adventure. All machines receive the [same input](../../../tests/nes/fleet/run.pads) through warm-up and measurement and release buttons at EOF. These windows can include menus, idle scenes and attract sequences. In particular, a tape for one cartridge does not establish gameplay on its neighbors. The runs below predate the common mapper fetch specialization and shared ROM backing and the added desktop status strip.

~~~sh
build/nes/wall/omega-program 32 32 60 --bench 420 tests/nes/fleet/run.pads game1 game2 game3 game4
build/nes/wall/omega-program 128 32 60 --bench 420 tests/nes/fleet/run.pads game1 game2 game3 game4
build/nes/fleet/omega-program 128 60 20 --bench 420 tests/nes/fleet/run.pads --render 0 game1
~~~

The grid used 16 threads and 32 live previews. The larger grid changed preview groups every 120 presentations. The unpaced loop measures SDL texture conversion, upload, compositing and presentation, with host audio playback muted. The emulated audio path remains active. Each step includes one field on **every** console. Aggregate FPS includes invisible boards. Only the 32-board grid row measures exclusively presented frames.

| Workload | Aggregate FPS | Each | 60 Hz factor | p50 / p95 / p99 ms | Missed / steps | CPU | Peak MiB | MiB / slot |
|---|---:|---:|---:|---|---|---:|---:|---:|
| Grid, 32 mixed | 1014.3 | 31.70 | 0.528 | 25.75 / 63.50 / 81.25 | 1889 / 1902 | 21.67% | 100.03 | 3.13 |
| Grid, 128 mixed | 1628.9 | 12.73 | 0.212 | 75.90 / 119.05 / 134.25 | 764 / 764 | 29.38% | 219.55 | 1.72 |
| Headless, 32 mixed | 1713.5 | 53.55 | 0.892 | 15.25 / 37.25 / 48.95 | 1452 / 3213 | 27.42% | 18.89 | 0.59 |
| Headless, 128 Contra | 2391.6 | 18.68 | 0.311 | 49.70 / 82.50 / 94.50 | 1122 / 1122 | 40.91% | 32.07 | 0.25 |

CPU is process CPU seconds divided by elapsed seconds and 24, including setup and warm-up. Peak is the process peak working set sampled during execution, including shared resources and excluding untouched reserved pages. Per-slot figures are amortized. Timer percentiles are upper bounds of 50 microsecond bins. The final overflow bin returns the observed maximum. A missed deadline means one barrier took over 1/60 second. Each row missed real-time targets.

## Fixed-work comparisons

One board, one thread, one-field barriers. Alternate A, B, B, A in the same session and compare the ordered reports, ignoring the picture field when it is intentionally absent. Each number is the mean process CPU milliseconds per field including startup. Only compare the two numbers on the **same row**. CPU frequency and which core ran the process changed between trials.

| Input and length | A | B | A ms | B ms |
|---|---|---|---:|---:|
| Contra, run, 2160 | Full picture | No picture | 4.96 | 4.72 |
| Contra, run, 2160 | Reference dot | Common visible dot | 4.96 | 4.09 |
| Contra, run, 2160 | Common visible dot | Plus direct fetch on mappers 0–4 | 3.34 | 2.88 |

The decoder and timing comparisons used headless output. Use `--reference` immediately after the optional render selection to compare the full reference path against all enabled optimizations. Individual changes above were measured while introducing them. The [initial measurements](README.md) give additional context.

### Settled sprite fetches

For NTSC dots 257–320 of visible lines, the [PPU](../../../consoles/nes/core/video/ppu.omg) clocks secondary OAM every dot and dispatches the bus only on odd dots. The first nametable read takes the address before the horizontal reload. The second takes the current address. Mappers 0–4 without socket overrides use the direct nametable read. Both pattern reads still sample live banks. [The sprite bus test](../../../consoles/nes/core/tests/video_tests.omg) checks these addresses, the held data pins, the MMC3 A12 edge and a CHR bank switch between pattern reads on both paths.

Compare base `89674f4` (A) and the shorter fetch path (B) on one worker pinned to logical processor 6. Run each command separately in order ABBA BAAB. The table gives means in ms per field over four runs per build using Contra (U) on the shared Windows host.

~~~sh
build/nes/fleet/omega-program 1 240 1 --profile 740 tests/nes/fleet/run.pads --render 0 contra.nes
build/nes/fleet/omega-program 1 980 1 --run 1 tests/nes/fleet/run.pads --render 0 contra.nes
~~~

| Interval | Measure | A | B | Reduction |
|---|---|---:|---:|---:|
| 741–980 | Full board, wall | 1.6664 | 1.6291 | 2.24% |
| 741–980 | Isolated PPU, wall | 0.6831 | 0.6491 | 4.97% |
| 1–980 | Process CPU including startup | 1.5505 | 1.4987 | 3.34% |
| 1–980 | Fleet timer, wall | 1.5257 | 1.4913 | 2.25% |

All four pairs favored B for each measure. The isolated PPU probe repeats part of the full board work, so the times cannot be added. The 980-field slot reports matched `--reference` with output disabled and enabled, including the picture when rendered, 29,182,394 cycles, 963 polls and 782,643 audio samples. Rendered 360-field replays of Kirby’s Adventure (mapper 4) and Castlevania III (mapper 5) also matched the reference. These short runs measure single-board performance on a shared machine. Fleet throughput needs a separate check.

### Settled background addresses

On odd dots 65–253 of a settled NTSC scanline the [PPU](../../../consoles/nes/core/video/ppu.omg) has already excluded overlapping CPU port accesses. [Background fetches](../../../consoles/nes/core/video/background.omg) on mappers 0–4 without socket overrides can use the current scroll bits directly. Each fetch still drives the address latch, checks the A12 edge, reads the live bank and drives the data latch. A [video test](../../../consoles/nes/core/tests/video_tests.omg) changes the pattern table and bank between bit planes and checks the fetched bytes, addresses, counter and plane reload on both paths.

Compare `1725d56` (A) to this change (B) on one worker pinned to logical processor 6. Run Contra (U) from power-on with `1 980 1 --run 1 tests/nes/fleet/run.pads --render N contra.nes`. Set N to 0 for headless or 1 for rendered. Each mean covers four runs. CPU time includes process startup and wall time comes from the fleet timer.

| Output | Order | A / B CPU ms per field | CPU reduction | A / B wall ms per field |
|---|---|---:|---:|---:|
| Headless | ABBA BAAB | 1.547 / 1.511 | 2.32% | 1.687 / 1.729 |
| Rendered | BAAB ABBA | 1.909 / 1.846 | 3.34% | 2.026 / 1.939 |

Process CPU fell in each pair. Headless wall time rose in three of four pairs on this shared host. A broader experiment extending the path to clear and prefetch dots and specializing the plane reload reduced rendered CPU by 4.18% and headless CPU by 1.31%. We kept the narrower change because it needs less code and gave a larger headless saving. These short runs measure single-board cost and do not establish sustained fleet capacity.

The active headless window (`1 240 1 --profile 740 tests/nes/fleet/run.pads --render 0 contra.nes`, ABBA) averaged 1.959 / 1.899 ms per field on the full board. Isolated video rose from 0.695 to 0.719 ms, and unchanged audio rose from 0.272 to 0.278 ms. Those two samples per build leave the isolated timing inconclusive.

Complete slot reports agreed with `--reference` in both modes, including 29,182,394 CPU cycles, 963 polls, 782,643 samples, PCM digest 12189658740106160480 and rendered picture digest 12933020947027449425. Additional comparisons agreed for Super Mario Bros. 3 (480 fields rendered), Mike Tyson’s Punch-Out!! (210 rendered, only one controller poll) and Castlevania III (1,170 headless with `tests/nes/fleet/castle.pads`). These are replay checks only.

### Shared sprite and background phases

During settled NTSC rendering, [the PPU](../../../consoles/nes/core/video/ppu.omg) now selects the phase once for dots 65–254. Odd dots read primary OAM and initiate a background fetch. Even dots compare the sprite row and reload the background planes on phase zero. Every dot still shifts the planes. Delayed writes, interrupted copying, PAL and the reference path keep the general sequence. [Video tests](../../../consoles/nes/core/tests/video_tests.omg) check the same eight background dots during secondary clear and sprite evaluation, including MMC3 address edges and all four bytes of a selected sprite.

Compare `e5c372c` (A) to the shared phase path (C) on one worker pinned to logical processor 6. A separate experiment (B) reused an eligibility check between the first two dots of an NTSC instruction cycle. It showed no reliable improvement and was discarded. Use the [run tape](../../../tests/nes/fleet/run.pads) and N = 0 for headless or 1 for rendered.

~~~sh
build/nes/fleet/omega-program 1 980 1 --run 1 tests/nes/fleet/run.pads --render N "Contra (U).nes"
build/nes/fleet/omega-program 1 480 1 --run 1 tests/nes/fleet/run.pads --render 1 "Super Mario Bros 3 (U).nes"
build/nes/fleet/omega-program 1 240 1 --profile 740 tests/nes/fleet/run.pads --render N "Contra (U).nes"
~~~

| Fixed work | Order | A CPU ms/field | C CPU ms/field | A wall ms/field | C wall ms/field |
|---|---|---:|---:|---:|---:|
| Contra headless | CAAC ACCA | 1.806 | 1.822 | 1.873 | 2.252 |
| Contra rendered | ACCA CAAC | 2.156 | 2.057 | 2.206 | 2.102 |
| Super Mario Bros. 3 rendered | ACCA | 2.100 | 2.002 | 2.142 | 2.064 |

CPU means include process startup. Fixed-work wall times cover the fleet run from power-on. Rendered CPU and wall time fell in every pair for both games. The headless mean includes one C run taking 3.520 seconds of wall time and 2.078 seconds of process CPU for 980 fields. The other seven headless runs took 1.716–1.935 seconds of wall time. These results do not establish a fixed-work headless improvement.

The following active window uses the profiler's timers for Contra fields 741–980. Headless order was ACCA CAAC and rendered order was CAAC ACCA.

| Active output | Full A / C ms | Isolated PPU A / C ms | Isolated APU A / C ms |
|---|---:|---:|---:|
| Headless | 2.111 / 1.966 | 0.937 / 0.805 | 0.330 / 0.321 |
| Rendered | 2.511 / 2.581 | 1.215 / 1.170 | 0.322 / 0.337 |

Active headless wall time fell 6.85% on average. Active rendered wall time rose 2.8% with the unchanged audio probe up 4.7%, so the rendered scene result is inconclusive. These short shared-host measurements cannot establish fleet throughput.

Final slot reports matched within each mode, including the rendered Contra reference, 963 polls, 29,182,394 cycles, 782,643 samples and all RAM, memory, PCM and picture digests. Separate checks matched Super Mario Bros. 3 at 480 rendered fields and Castlevania III at 1,170 headless fields.

### NTSC instruction clocks

[Clocking](../../../consoles/nes/core/clocking.omg) takes a shorter path for NTSC instruction cycles before scanline 241 when no controller output or audio IRQ clear is pending. Both paths sample interrupt lines between the first two PPU dots. The next bus access or instruction end completes the third dot and the mapper and audio clocks. [Board tests](../../../consoles/nes/core/tests/board_tests.omg) cover a write crossing into vertical blank, NMI latency and delayed strobes. DMA, PAL and `--reference` use the general path.

On Windows, run Contra (U) with one worker pinned to logical processor 6. Set N to 0 or 1 for headless or rendered output. A was `ffec7fd` and B added only this dispatch change.

~~~sh
build/nes/fleet/omega-program 1 980 1 --run 1 tests/nes/fleet/run.pads --render N contra.nes
build/nes/fleet/omega-program 1 240 1 --profile 740 tests/nes/fleet/run.pads --render N contra.nes
~~~

| Output | A CPU ms/field | B CPU ms/field | Reduction | A active wall ms/field | B active wall ms/field |
|---|---:|---:|---:|---:|---:|
| Headless | 1.778 | 1.702 | 4.3% | 2.35, 2.00 | 1.95, 2.29 |
| Rendered | 2.140 | 2.009 | 6.1% | 2.44, 2.45 | 2.27, 2.18 |

CPU means include startup and all 980 fields over ABBA then BAAB. The first rendered block also ran two discarded audio experiments between the B samples. Active wall times use the profiler's full-board timer for the last 240 fields in BAAB order. The headless active samples overlap. These short shared-host runs cannot establish sustained fleet throughput.

All final slot reports matched within each mode, including 29,182,394 cycles, 963 polls, 782,643 samples, PCM digest 12189658740106160480 and rendered picture digest 12933020947027449425. With the CPU fetch refactor in `9dc0fb8`, both the optimized and `--reference` rendered replays matched the same baseline. Separate checks matched Super Mario Bros. 3 (MMC3, 480 fields rendered) and Castlevania III (MMC5, 1,170 headless).

### CPU reads and mapper clocks

On CPU reads from mirrored RAM and from PRG on mappers 0–4, skip the register and cartridge side-effect checks that cannot apply to these addresses. Keep PRG bank and pin decoding, both bus latches and the complete cycle. DMA still decodes its external and internal addresses separately. Mappers 0–4 also skip the per-cycle cartridge callback and expansion audio dispatch. Their APU, mixer and PPU clocks still run, including the deferred NTSC edge and MMC3 PPU address events. `--reference` selects the original dispatch.

With `1 120 1 --profile 740 tests/nes/fleet/run.pads --render 0 contra.nes` at `fcab13a`, one probe spent 2.11 ms per field on the board, 1.34 ms on isolated bus cadence, 0.77 ms on isolated video and 0.31 ms on isolated audio. Cadence includes video and audio. These are overlapping wall times from a shared host.

For the paired CPU measurements, run `1 910 1 --run 1 tests/nes/fleet/run.pads --render N contra.nes` in one process per sample, pinned to logical processor 6. Use the same Omega 0.1.0 dc282c62 Windows x86-64 build settings and the same MOS CPU sources for A (`fcab13a`) and B (the new dispatch). Each cell reports process CPU milliseconds per field, including launch overhead. The second group reverses the order. Each mean uses four runs per build.

| Render count | A B B A | B A A B | Mean A | Mean B | CPU reduction |
|---|---|---|---:|---:|---:|
| 0 | 1.923 1.803 1.734 1.975 | 2.009 2.232 1.923 1.734 | 2.013 | 1.820 | 9.6% |
| 1 | 2.387 2.078 2.146 2.370 | 2.095 2.455 2.421 2.043 | 2.408 | 2.090 | 13.2% |

Complete slot reports matched between builds in each mode. The rendered replay also agreed with `--reference`. Both modes reached PC 49239 after 27,097,758 CPU cycles, 893 polls and 726,735 samples. The Start-only control ended at PC 49245 with different RAM and PCM on both builds. Early slot comparisons also agreed for Super Mario Bros. 3 (480 fields, headless), Kirby’s Adventure (360, rendered) and Castlevania III (320 and 600, rendered). These short checks cover single-board CPU cost and replay agreement. Sustained fleet throughput and compatibility need separate tests.

The headless samples overlap. The largest measured gain was in rendered Contra. The MMC5 cartridge in Castlevania III still uses the general cartridge and audio paths. One 320-field pair cost 4.3% more CPU with the change and a 600-field A B B A group averaged 2.8% less. Those observations do not establish a speedup for that mapper.

### Background data dots and late scanline work

With stable NTSC rendering, each full visible line has 34 groups of eight background dots. Phases 2, 4 and 6 only shift the planes. Bypassing fetch dispatch at these phases removes 102 calls per fully rendered line. The settled-dot path also handles dots 255–336, including the last two pixels, 64 sprite fetch dots and 16 background prefetch dots. It still clocks one dot at a time. PAL, a connected gun or receiver, and pending port writes continue through the reference path.

For a fixed amount of work, compare `1 910 1 --run 1 tests/nes/fleet/run.pads --render N contra.nes` at base `d728905` (A) and with both changes (B). The headless run also measured a background-only intermediate (I). The figures below are process CPU milliseconds per frame, averaged by build across two samples on one logical processor. Windows x86-64, Omega 0.1.0 dc282c62. No other instance ran in the process.

| Render count | Execution order | A | B |
|---|---|---:|---:|
| 0 | A I B B I A | 2.35 | 2.23 |
| 1 | B A A B | 2.51 | 2.46 |

The rendered and headless slot reports also agreed with `--reference` on Contra (910 frames), Castlevania III (2,250), Super Mario Bros. 3 and Mike Tyson’s Punch-Out!! (210 each). These checks cover mapper IDs 2, 5, 4 and 9. The short runs on the last two titles verify early execution only. Tests in [video_tests.omg](../../../consoles/nes/core/tests/video_tests.omg) cover the delayed DAC output, sprite-zero window, scroll transfer, plane shifts and MMC3 address latch directly.

Across four jungle probes per build (`1 120 1 --profile 740`, headless, A B B A then B A A B), the mean isolated PPU wall time went from 0.929 to 0.921 ms per frame and bus cadence from 1.593 to 1.562 ms. The full-board spans in the same probe rose from 2.396 to 2.502 ms. Individual PPU samples ranged from 0.848 to 0.987 ms, larger variation than the mean change. The paired CPU results and reduced dispatch count support the change, but these shared-host timings do not settle the effect on sustained throughput.

## Short scaling checks

These are startup and scheduling diagnostics over 120 fields with output disconnected, without warm-up. They are unsuitable for sustained performance claims. Run the mixed input above, one-field barriers, with up to 16 workers and the first min(4, count) images. Aggregate FPS by number of consoles follows.

| Consoles | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FPS | 194.79 | 292.81 | 371.89 | 582.01 | 982.63 | 1162.76 | 1672.25 | 1695.19 | 1388.63 |

Holding 32 consoles fixed, every worker count gave identical ordered slot reports. Efficiency divides the measured speedup by the worker count. A value above 100% indicates that the single-worker run was particularly disadvantaged by other activity. Use the same input on a quiet machine to tune the pool.

| Threads | Aggregate FPS | Speedup | Efficiency |
|---:|---:|---:|---:|
| 1 | 134.71 | 1.00 | 100.0% |
| 2 | 365.75 | 2.72 | 135.8% |
| 4 | 754.78 | 5.60 | 140.1% |
| 8 | 845.12 | 6.27 | 78.4% |
| 16 | 1587.36 | 11.78 | 73.6% |
| 20 | 1811.8 | 13.45 | 67.2% |
| 24 | 1785.95 | 13.26 | 55.2% |
