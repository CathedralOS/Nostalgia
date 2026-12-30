# Multi-console execution

For TAS search, use the [branch benchmark](../search/README.md). It warms one scene and evaluates different controller inputs on worker-local consoles. The fleet's `--scene` mode repeats the original movie with a barrier after every field.

Run from the repository root with the SDK and processor packages described in the [build instructions](../../../docs/snes/README.md#play).

```sh
omega build --offline --build-dir build/snes/fleet apps/snes/fleet/build.omg
build/snes/fleet/omega-program 4 120 4 1 --render 2 - game-a.zip game-b.sfc
build/snes/fleet/omega-program 4 2960 4 1 tests/snes/island.sgc world.zip
build/snes/fleet/omega-program 32 60 16 --bench 2850 --render 0 tests/snes/island.sgc world.zip
```

Windows executables end in `.exe`. Arguments are console count, field count, threads including the caller, fields per dispatch, input movie and one or more images. A dash selects neutral input. A thread count of zero selects the SDK physical core count. Use one field per dispatch for a barrier after every field. Zero gives each worker the whole remaining run for its current board.

* `--bench WARMUP` replaces fields per dispatch and makes the second argument a duration in seconds. The tape continues across warm-up. At EOF buttons release. Each measured step advances every board by one field. Time includes scheduling and input, excluding image loading, startup, warm-up, final observations and teardown.
* `--render COUNT` before the movie keeps the first COUNT displays connected. The default renders every board. Disconnected displays omit composition and storage. Sprite evaluation still updates the status visible to CPU reads. The clocks, audio, input, DMA and cartridge chips run in both modes. The CLI has no window.
* The image list repeats in order. For comparison use twice as many slots as images and render exactly the first half. For each pair compare the slot lines after removing the slot number and optional picture digest. Check the exit status and expected field count as well.
* Exit 2 indicates invalid arguments or tape loading, 3 a failed board or insufficient workers, and 4 failed storage allocation. A failed board is excluded from further execution. Other slots continue. A failed run is invalid for throughput comparisons.

## Independent movies and repeatable scenes

By default every board receives the same movie. To run distinct inputs, replace the movie argument with `--movies N` followed by exactly N paths. Use `-` for a neutral track. N must be between one and the number of boards. Put this option after `--render` and `--reference` if present. The tracks and cartridges each repeat from the first item in their list. Slot i takes movie `i % N` and cartridge `i % image_count`.

```sh
build/snes/fleet/omega-program 4 60 1 1 --render 2 --movies 2 - tests/snes/clock.sgc world.zip
build/snes/fleet/omega-program 8 1 1 --scene 4 3 --render 4 --movies 3 - tests/snes/clock.sgc tests/snes/start.sgc world.zip f-zero.zip
```

In the first command, slots 0 and 2 receive neutral input. Slots 1 and 3 use the tape's 32,076 Hz audio clock. Each pair contains one rendered and one headless board. Compare frames, PC, master ticks, controller polls, sample pairs, PCM and memory within each pair. The picture digest is present only for the rendered board. A tape's power events, EOF and parse failures affect only the slots following that tape.

In successful scene reports, `restores` counts whole-fleet rewinds during measurement. `restore_ticks` measures their combined wall time, including input resets. It excludes initial seeding and the restore after practice. Divide by `hz` for seconds or by `ticks` for the fraction of measured time spent rewinding. Latency and throughput include that time. A run that ends on the last field of a scene does not rewind again.

Use `--scene WARMUP SPAN` in place of `--bench WARMUP` to repeat a field range across the fleet. One board per cartridge and movie argument pair advances through warm-up. The second command warms six boards for four fields each. It saves six checkpoints and copies the first two into slots six and seven. Pairing uses argument positions, so specifying a file twice creates distinct entries even when the bytes are identical.

Each slot keeps its ROM, movie, decoder and display policy. The first occurrence of a pair has a connected display whenever any copy of it renders, since `--render` connects a prefix. The checkpoint includes CPU, RAM, PPU, audio, input state, movie cursor and cumulative PCM digest. All boards execute a full practice pass, then rewind before timing. Each timed step advances every board independently by one field. Restoring all boards at later loop boundaries counts toward the next measured step.

A successful scene reports `checkpoints` and `setup_ticks` separately. Setup covers checkpoint allocation, warm-up, copies, practice and the initial rewind. It excludes media loading, board placement, worker creation, final reports and teardown. Divide either tick count by `hz` for seconds. The fields of work are reported separately as `warmup_board_fields`, `practice_board_fields` and `measured_board_fields`. The last is `measured` times the board count. Each slot reports its final movie position, which can be earlier than the end of the span.

For a component breakdown use `--profile WARMUP` on one NTSC console and one thread, with a frame count in place of seconds. See [examples and caveats](PERFORMANCE.md).

## Differential audit

~~~sh
omega build --offline --build-dir build/snes/audit apps/snes/audit/build.omg
build/snes/audit/omega-program 120 path-to-library
~~~

The directory scan tries loose SFC and SMC files and ZIP archives, one at a time. A collection of nested ZIPs counts as a rejected container. The runner deliberately constructs a local typed board for each pass. For every image compare a rendered reference, an optimized renderer and an optimized board with pixel output disconnected. The two rendered paths must also agree on the last picture. Logs include case names and slot measurements. Exit 3 indicates rejected or stopped games, 4 a harness or enumeration error and 5 differing observations. Repeat with more than 120 fields for a longer soak. Use the explicit tape commands for controller response.

Use `--reference` after the optional `--render COUNT` to force the original memory decoder and CPU bus timing in a normal run. See [performance measurements](PERFORMANCE.md) for the measured limits, CPU costs and scaling checks.

## Replaying inputs

~~~sh
build/snes/audit/omega-program 2960 --replay tests/snes/island.sgc world.zip
build/snes/audit/omega-program 2960 --replay tests/snes/fleet/ground.sgc world.zip
build/snes/audit/omega-program 5100 --replay tests/snes/gsu/flight.sgc star-fox.zip
build/snes/audit/omega-program 5100 --replay tests/snes/fleet/coast.sgc star-fox.zip
build/snes/audit/omega-program 1650 --replay tests/snes/fleet/mute_city.sgc f-zero.zip
build/snes/fleet/omega-program 1 160 1 --profile 1490 --render 1 tests/snes/fleet/straight.sgc f-zero.zip
~~~

The replay audit exits successfully only when one serial reference run and a parallel pair with one screen disconnected finish the requested length and agree. Exit 5 means a mismatch. The reference and optimized displays must also agree on the final image. Run each control with the same image revision. Recorded fingerprints are decimal values for the final picture. They provide repeatable checks on input response and output changes.

| Tape | Field | Polls | Original | Control |
|---|---:|---:|---:|---:|
| World, island | 2960 | 2575 | 4815699565664710401 | 983658830159522312 |
| Star Fox, flight | 5100 | 4875 | 3990677544940482053 | 17534312850816501696 |
| F-Zero, Mute City | 1650 | 1557 | 15919469849063354900 | 2692267360631318402 |

The ground tape releases B during the last 26 fields. The coast tape removes the final 118 fields of steering and firing. Both controls changed memory and sound as well as the picture. The original tapes have reviewed gameplay landmarks in [verification](../../../docs/snes/VERIFICATION.md). The additional input comparisons alone cannot establish accuracy.

On F-Zero (USA), the [Mute City tape](../../../tests/snes/fleet/mute_city.sgc) presses Start through the menus, then holds B. The reviewed capture showed READY at field 1400. Right joins B at field 1551. At field 1650 the vehicle had turned and REVERSE appeared. The [straight control](../../../tests/snes/fleet/straight.sgc) keeps B alone and showed 331 km/h facing down the track. The steering tape passed the reference and rendered/headless audit. The straight control used one rendered board. Both reached 1557 polls with different pictures, PCM and memory. See the [horizontal timer comparison](PERFORMANCE.md#horizontal-timer-comparison).

The directory audit also accepts two optional numbers after the directory. Give each invocation a zero-based index and the same partition count. The partition depends on filename bytes. Six partitions covered 763 unique filenames. Across three paths per case, 760 completed 120 fields, the two small images and nested collection were rejected, and no recorded observations disagreed. This test uses neutral input.

## Desktop grid

To limit CPU use on a shared host, put `--threads N` immediately after the three positional counts and before any mode or cartridge path. It caps emulation threads including the caller. Use a positive decimal value up to 4294967295. The viewer still limits parallelism to the physical core count and the number of resident consoles. Omit the flag to keep automatic sizing. The cap does not limit threads managed independently by SDL or the graphics driver.

Build the viewer separately. It requires SDL2 and an accelerated renderer. On Windows x86-64, put the 64-bit `SDL2.dll` on PATH or beside the wall executable. Apple Silicon uses Homebrew SDL2. The Linux grid links libSDL2-2.0.so.0 and requires glibc 2.34 or newer for the worker entry point. The command-line runner has no SDL dependency. The Linux x86-64 and Apple Silicon grids were cross-compiled only. Runtime tests used Windows x86-64.

```sh
omega build --offline --build-dir build/snes/wall apps/snes/wall/build.omg
build/snes/wall/omega-program 32 32 0 game-a.zip game-b.sfc
build/snes/wall/omega-program 128 32 360 game-a.zip
build/snes/wall/omega-program 32 32 1 --threads 2 --offscreen 2 tests/snes/fleet/mute_city.sgc game-a.zip
build/snes/wall/omega-program 32 32 1 --threads 2 --offscreen-from 1490 tests/snes/fleet/mute_city.sgc game-a.zip
```

To open the directory browser, replace the image arguments with `--library DIRECTORY`. Jump by initial letter, move with the arrows or page keys, mark a set with Space and press Enter. With an empty set, Enter runs the highlighted item. Click the bracket column to toggle a mark, double-click a name to launch or use Play. The set repeats in directory sort order. Individual ZIP archives use the same loader as the CLI.

Run `build/snes/wall/omega-program 2 2 0 --check IMAGE` to exercise input routing, focus, preview switching, checkpoint restore, fork replay, single and group steps, reset and one-field checkpoint distribution. Supply just one cartridge so both slots can fork. The check feeds keyboard and mouse events into the same decoder as the window and verifies browser navigation, selection and the button latch. It does not exercise hardware gamepads or speaker output.

To start a hidden timed run deep in a movie, use `--offscreen-from FIELD MOVIE.sgc IMAGE ...`. FIELD must be positive. The wall plays through FIELD once per image argument before SDL startup and restores the remaining boards from those checkpoints in image order. The movie position, clocks, controller state and audio digest continue on each board. The first full presentation on all boards warms the display. Timing begins with field FIELD + 2 and includes normal page changes, texture uploads and presentation. Playback continues forward without rewinding.

`warmup_board_fields` counts the setup work. `presented` and `work` start after setup and include the one untimed presentation. Compare each final slot line with the fleet CLI at `from_field + presented` fields using the same tape and images with `--reference`. Only boards displaying pixels on the last field report a picture. Keep using `--offscreen` to run the entire introduction through the display loop.

For a hidden accelerated window without speaker output, replace `--bench` with `--offscreen`. The same render loop runs, but the compositor may treat a hidden window differently. For a timed presentation run, pass `INSTANCES VISIBLE SECONDS --bench WARMUP MOVIE.sgc IMAGE ...`. A page change every 120 presentations exercises the transition between visible and headless execution. Escape cancels a measurement. Use the ordinary limit form below for interactive sessions.

The arguments are resident console count, initial preview count, presentation limit and cartridge paths. Use zero as the limit to keep the window open. The limit counts presentations, including while paused. Hidden consoles keep running. Each GPU texture receives the pixels generated by its own board. The window caption reports the focused console, its frame rate, total throughput, an inspected RAM byte and the audio source.

| Key | Action |
|---|---|
| F1 | Toggle the shortcut summary in the title bar |
| Tab, Page Up, Page Down | Change focus and page through previews |
| M | Toggle a single large preview |
| [ and ] | Reduce or increase previews down to zero or up to the whole group |
| Arrows, Z, A, Backspace, Enter | Direction, B, Y, Select, Start |
| X, S, Q, W | A, X, L, R |
| Click / double-click | Focus a tile or toggle zoom |
| B | Switch between focused and broadcast input |
| K | Hold the current keyboard buttons on the focused slot. Press with all buttons released to clear |
| G | Transfer the first other attached SDL gamepad to the focused slot, swapping bindings if occupied |
| Space, P | Toggle global pause or hold the focused console |
| N, period | Advance the whole group or the selected console one frame, then pause it |
| R, F2 | Power cycle the selected console or the group |
| F5, F9 | Save or restore the focused slot |
| C | Fork into the next slot using the same image argument and focus the new branch. This replaces its state and checkpoint |
| L, U | Listen to the focused console or toggle mute |
| F | Toggle unpaced execution |
| Comma, slash | Move the WRAM address backward or forward |
| Esc | Close the viewer |

## Where the code lives

* [Board runner](../boards/runner.omg) owns session lifetime and measurements. [Instances](../boards/instance.omg) own mutable emulation state. [Workers](../boards/scheduler.omg) receive non-overlapping tickets and publish completion before the coordinator reads them.
* [Desktop](../wall/wall.omg) drives the grid. [Controls](../wall/controls.omg) update input, focus and visibility between frames. [Checkpoint operations](../boards/branch.omg) preserve emulation state separately from host controller and texture ownership.
* [Audit](../audit/audit.omg) checks cartridge compatibility and fails on replay differences. [Scene measurements](../boards/scene.omg) use the same checkpoint mechanics as desktop branches.

## Design and scheduling

The persistent pool and single compositor follow the approach studied in Starlet. Atlantis informed the choice to advance clocks only through intervals known to have no observable edge. Neither project is needed at build time or runtime. The automatic pool size uses the physical processor count, subject to the SDK worker limit and the board count. There is no hard affinity or performance-core pinning. A fast worker can claim another unstarted board in the same batch. In synchronized mode the slowest remaining board determines when a new set of inputs can be published.

The wall allocates a separate upload buffer for each slot. Workers touch these pages only when producing a visible frame. Ordinary images upload 256 columns and wide images upload 512. The GPU scales the texture to its tile. The CLI allocates no upload buffers. Fleet always uses direct digital output. Use the single-console player for the optional physical receiver.

## Ownership

Each image argument gets one immutable byte buffer. All boards referencing that argument share it. Each board owns the processor state, cartridge RAM, picture, audio ring and replay cursor. No rewind ring or physical display is allocated by the runner. At placement each board borrows an image and the exact byte range for its [input track](../boards/movies.omg). The CLI reserves 1 MiB of virtual address space per named track and packs the actual bytes into the front of the allocation. Each movie must be smaller than 1 MiB. Workers never copy the board to step a field.

One coordinator publishes a set of disjoint tickets, then increments the epoch. Workers and the coordinator claim tickets by atomic fetch-add. A release/acquire completion barrier precedes observation or reuse. The scheduler grants each worker a slice of only the console it owns. Page storage is released after joining the workers and before releasing media.

Omega 0.1.0 dc282c62 cannot zero-initialize a record with borrowed slices. Directly indexing a slice of such records at the raw borrow site also failed native lowering with “reference observation has no exact live backing”. Placement initializes the complete value once, then a typed function indexes the initialized slice. This keeps the native memory boundary out of the core.

## Independent replay checks on Windows x86-64

Run `omega build --offline --compare-tests --build-dir build/snes/boards apps/snes/boards/build.omg` for the [routing and checkpoint tests](../boards/movie_tests.omg). The following local checks used Super Mario World (USA) and F-Zero (USA).

* A single thread ran three fields with 32 rendered boards and again with 128 headless boards. Every slot matched a standalone run on the corresponding track, using neutral input and `clock.sgc`. The rendering check covered all 32 offscreen pictures.
* Six boards shared three movies including a power cycle at field four. One-thread runs at quanta 1 and 3 and a two-thread run at quantum 0 matched all three single-board controls after seven fields. A separate malformed track stopped its two slots while both healthy slots finished.
* An eight-board, two-game, three-track scene repeated fields 5–7 for one second on one thread. The final field was six. All eight slot summaries and four pictures matched an uninterrupted six-field run. A separate single-track scene matched its standalone control.
* With shared warm-up, a 14-board scene repeated fields 5–7 with seven displays connected, two games and three tracks. Six checkpoints took 24 warm-up board-fields. Practice ran 42 board-fields and the 47 measured steps ran 658. At field six all slot reports matched uninterrupted runs before and after the change. A zero-warm-up scene also matched its fixed control. A malformed warm-up movie returned exit code 3 without throughput figures.

These are short correctness checks. Sustained real-time capacity and gameplay require separate measurements.

## Checks on Windows x86-64

The local suite contained 762 individual ZIPs and one collection ZIP with 762 nested ZIP entries. The collection was excluded from cartridge counts. Every individual archive was tried with neutral input for 120 fields, in batches of up to 24 games with 8 threads and one rendered and one headless slot per game.

* 760 games completed on both paths. The final program counter, master clock, poll count, stereo sample count, PCM digest and memory digest matched between partners. The latter covers work RAM, VRAM, audio RAM and backup storage. It excludes registers and chip internals.
* 592 of the 760 recorded controller polls. All 760 produced sample pairs. 310 ended on the all-zero 256 by 224 picture digest. Startup silence and blanking are common. These checks establish execution only.
* Super 8 and Tri-Star, both 8 KiB unlicensed images, were rejected before execution as ZIPs and as raw images. A bad neighboring path also left a valid board running.
* One thread with an uninterrupted run and four threads with one-field barriers matched on the [island](../../../tests/snes/island.sgc) and [flight](../../../tests/snes/gsu/flight.sgc) tapes at fields 2,960 and 1,990 respectively. The PCM fingerprints were `c9aabf78d67fb945` and `75bacf08419988f5`. See [verification](../../../docs/snes/VERIFICATION.md) for the reviewed scenes. These runs did not independently validate every field.
* 1,024 resident boards across four images completed three fields each with 16 threads. This is a residency check.

## Initial throughput measurements

i9-12900K, Windows x86-64, Omega 0.1.0 dc282c62. All rows used 32 consoles and 16 threads, 60 seconds measured after warm-up, with other work on the machine. The island tape was applied to every console. The single-game runs started timing at field 2,850 of Super Mario World. The mix started after 420 fields and cycled through Super Mario World, Star Fox, F-Zero and Super Metroid. Only the first game has a reviewed input sequence for this tape. The tape ends at field 2,960. The time window includes neutral input after that point.

| Workload | Pixels | Total fields/s | Each | Relative to 60 Hz | p50 / p95 / p99 ms | Misses / steps | CPU | Peak working set |
|---|---|---:|---:|---:|---|---|---:|---:|
| Island | all | 1,895 | 59.23 | 0.987 | 15.10 / 27.60 / 37.85 | 1,233 / 3,554 | 38.32% | 62,943,232 B |
| Island | none | 3,273 | 102.27 | 1.704 | 7.05 / 24.20 / 38.55 | 635 / 6,137 | 33.12% | 62,472,192 B |
| Mix | all | 1,874 | 58.56 | 0.976 | 16.10 / 27.90 / 37.25 | 1,536 / 3,515 | 36.80% | 87,744,512 B |
| Mix | none | 672 | 20.99 | 0.350 | 36.70 / 116.55 / 161.95 | 1,254 / 1,261 | 9.64% | 87,711,744 B |

The last row experienced particularly heavy contention. These runs measure different numbers of fields. Use fixed work on a quiet host to isolate speedups. CPU is process CPU time divided by elapsed time and 24 logical processors, including warm-up. Working set includes shared images and the program. Divide by 32 for amortized bytes per slot. Percentiles report upper bounds of 50 microsecond bins. Misses count steps over 1/60 second. These measurements do not include desktop presentation.

## Verification scope

Omega 0.1.0 on Windows passed interpreted/native comparisons for 129 core checks, 28 lab checks, eight host checks and three desktop checks. The single-console CLI and player, boards package, fleet CLI, audit and wall were built separately. The existing DSP, DSP-1 and S-DD1 comparison applications use macOS-only reference bindings. A complete Windows workspace check therefore cannot certify those targets. Use the application build files above on Windows. Keep the SDK outside the source root for a whole-workspace check, since this Omega version rejects overlapping installed sources and package roots.
