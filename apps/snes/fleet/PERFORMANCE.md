# Native performance and limits

Windows x86-64, Intel Core i9-12900K, 16 physical cores, 24 logical processors, RTX 4090. The compiler was Omega 0.1.0 dc282c62 with default optimization. These measurements came from a shared workstation with changing background load. They characterize the runs observed here. They do not certify a dedicated machine or any other host.

## Grouping sound DSP voice phases

During [sound bus catch-up](../../../consoles/snes/core/audio/smp/README.md), the first 21 DSP clocks contain seven complete three-clock groups. When all three clocks can pass before the next observation, [the driver](../../../consoles/snes/core/audio/dsp/driver.omg) enters those stages together. Partial groups, echo and voice zero's split synthesis still advance one clock at a time. A test compares the streaming path with individual bus clocks every seven clocks for 224 clocks, covering all 32 stopping phases.

These measurements used one worker on logical CPU 6. The baseline was f3fc266. The two replays used the commands in the next section with both render settings. Four paired headless trials and two paired rendered trials per game alternated build order. The isolated sound probe runs a copy with no concurrent CPU writes. Full process CPU time includes warm-up and component probes.

| Scene | Render | Sound ms/field before → after | Full ms/field before → after | Process CPU ms before → after |
| --- | --- | ---: | ---: | ---: |
| F-Zero | off | 0.294 → 0.272 | 1.126 → 1.113 | 1234 → 1215 |
| F-Zero | on | 0.286 → 0.262 | 1.536 → 1.512 | 2227 → 2195 |
| Super Mario World | off | 0.261 → 0.235 | 0.680 → 0.658 | 1852 → 1813 |
| Super Mario World | on | 0.253 → 0.233 | 1.253 → 1.258 | 4211 → 4172 |

All 24 observations agreed with uninterrupted reference replays for the same scene and mode, including PCM and any picture. Rendered World wall time increased slightly. The small whole-process changes need a longer run on a quiet host for a fleet estimate.

## Repeating a storage loop across display events

During World fields 2851–2960, a counter build of `651dc7e` attributed 20,203,614 master clocks to verified [read-only polling loops](#read-only-polling-loops), about half the active window. It observed 236,218 attempts to recognize those loops. F-Zero fields 1491–1650 had 4,379,798 clocks in verified loops and 286,319 attempts. The horizontal timer was enabled on every sampled F-Zero CPU read and the board dispatched HDMA 35,840 times including initialization.

Once the [field runner](../../../consoles/snes/core/console.omg) verifies a fixed point, it can now repeat whole instruction pairs across active rows when IRQ, HDMA and controller edges cannot intervene. The [sequencer](../../../consoles/snes/core/clock/timing.omg) runs up to each line boundary, charges the 40 refresh clocks and performs normal HBlank work. Repetition stops before line 225, including in overscan. With IRQ or HDMA enabled, the shorter path can cross refresh only when no horizontal timer event can occur before HBlank. It stops before HBlank. Single stepping and `--reference` still run every instruction.

Compared the baseline (A) against this change (F) without counters. One board and one worker ran pinned to logical CPU 6. World headless pairs ran AF, FA, FA, AF. F-Zero headless pairs ran FA, AF. Rendered pairs used the opposite order for each game. Repeat the following with `--render 1` for rendered playback.

~~~sh
build/snes/fleet/omega-program 1 110 1 --profile 2850 --render 0 tests/snes/island.sgc world.zip
build/snes/fleet/omega-program 1 160 1 --profile 1490 --render 0 tests/snes/fleet/mute_city.sgc f-zero.zip
~~~

Mean wall milliseconds per active field and mean CPU seconds per process follow. Process CPU includes startup, warm-up and both isolated probes.

| Replay | Full board A / F | Isolated video and clocks A / F | Isolated audio A / F | Process CPU A / F |
| --- | ---: | ---: | ---: | ---: |
| Super Mario World (USA), headless | 0.777 / 0.676 | 0.187 / 0.188 | 0.263 / 0.251 | 2.043 / 1.906 |
| Super Mario World (USA), rendered | 1.370 / 1.286 | 0.797 / 0.792 | 0.258 / 0.254 | 4.324 / 4.156 |
| F-Zero (USA), headless | 1.157 / 1.131 | 0.218 / 0.213 | 0.298 / 0.290 | 1.266 / 1.227 |
| F-Zero (USA), rendered | 1.529 / 1.545 | 0.821 / 0.839 | 0.283 / 0.282 | 2.273 / 2.250 |

World ran faster in all eight active windows, averaging 13.0% less time headless and 6.1% less rendered. F-Zero was faster once and slower once in each mode. Its mean time fell 2.3% headless and rose 1.1% rendered. Process CPU fell in eleven pairs and tied in one, totaling 32.547 s on A and 31.203 s on F (4.1% less). The unchanged audio probe also varied by up to 4.6% across group means. Shared-host results include that variation. Sustained fleet performance remains unmeasured.

Every measured slot matched its uninterrupted A `--reference` control through field 2960 or 1650 on PC, master clock, input polls, stereo sample count, cumulative PCM, memory and picture when rendered. [Timing tests](../../../consoles/snes/core/tests/polling_tests.omg) compare 85 pairs with 170 individual CPU steps across three refresh stalls and check both OBJ overflow flags, pixels, clock wrap, watchdog limits and event boundaries.

## Event-free bus intervals and Mode 7 priority

The [clock sequencer](../../../consoles/snes/core/clock/timing.omg) reuses the CPU read path's event check for writes, idle cycles and DMA. Both clocks still advance on each interval. Refresh, horizontal IRQ, controller deadlines, HBlank, HDMA and line boundaries use the full sequencer. The [Mode 7 compositor](../../../consoles/snes/core/video/raster/raster.omg) checks BG1 priority before sampling a texel when one screen needs BG1 and neither mosaic nor a layer window affects it. This leaves the higher-priority OBJ sample intact.

Compared `c1aa9e3` (A) with both changes (F). One board and one worker ran pinned to logical CPU 6. Four pairs ran AF, FA, FA, AF for each headless case and in reverse order for the rendered case. Replay from reset with the following active windows. For rendered F-Zero change `--render 0` to `--render 1`.

~~~sh
build/snes/fleet/omega-program 1 160 1 --profile 1490 --render 0 tests/snes/fleet/mute_city.sgc f-zero.zip
build/snes/fleet/omega-program 1 110 1 --profile 2850 --render 0 tests/snes/island.sgc world.zip
~~~

Mean active wall milliseconds per field and mean CPU seconds per process follow. CPU time includes startup, warm-up and isolated probes. The video and clock probe omits CPU writes. The audio probe runs the unchanged sound path.

| Replay | Full board A / F | Isolated video and clocks A / F | Isolated audio A / F | Process CPU A / F |
| --- | ---: | ---: | ---: | ---: |
| F-Zero (USA), rendered | 1.699 / 1.658 | 0.905 / 0.883 | 0.305 / 0.307 | 2.301 / 2.230 |
| F-Zero (USA), headless | 1.189 / 1.172 | 0.248 / 0.210 | 0.299 / 0.301 | 1.324 / 1.273 |
| Super Mario World (USA), headless | 0.824 / 0.788 | 0.226 / 0.187 | 0.267 / 0.265 | 1.984 / 1.918 |

CPU time fell in eleven pairs and tied in one, totaling 22.438 s on A and 21.688 s on F (3.3% less). Isolated video and clock time fell in every pair. Full-board wall time fell in three of four rendered pairs and two of four pairs per headless game. One unusually slow baseline window in World contributed much of its mean improvement. These short shared-host samples leave sustained fleet throughput unmeasured.

All 24 profile reports matched the uninterrupted A `--reference` controls through field 1650 or 2960 on PC, master clock, polls, audio pair count, cumulative PCM, memory and picture when rendered. The [32,768-row scanline comparison](../../../tests/snes/raster/README.md#comparing-two-renderers) matched the baseline SHA-256.

## Grouped sound clocks during headless play

A temporary counter build observed 2,726,177 sound cycles in F-Zero fields 1491–1650, including 206,486 writes and 8,697 DSP register reads. World fields 2851–2960 had 1,874,247 sound cycles, 94,648 writes and 908 DSP register reads. A separate replay of 17,038 DSP clocks from each field's starting state took about 0.14 ms per field in both games. It omitted concurrent sound CPU writes. The [streaming bus](../../../consoles/snes/core/audio/smp/README.md#shared-ram-and-dsp-order) can group DSP work between observable events while still executing every sound clock.

Compare `d399d6d` (A) against this change (C) with counters removed. One board and one worker ran pinned to logical CPU 6. Four paired runs per game used CA, AC, AC, CA for F-Zero and the reverse order for World. Each replay started at reset. The table shows mean milliseconds per active field after warm-up.

~~~sh
build/snes/fleet/omega-program 1 160 1 --profile 1490 --render 0 tests/snes/fleet/mute_city.sgc f-zero.zip
build/snes/fleet/omega-program 1 110 1 --profile 2850 --render 0 tests/snes/island.sgc world.zip
~~~

| Replay | Full board A / C | Isolated audio A / C | Isolated video and clocks A / C |
| --- | ---: | ---: | ---: |
| F-Zero (USA) | 1.167 / 1.099 | 0.325 / 0.286 | 0.237 / 0.229 |
| Super Mario World (USA) | 0.823 / 0.761 | 0.275 / 0.254 | 0.216 / 0.208 |

Full-board times fell in all eight pairs by an average of 5.8% for F-Zero and 7.5% for World. Isolated audio fell 12.1% and 7.6%. Even the unchanged video and clock probe ran about 3.6% faster on C, so the observed gains include shared-host variation. Sustained throughput with 128 resident boards remains unmeasured for this change.

All eight reports per game matched a fixed-length `--reference` run on A in PC, master clock, input polls, stereo sample count, cumulative PCM and memory. Separate rendered replays on C also matched A's rendered reference pictures at fields 1650 and 2960. Use the baseline executable for this differential because both CPU decoding modes on C use the same sound bus.

## Color windows during active play

A counter build observed 35,840 fully lit rows with color-window controls enabled during F-Zero fields 1491–1650. On row 144 of the last field, the window's left endpoint was 1 and its right endpoint was 0. CGWSEL was `0x10`, confining math to this empty window. [Output](../../../consoles/snes/core/video/raster/output.omg) now copies main-screen colors directly on narrow full-brightness rows when clipping is disabled and no dot can use color math. Partial intervals keep the per-dot mixer. World’s 24,640 lit rows in fields 2851–2960 had color-window controls disabled.

Compare `d1ab3fb` (A) and the new output path (B), both without counters, with Silicon `729437f`. Four pairs used one board, one worker and logical CPU 6. F-Zero ran AB, BA, BA, AB and World used the reverse order. Times are arithmetic means in milliseconds per active field after warm-up. Isolated probes start with a copy of the board and omit CPU writes, so their times cannot be added to estimate total cost.

~~~sh
build/snes/fleet/omega-program 1 160 1 --profile 1490 --render 1 tests/snes/fleet/mute_city.sgc f-zero.zip
build/snes/fleet/omega-program 1 110 1 --profile 2850 --render 1 tests/snes/island.sgc world.zip
~~~

| Replay | Full board A / B | Isolated video and clocks A / B | Isolated audio A / B |
| --- | ---: | ---: | ---: |
| F-Zero (USA) | 1.876 / 1.732 | 1.157 / 0.898 | 0.327 / 0.320 |
| Super Mario World (USA) | 1.431 / 1.448 | 0.845 / 0.839 | 0.280 / 0.275 |

F-Zero was faster in all four active windows, averaging 7.7% less full-board time and 22.4% less isolated video and clock time. World was faster twice and slower twice, averaging 1.2% more full-board time. These short, shared-host samples do not predict sustained 32-board performance. Headless execution already omits the output stage.

Each replay matched its fixed-length rendered `--reference` on PC, master clock, input polls, audio count, cumulative PCM, memory and picture. The [synthetic raster comparison](../../../tests/snes/raster/README.md#comparing-two-renderers) matched the baseline digest across 32,768 rows.

## Read-only polling loops

The [field runner](../../../consoles/snes/core/console.omg) on fixed-map boards uses a repeated PC as a hint to observe two more instructions through Silicon. Repetition requires the whole CPU state and the bus data latch to return to their initial values. Every write and every read outside the quiet storage path cancels observation. DMA, interrupt, controller, arithmetic and cartridge activity can also veto it. The runner advances by whole iterations and charges every instruction to the field budget. This initial version stopped at the next [clock limit](../../../consoles/snes/core/clock/timing.omg). The [later version](#repeating-a-storage-loop-across-display-events) calls the sequencer for eligible display events inside a verified loop.

[Tests](../../../consoles/snes/core/tests/polling_tests.omg) exercise writes of the same byte, serial reads, register changes, pending transfers, IRQ, refresh, HDMA, the short NTSC line and budget limits. A counter build found zero WAI cycles in either full replay. The measured binaries did not contain counters.

Compare baseline `53944c3` (A) and this change (C) using one board and one worker on logical CPU 6. Four pairs per title used AC, CA, CA, AC for F-Zero and CA, AC, AC, CA for World. Each run replayed the tape from reset. Process CPU seconds include warm-up, the isolated component probes and observation. Full-board wall time uses only the 160 race fields or 110 island fields after warm-up. This shared host can preempt the measured process.

~~~sh
build/snes/fleet/omega-program 1 160 1 --profile 1490 --render 0 tests/snes/fleet/mute_city.sgc f-zero.zip
build/snes/fleet/omega-program 1 110 1 --profile 2850 --render 0 tests/snes/island.sgc world.zip
build/snes/fleet/omega-program 1 1650 1 1 --render 0 --reference tests/snes/fleet/mute_city.sgc f-zero.zip
build/snes/fleet/omega-program 1 2960 1 1 --render 0 --reference tests/snes/island.sgc world.zip
~~~

| Replay | CPU seconds total A / C | Mean active ms/field A / C | Median active ms/field A / C |
| --- | ---: | ---: | ---: |
| F-Zero (USA) | 6.922 / 5.406 | 1.232 / 1.287 | 1.195 / 1.235 |
| Super Mario World (USA) | 10.984 / 8.313 | 0.993 / 0.805 | 0.986 / 0.803 |

Process CPU fell in all eight pairs, totaling 17.906 s before and 13.719 s after (23.4% less). Mean wall time fell 18.9% in World’s active window. F-Zero’s race window averaged 4.4% slower, with two pairs faster and two slower. Its isolated raster and clock probe also varied, averaging 0.241 ms/field before and 0.295 after. The probe never enters the changed CPU loop. These data do not establish a race speedup.

Each profiled slot matched the uninterrupted headless reference on field, PC, master clock, controller polls, audio sample count, cumulative PCM and memory digest. Repeating the fixed-length controls with `--render 1` both with and without `--reference` also matched picture digests. These measurements cover deterministic single-board replay. Sustained 128-board throughput remains unmeasured for this change.

## Fixed-cartridge storage reads

Compared the same source at `3dbf236` before and after routing quiet direct-map reads to the storage decoder. Both executables used Silicon `caa1140` and the Windows SDK above. Each paired trial ran a single board pinned to logical CPU 6 with the same tape and field count. These are sums across trials. Process CPU time includes startup. The fleet clock measures the timed fields and can include preemption.

| Output | Trials | Fields per build | CPU seconds before / after | Fleet seconds before / after |
| --- | ---: | ---: | ---: | ---: |
| Headless | 5 | 8,860 | 9.016 / 8.641 | 10.254 / 9.554 |
| Rendered in memory | 5 | 8,860 | 15.422 / 15.031 | 17.022 / 16.888 |

Each mode used Super Mario World (USA) twice for 1,250 fields and once for 2,960, plus F-Zero (USA) twice for 1,700. Swap binary order on the second run of each short trial. Set N to 0 or 1 for the output mode.

~~~sh
build/snes/fleet/omega-program 1 1250 1 1 --render N tests/snes/island.sgc world.zip
build/snes/fleet/omega-program 1 2960 1 1 --render N tests/snes/island.sgc world.zip
build/snes/fleet/omega-program 1 1700 1 1 --render N tests/snes/fleet/mute_city.sgc f-zero.zip
build/snes/audit/omega-program 8 path-to-library
~~~

All ten pairs ended with identical slot reports. CPU time fell by 4.2% headless and 2.5% rendered across these samples. Individual wall times varied in both directions. Shared-host single-board results do not establish fleet capacity. The eight-field library audit completed 760 of 763 archives with no differences against the reference path and no stopped executions. Three rejected inputs (Super 8, Tri-Star and a nested collection) produced exit 3. This short check covers initial execution only.

## Two-thread wall check

The SDL2 wall ran 32 resident consoles with 32 previews, one repeated image and a two-thread cap including the caller. On the shared Windows host, F-Zero reached 17.339 FPS per preview after 1490 warm-up presentations. All 18 measured batches in the one-second sample missed 60 Hz. The p95 batch was 62.20 ms. The hidden accelerated window includes texture upload and presentation without speaker output. Visible compositor behavior and sustained capacity remain unmeasured in this check.

```sh
build/snes/wall/omega-program 32 32 1 --threads 2 --offscreen 1490 tests/snes/fleet/mute_city.sgc game.zip
```

### Starting at the race checkpoint

With `--offscreen-from 1490` the same two-thread configuration executed 1,490 setup fields instead of 47,680. All 32 consoles then ran 28 fields each, including one untimed presentation. The 27 measured batches averaged 26.736 FPS per preview with a 44.75 ms p95 and 27 missed 60 Hz deadlines. The two runs were made under different host loads. The reduction in setup work is exact. The timing difference does not establish a steady-state speedup.

All 32 reports at field 1518 matched one uninterrupted reference run on frame count, PC, master clock, controller polling, audio count, PCM, memory and picture digests. A second run with four boards, two previews and two games crossed two page changes and matched four reference boards at field 333, including both final pictures. When repeating these checks use the reported final field count, which varies with host load.

```sh
build/snes/wall/omega-program 32 32 1 --threads 2 --offscreen-from 1490 tests/snes/fleet/mute_city.sgc game.zip
build/snes/fleet/omega-program 1 1518 1 1 --render 1 --reference tests/snes/fleet/mute_city.sgc game.zip
build/snes/wall/omega-program 4 2 1 --threads 2 --offscreen-from 4 tests/snes/fleet/mute_city.sgc world.zip game.zip
build/snes/fleet/omega-program 4 333 1 1 --render 4 --reference tests/snes/fleet/mute_city.sgc world.zip game.zip
```

## Short serial active-play controls

These runs test the [scene warm-up](README.md#independent-movies-and-repeatable-scenes) at the target board counts. The [island input](../../../tests/snes/island.sgc) changes from `0000` at field 2910 to `4100` at 2911. Each eight-field pass replays fields 2910–2917. One worker ran on logical CPU 2, first 32 boards with the full PPU picture and no SDL presentation, then 128 with pictures disconnected. Audio and controller polling remained active.

~~~sh
build/snes/fleet/omega-program 32 2 1 --scene 2909 8 --render 32 tests/snes/island.sgc world.zip
build/snes/fleet/omega-program 128 2 1 --scene 2909 8 --render 0 tests/snes/island.sgc world.zip
build/snes/fleet/omega-program 1 2915 1 1 --render 1 --reference tests/snes/island.sgc world.zip
~~~

Each scene used one checkpoint. The 2909 warm-up board-fields replaced 93,088 or 372,352 when every board warmed separately. Setup includes one complete practice pass and rewind. Every measured step ran the entire fleet. Loop rewinds after timing started are included in measured seconds. Whole-process wall time also includes startup, media access, observation and shutdown.

| Boards | Setup s | Practice board-fields | Measured s | Measured board-fields | Whole process s | FPS each | Misses / steps |
|---|---:|---:|---:|---:|---:|---:|---:|
| 32 rendered | 10.762 | 256 | 2.002 | 704 | 18.139 | 10.986 | 22 / 22 |
| 128 headless | 4.130 | 1024 | 2.036 | 1792 | 8.030 | 6.877 | 14 / 14 |

Both runs ended six steps into a pass at field 2915. For a repeat, use the actual final field from the slot reports as the length of the uninterrupted reference. Every slot agreed with its reference on PC, master clock, 2530 polls, 1,552,110 stereo sample pairs, PCM and memory. All 32 rendered pictures matched. These brief, shared-host, single-worker samples missed every 60 Hz deadline. They establish repeatability at both board counts, without measuring sustained parallel throughput.

## Repeated scenes and GPU checks

Each run includes 60 measured seconds. Super Mario World repeats the last 110 fields of the island tape and Star Fox the last 224 of the Corneria tape. These active windows include the reviewed input changes documented in [verification](../../../docs/snes/VERIFICATION.md). Both runs finished in agreement with uninterrupted reference playback at the same movie position. Each CLI render counts a full PPU picture with no SDL presentation. The mixed runs exercise the current accelerated window, including the status strip and texture uploads, with the window hidden. Use the earlier visible measurements below for the actual desktop. The 20-thread World and 16-thread Star Fox scenes used the original upload-buffer layout. The 24-thread repeat used the current layout with more background contention and matched the reference at field 2959. Change 20 to 24 in the first command to repeat it. The load changed between runs, so the difference cannot be attributed to thread count alone.

~~~sh
build/snes/fleet/omega-program 128 60 20 --scene 2850 110 --render 0 tests/snes/island.sgc world.zip
build/snes/fleet/omega-program 32 60 16 --scene 4876 224 --render 32 tests/snes/gsu/flight.sgc star-fox.zip
build/snes/wall/omega-program 32 32 60 --offscreen 420 tests/snes/island.sgc game1 game2 game3 game4
build/snes/wall/omega-program 128 32 60 --offscreen 120 tests/snes/island.sgc game1 game2 game3 game4
~~~

| Workload | Aggregate FPS | Each | 60 Hz factor | p50 / p95 / p99 ms | Missed / steps | CPU | Peak MiB | MiB / slot |
|---|---:|---:|---:|---|---|---:|---:|---:|
| 128 World, headless | 7509.0 | 58.66 | 0.978 | 16.50 / 20.25 / 32.70 | 1516 / 3520 | 54.26% | 244.55 | 1.91 |
| 128 World, headless, 24 threads | 4925.3 | 38.48 | 0.641 | 23.85 / 45.70 / 58.00 | 1895 / 2309 | 40.76% | 188.62 | 1.47 |
| 32 Star Fox, rendered | 1563.8 | 48.87 | 0.814 | 20.25 / 31.60 / 41.70 | 2098 / 2933 | 47.08% | 76.26 | 2.38 |
| 32 mixed, hidden window | 1418.1 | 44.32 | 0.739 | 20.70 / 37.35 / 49.00 | 2249 / 2659 | 26.68% | 160.92 | 5.03 |
| 128 mixed, 32 rotating | 2953.5 | 23.07 | 0.385 | 40.05 / 71.30 / 96.55 | 1385 / 1385 | 38.36% | 396.91 | 3.10 |

The current four-image residency check used `1024 3 16 1 --render 0 -` and reported 1,024 distinct slots at field three. Peak working set was 1,391.03 MiB, 1.36 MiB per slot. Moving texture staging out of the CLI saves 448 KiB of inline storage per board. The desktop now sends 256 pixels per ordinary row and retains all 512 samples of a wide row.

### Where the time goes

~~~sh
build/snes/fleet/omega-program 1 110 1 --profile 2850 --render 0 tests/snes/island.sgc world.zip
build/snes/fleet/omega-program 1 224 1 --profile 4876 --render 1 tests/snes/gsu/flight.sgc star-fox.zip
~~~

| Mean ms per sample | Full board | SMP and DSP | Raster and clocks | GSU |
|---|---:|---:|---:|---:|
| World, headless | 5.64 | 1.67 | 0.86 | n/a |
| World, rendered | 5.72 | 0.96 | 3.29 | n/a |
| Star Fox, headless | 8.26 | 0.68 | 0.64 | 1.74 |
| Star Fox, rendered | 10.38 | 0.88 | 0.71 | 1.85 |

The [probe](../boards/cost.omg) copies pre-field state outside each measured span, then synchronizes the audio processor or GSU to a target 357,366 master clocks ahead, or issues 44,671 eight-clock advances on scratch state. It also measures real execution separately. Isolated probes omit concurrent CPU writes, DMA and chip handshakes. They overlap and do not add up to a complete field. Wall times include preemption.

World shows substantial composition work with pixels connected. Headless throughput still pays for audio, bus traffic and timing. A 20-thread target of 7,680 fps allows only 2.60 ms of worker time per board under ideal scheduling. Mean World barrier time was 17.05 ms against 16.67 ms, with p99 almost twice the budget. The fixed-work results below show the gains from direct decoding and batching CPU reads between observable timing edges. Star Fox also pays for GSU execution and synchronization. Its 20.46 ms mean barrier already exceeds budget before display upload, even with no cable simulation. Removing the receiver or changing the GPU alone cannot recover that time.

### Complete eight-pixel background rows

The indexed compositor now handles full rows with fixed byte positions and reverses a flipped row once. Partial rows still sample each dot separately. A scroll test compares all eight outputs against individual samples in both directions at two, four and eight bits per pixel. It includes a priority conflict and a transparent pixel over a previous layer.

For the Windows comparison, A was `f73f838`, B the row change, both built with Omega dc282c6. Pin one process to logical CPU 6. Run Super Mario World using the following command, replacing 2960 with 1250 for the shorter cases.

~~~sh
build/snes/fleet/omega-program 1 2960 1 1 --render 1 tests/snes/island.sgc world.zip
~~~

The order was ABBA at 1250, BAAB at 2960, ABBA at 2960 and BAAB at 1250. Each build executed 16,840 fields. All paired slot observations matched. Summed process CPU time fell from 28.594 s to 28.016 s (2.02%). The fleet's elapsed timers summed to 30.336 s and 29.332 s. Other jobs were active on the host. This measures a single rendered workload, including startup, and makes no headless or sustained real-time claim.

### Indexed background row comparison

An active Super Mario World field at line 112 had BGMODE 01, TM/TS 15/02 and TMW/TSW 15/02. The [row compositor](../../../consoles/snes/core/video/raster/indexed.omg) checks whether a window can mask any dots before taking the indexed path. Merely checking for unset screen mask bits missed this workload.

Compare the baseline at `d728905` (A) with row composition and constant window handling (B). Use the same worker affinity for both binaries. The Windows run pinned the process to logical CPU 2. The timings below cover 110 fields after warm-up. Process CPU time covers the whole run including warm-up and probes.

~~~sh
build/snes/fleet/omega-program 1 110 1 --profile 2850 --render 1 tests/snes/island.sgc world.sfc
~~~

| Order | Full board ms/field | Isolated raster and clocks ms/field | Process CPU seconds |
|---|---:|---:|---:|
| A | 3.992 | 2.347 | 10.000 |
| B | 2.976 | 1.646 | 8.781 |
| B | 3.024 | 1.638 | 8.516 |
| A | 3.707 | 2.229 | 9.531 |

Mean full-board wall time fell 22% and isolated raster time fell 28% in this short comparison. The host was shared, and neither the headless path nor sustained fleet scaling was measured here. All four runs agreed at field 2960 on PC, master clock, polls, sample count, PCM, memory and picture. The [32,768-line synthetic comparison](../../../tests/snes/raster/README.md#comparing-two-renderers) reproduced the recorded 27,244,544-byte stream digest.

### Narrow color output comparison

World’s island replay reached field 2851 with CGWSEL `$02` and CGADSUB `$20`. In this configuration only a backdrop sample can require sub-screen addition. The [output stage](../../../consoles/snes/core/video/raster/output.omg) handles opaque samples directly on full-brightness narrow lines with no color window effects and no math on BG or OBJ layers. A transparent main sample with a missing sub pixel uses a fallback computed once per line.

Compare `fcab13a` (A) and this change (B) with one worker, one rendered board and process affinity set to logical CPU 2. Each row measures the same 110 fields. Process CPU includes the 2850-field warm-up.

~~~sh
build/snes/fleet/omega-program 1 110 1 --profile 2850 --render 1 tests/snes/island.sgc world.zip
~~~

| Order | Full board ms/field | Isolated raster and clocks ms/field | Isolated audio ms/field | Process CPU seconds |
|---|---:|---:|---:|---:|
| A | 2.167 | 1.185 | 0.311 | 7.750 |
| B | 1.865 | 0.951 | 0.285 | 5.516 |
| B | 1.892 | 0.933 | 0.297 | 5.203 |
| A | 2.175 | 1.138 | 0.293 | 4.875 |

Mean full-board time fell 13.5% and isolated raster time fell 18.9% in this active window. Even the untouched audio probe varied and whole-process cost fluctuated across runs. These short shared-host measurements do not establish a sustained rate at 32 or 128 boards. The headless path already omits composition.

At field 2960 all four runs agreed on PC, master clock, 2575 input polls, sample count, PCM, memory and picture. A separate [replay audit](README.md#replaying-inputs) found the same results on a serial reference and a rendered/headless pair, omitting picture for the disconnected slot. The [synthetic scanline digest](../../../tests/snes/raster/README.md#comparing-two-renderers) also matched across 32,768 lines.

### Mode 7 during the Mute City race

A temporary counter in the live renderer counted 28,320 enabled Mode 7 BG1 rows and no Mode 7 BG2 rows among 35,840 lit rows during F-Zero fields 1491–1650. That window sampled 7,249,920 Mode 7 dots. The [affine transform](../../../consoles/snes/core/video/raster/affine.omg) now prepares the fixed terms once for each participating layer on each line. Both timed binaries ran without the counters.

Run the [Mute City tape](../../../tests/snes/fleet/mute_city.sgc) and the USA image with one worker on logical CPU 2. Alternate the baseline at `caa3ca6` (A) and the new renderer (C). Each entry is the mean wall time per field in milliseconds over 160 fields after warm-up.

~~~sh
build/snes/fleet/omega-program 1 160 1 --profile 1490 --render 1 tests/snes/fleet/mute_city.sgc "F-Zero (USA).zip"
~~~

| Run order | Full A | Full C | Isolated audio A | Isolated audio C |
|---|---:|---:|---:|---:|
| A then C | 3.376 | 2.438 | 0.512 | 0.433 |
| C then A | 3.244 | 2.554 | 0.496 | 0.439 |
| C then A | 2.838 | 2.695 | 0.427 | 0.458 |
| A then C | 3.488 | 3.293 | 0.515 | 0.543 |

Full-board time fell in all four pairs, averaging 3.236 to 2.745 ms per field (15.2%). Unchanged audio varied too, averaging 3.9% faster on C. The raster-only probe omits the live writes that change display modes during the race. These measurements cover one active scene on a shared host. Headless runs already skip composition, and sustained fleet performance needs a separate test.

All eight runs agreed on PC 59502, master clock 589653918, 1557 polls, 878553 audio pairs and the PCM, memory and picture digests at field 1650. A fixed-length rendered `--reference` run with C matched those results. A headless run matched all available fields with picture omitted. The [synthetic scanline comparison](../../../tests/snes/raster/README.md#comparing-two-renderers) matched byte for byte across all 32,768 lines.

### Horizontal timer comparison

An armed horizontal IRQ used to force both halves of every ordinary CPU read through the full timing sequencer. An instrumented F-Zero run at fields 421–470 recorded zero reads on the existing quiet path. [Timing](../../../consoles/snes/core/clock/timing.omg) now tests the programmed edge in the interval from just after the initial beam position through the final clock, including VTIME selection in combined mode. A read crossing the interrupt edge still runs both timing advances. The refresh, HBlank, HDMA, joypad and line boundary guards are unchanged.

Profile the [F-Zero (USA) race](../../../tests/snes/fleet/mute_city.sgc) headless for 160 fields after 1490 fields of warm-up. The tape accelerates and adds Right for the final 100 fields. These fixed-length runs used one worker with affinity set to logical CPU 2. Compare `eaa1c70` (A) with the shared interrupt predicate (B).

~~~sh
build/snes/fleet/omega-program 1 160 1 --profile 1490 --render 0 tests/snes/fleet/mute_city.sgc f-zero.zip
~~~

| Order | Full board ms/field, A → B | Isolated audio ms/field, A → B | Isolated raster and clocks ms/field, A → B |
| --- | ---: | ---: | ---: |
| A, B | 1.959 → 1.333 | 0.477 → 0.363 | 0.326 → 0.241 |
| B, A | 1.414 → 1.303 | 0.320 → 0.358 | 0.232 → 0.244 |
| B, A | 2.187 → 1.876 | 0.512 → 0.505 | 0.358 → 0.357 |
| A, B | 2.164 → 1.469 | 0.525 → 0.377 | 0.349 → 0.266 |

Full-board time fell in all four pairs, from 1.931 to 1.495 ms/field on average. The 22.6% mean reduction includes substantial background variation. Even the untouched audio probe fell 12.6% on average. The third pair had nearly equal component timings and a 14.2% full-board reduction. These short runs do not predict fleet throughput. All eight slot reports matched at field 1650 on PC, master clock, 1557 controller polls, 878,553 sample pairs, PCM and memory. See the [rendered comparison and steering control](README.md#replaying-inputs).

## Earlier sustained measurements

Warm up 420 fields, then measure 60 wall seconds. The mix cycles through Super Mario World, Star Fox, F-Zero and Super Metroid. All machines receive the [same input](../../../tests/snes/island.sgc) through warm-up and measurement and release buttons at EOF. These windows can include menus, idle scenes and attract sequences. In particular, a tape for one cartridge does not establish gameplay on its neighbors. The runs below predate the quiet CPU read interval optimization and the added desktop status strip.

~~~sh
build/snes/wall/omega-program 32 32 60 --bench 420 tests/snes/island.sgc game1 game2 game3 game4
build/snes/wall/omega-program 128 32 60 --bench 420 tests/snes/island.sgc game1 game2 game3 game4
build/snes/fleet/omega-program 128 60 20 --bench 420 --render 0 tests/snes/island.sgc game1
~~~

The grid used 16 threads and 32 live previews. The larger grid changed preview groups every 120 presentations. The unpaced loop measures SDL texture conversion, upload, compositing and presentation, with host audio playback muted. The emulated audio path remains active. Each step includes one field on **every** console. Aggregate FPS includes invisible boards. Only the 32-board grid row measures exclusively presented frames.

| Workload | Aggregate FPS | Each | 60 Hz factor | p50 / p95 / p99 ms | Missed / steps | CPU | Peak MiB | MiB / slot |
|---|---:|---:|---:|---|---|---:|---:|---:|
| Grid, 32 mixed | 1013.2 | 31.66 | 0.528 | 27.35 / 55.45 / 74.45 | 1900 / 1900 | 21.78% | 190.70 | 5.96 |
| Grid, 128 mixed | 1795.2 | 14.03 | 0.234 | 65.25 / 106.60 / 122.15 | 842 / 842 | 25.89% | 445.05 | 3.48 |
| Headless, 128 World | 3701.8 | 28.92 | 0.482 | 30.50 / 72.30 / 91.20 | 1631 / 1736 | 31.89% | 242.34 | 1.89 |

CPU is process CPU seconds divided by elapsed seconds and 24, including setup and warm-up. Peak is the process peak working set sampled during execution, including shared resources and excluding untouched reserved pages. Per-slot figures are amortized. Timer percentiles are upper bounds of 50 microsecond bins. The final overflow bin returns the observed maximum. A missed deadline means one barrier took over 1/60 second. Each row missed real-time targets.

## Fixed-work comparisons

One board, one thread, one-field barriers. Alternate A, B, B, A in the same session and compare the ordered reports, ignoring the picture field when it is intentionally absent. Each number is the mean process CPU milliseconds per field including startup. Only compare the two numbers on the **same row**. CPU frequency and which core ran the process changed between trials.

| Input and length | A | B | A ms | B ms |
|---|---|---|---:|---:|
| World, island, 2960 | Full picture | No picture | 3.57 | 1.83 |
| Star Fox, flight, 1990 | Full picture | No picture | 5.05 | 3.96 |
| World, island, 2960 | Reference decoder | Fixed decoder | 2.19 | 2.05 |
| World, island, 2960 | Fixed decoder | Fixed decoder plus quiet intervals | 1.56 | 1.37 |

The decoder and timing comparisons used headless output. Use `--reference` immediately after the optional render selection to compare the full reference path against all enabled optimizations. Individual changes above were measured while introducing them. The [initial measurements](README.md) give additional context.

## Short scaling checks

These are startup and scheduling diagnostics over 120 fields with output disconnected, without warm-up. They are unsuitable for sustained performance claims. Run the mixed input above, one-field barriers, with up to 16 workers and the first min(4, count) images. Aggregate FPS by number of consoles follows.

| Consoles | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FPS | 214.83 | 294.68 | 488.5 | 566.02 | 1670.85 | 1372.67 | 2259.47 | 2538.11 | 3531.39 |

Holding 32 consoles fixed, every worker count gave identical ordered slot reports. Efficiency divides the measured speedup by the worker count. A value above 100% indicates that the single-worker run was particularly disadvantaged by other activity. Use the same input on a quiet machine to tune the pool.

| Threads | Aggregate FPS | Speedup | Efficiency |
|---:|---:|---:|---:|
| 1 | 331.47 | 1.00 | 100.0% |
| 2 | 585.22 | 1.77 | 88.3% |
| 4 | 1054.06 | 3.18 | 79.5% |
| 8 | 1333.96 | 4.02 | 50.3% |
| 16 | 2725.87 | 8.22 | 51.4% |
| 20 | 2804.06 | 8.46 | 42.3% |
| 24 | 3717.96 | 11.22 | 46.7% |
