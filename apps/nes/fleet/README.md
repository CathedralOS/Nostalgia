# Run multiple NES boards

Use Omega 0.1.0 and the sibling Silicon checkout described in the [migration guide](../../../docs/nes-snes.md). Run `omega build --offline --build-dir build/nes/fleet apps/nes/fleet/build.omg`. The binary is `build/nes/fleet/omega-program` with an `.exe` suffix on Windows.

Run from the repository root. Use raw iNES files or ZIP32 archives smaller than 256 MiB. A ZIP with multiple games needs an exact member name, for example `"library.zip#game.nes"`. Each path is opened and decoded once during population. Instances launched from the same argument share one immutable image.

```sh
build/nes/fleet/omega-program 4 120 1 first.nes second.nes
build/nes/fleet/omega-program 4 120 4 first.nes second.nes
build/nes/fleet/omega-program 32 900 16 --run 1 tests/nes/fleet/run.pads first.nes second.nes
build/nes/fleet/omega-program 32 60 16 --bench 420 tests/nes/fleet/run.pads first.nes second.nes
```

Arguments are the number of instances, the run length and the number of execution threads including the caller. Zero threads selects the SDK physical core count. The scheduler caps threads at the number of boards. A thread can process many boards. Paths repeat in order to populate the remaining slots.

* A plain run advances all consoles by the specified number of frames with neutral controllers.
* `--run QUANTUM INPUT` uses a fixed frame count. A quantum of 1 synchronizes every frame. Zero allows the entire interval up to the next input change. Each input line contains a positive decimal frame count and a hexadecimal controller mask with player one in the low byte. Bit zero is A, followed by B, Select, Start, Up, Down, Left and Right. Both ports release at EOF.
* `--bench WARMUP INPUT` interprets the run length as wall seconds after the specified warm-up frame count. The cursor continues through warm-up and measurement. The timer excludes loading, worker creation, final observation and teardown. Samples include dispatch, input changes and the barrier for every frame. Percentiles are upper bounds in 50 microsecond buckets. Stalls beyond 409.55 ms use the actual maximum as the upper bound. Misses count batches longer than 1/60 second. Divide metrics ending in `_milli` by 1,000. Real-time factor uses a 60 Hz budget.

Compare the ordered slot lines between runs with identical **frame counts**. The `--render COUNT` option immediately before the first cartridge keeps pixel output on for the first COUNT boards. Zero disconnects all displays. The underlying sprite counters, sprite zero hit and mapper bus still run. A connected gun or signal receiver always gets the full raster. Headless rows omit the picture field. With this option, use twice as many boards as cartridges to compare the rendered and headless paths side by side.

RAM and picture fingerprints are FNV-1a over CPU RAM and palette indices. They detect divergence in those bytes. They do not verify the entire machine, image correctness or active gameplay. A rejected image or jam fails the run with status 3 after other slots have advanced. A worker startup shortfall also fails the run. Invalid arguments and allocation failures return 2 and 4 respectively.

## Optional cartridge board database

Add `--boards PATH` after `--render` and `--reference` (when used) and before the first image. This uses the [same board records as the desktop](../../../docs/nes/README.md) without opening save files. For example, supply your own database and cartridge and run

~~~sh
build/nes/fleet/omega-program 2 980 1 --run 1 tests/nes/fleet/run.pads --render 1 --boards build/MesenDB.txt game.nes
~~~

The fleet reads a nonempty file of at most 2 MiB once, before workers start. Each eligible legacy iNES image gets one CRC lookup over its declared PRG and CHR bytes, excluding any trainer. Exact records can change mapper, mirroring, RAM, bus conflicts and expansion sound wiring for every slot sharing the image. A mismatched size rejects the image. A missing database returns exit 2. An unknown CRC or explicit NES 2.0 header keeps its own wiring. Database contents are trusted. The loader never changes the source file. Input still comes from the two-port tracks and timing remains the fleet default. This option does not attempt desktop dump repair or alternate payload layouts.

With the documented MesenDB revision, a legacy Death Race (U) image changed from mapper 11 to 144. It previously jammed at frame 15. The command above reached 980 frames and 753 polls, agreeing with the reference decoder on a separate mapper-144 header control. A Start-only control reached 792 polls with different memory and audio. The same database did not clear the early jams in Dr.Luigi, Somari or Stadium Events. These runs check wiring and repeatability only.

## Independent input and mixed scenes

Use a `.pads` path or `-` for neutral input in the INPUT position. To supply more than one track, replace INPUT with `--movies N` and exactly N scripts. Options such as `--render` follow the scripts. Provide at most one track and one image argument per board. A single script still broadcasts to every slot. The [input reader](../boards/inputs.omg) validates all files before opening the cartridge images. Scripts must be nonempty and shorter than 2,097,680 bytes.

```sh
build/nes/fleet/omega-program 8 26 1 --run 0 --movies 3 a.pads b.pads - --render 4 contra.nes mario3.nes
build/nes/fleet/omega-program 8 1 1 --scene 18 8 --movies 3 a.pads b.pads - --render 4 contra.nes mario3.nes
```

Images and tracks cycle independently. Slot i receives image `i % image_count` and track `i % N`. Each script has a separate two-port cursor. The [coordinator](../boards/workload.omg) chooses the shortest remaining input run across all tracks and caps it at the requested quantum when positive. It publishes changed controller values to the affected slots before releasing workers. A finished track releases both ports and ceases to constrain the batch.

In successful scene reports, `restores` counts whole-fleet rewinds during measurement. `restore_ticks` measures their combined wall time, including input resets. It excludes initial seeding and the restore after practice. Divide by `hz` for seconds or by `ticks` for the fraction of measured time spent rewinding. Latency and throughput include that time. A run that ends on the last field of a scene does not rewind again.

Use `--scene WARMUP SPAN INPUT` in place of `--bench WARMUP INPUT` to repeat an exact range of frames. Only the first board for each image and track pairing runs the intro. The [scene runner](../boards/scene.omg) saves each starting checkpoint and one cursor per script, then copies the checkpoints into the remaining boards before practice. The eight boards in the example use six checkpoints and report `warmup_boards=6`. Each destination keeps its own ROM backing and display policy. The rendered boards come first, so every visible slot has a rendered checkpoint. All boards execute a full practice pass and restore their checkpoints before timing begins. Restoring a checkpoint in the middle of a held button also restores the remaining duration and current controller mask. Every board executes its own CPU, video and sound hardware. The timed interval includes subsequent restores. The slot reports show the final movie position and the summary counts all measured steps. For a component breakdown use `--profile WARMUP` on one NTSC console and one thread, with a frame count in place of seconds. See [examples and caveats](PERFORMANCE.md).

### Replay regression checks

Run `omega build --offline --compare-tests --build-dir build/nes/boards apps/nes/boards/build.omg` for [boundary, checkpoint and malformed input tests](../boards/workload_tests.omg). To reproduce the examples, use the following input rows in order. Each cell represents a separate line.

| a.pads | b.pads |
| --- | --- |
| `5 0102` | `2 04` |
| `3 80` | `4 08` |
| `14 04` | `15 80` |
| `7 8008` | `2 08` |

On Windows x86-64 the two scripts and neutral input gave six distinct single-board observations across Contra (U) and Super Mario Bros 3 (U). With a single thread and a barrier after every frame, 32 rendered boards and 128 headless boards each matched their corresponding controls at frame 14. At frame 26, eight boards matched single-board controls at quanta 0 and 1 with one thread and quantum 3 with two threads. The repeated scene matched uninterrupted playback at the same final frame. Comparisons covered CPU position and cycles, polls, audio sample count, memory, status, PCM and available pictures. These short runs verify replay routing and do not establish sustained real-time capacity or gameplay.

## Differential audit

~~~sh
omega build --offline --build-dir build/nes/audit apps/nes/audit/build.omg
build/nes/audit/omega-program 120 12 path-to-library
~~~

The directory scan uses the existing iNES catalog. Each batch has up to 16 images. The first group has an owned cartridge. The next two groups share each image and use the optimized decoder. For every image compare a rendered reference, an optimized renderer and an optimized board with pixel output disconnected. The two rendered paths must also agree on the last picture. Logs include case names and slot measurements. Exit 3 indicates rejected or stopped games, 4 a harness or enumeration error and 5 differing observations. Repeat with more than 120 fields for a longer soak. Use the explicit tape commands for controller response.

Use `--reference` after the optional `--render COUNT` to force the original dot and video bus paths in a normal run. See [performance measurements](PERFORMANCE.md) for the measured limits, CPU costs and scaling checks.

## Replaying inputs

~~~sh
build/nes/audit/omega-program 910 --replay tests/nes/fleet/run.pads "Contra (U).nes"
build/nes/audit/omega-program 910 --replay tests/nes/fleet/start.pads "Contra (U).nes"
build/nes/audit/omega-program 1200 --replay tests/nes/fleet/run.pads "Super Mario Bros 3 (U).nes"
build/nes/audit/omega-program 1200 --replay tests/nes/fleet/run.pads "Castlevania 3 - Dracula's Curse (U).nes"
~~~

The replay audit exits successfully only when one serial reference run and a parallel pair with one screen disconnected finish the requested length and agree. Exit 5 means a mismatch. The reference and optimized displays must also agree on the final image. Run each control with the same image revision. Recorded fingerprints are decimal values for the final picture. They provide repeatable checks on input response and output changes.

| US image | Mapper | Frame | Polls | Run | Start only |
|---|---:|---:|---:|---:|---:|
| Contra | 2 | 910 | 893 | 18116887127015150184 | 15397451390979393734 |
| Super Mario Bros. 3 | 4 | 1200 | 1177 | 4005153395651591015 | 12193084922165099221 |
| Castlevania III | 5 | 1200 | 1192 | 13472206871258407875 | 9544028124533724960 |

Repeat the last two runs with [Start only](../../../tests/nes/fleet/start.pads). It keeps the two Start pulses and removes all running, firing and jumping. The pictures, memory and final PCM buffers differed for each pair. These results verify input response. They cannot establish that every game reached a playable scene or that a particular picture is correct.

Visual spot checks using the single-console engine confirmed that Contra shows the stage introduction at frame 610, then the jungle at 740, 820 and 860. The Super Mario Bros. 3 sample at 1200 is the map. Castlevania III is still at name entry at 1200 on the generic tape. The [castle workload](../../../tests/nes/fleet/castle.pads) confirms the name and reaches the first level by field 1100. The character advances past the first torch and reaches the staircase by 2250. For the competition cartridge, [event.pads](../../../tests/nes/fleet/event.pads) carries the exact two-port input runs of [event.gcm](../../../tests/nes/tapes/event.gcm), including Start on the second controller.

~~~sh
build/nes/audit/omega-program 2250 --replay tests/nes/fleet/castle.pads "Castlevania 3 - Dracula's Curse (U).nes"
build/nes/audit/omega-program 1800 --replay tests/nes/fleet/event.pads "Nintendo World Championships 1990 (U) [!].nes"
~~~

For rewind and editing regression coverage, build the existing host tests separately. Each path in the optional 24-line manifest is relative to the cartridge directory. All 24 local cases passed the 960-frame rewind, edit and restore checks. The local selection includes US images and lacks the original regional set, so this run does not cover the original PAL cases. Without it, replay still uses the original 24-case regional manifest. The host tests require OpenSSL 3 with the low-level digest APIs on Windows x86-64 (`libcrypto-3-x64.dll` on PATH) or Linux x86-64. Apple Silicon uses CommonCrypto. The fleet CLI has no OpenSSL dependency.

~~~sh
omega build --offline --build-dir build/checks tests/nes/build.omg
build/checks/omega-program test
build/checks/omega-program replay path-to-library tests/nes/fleet/rewind.txt
~~~

## Desktop grid

To limit CPU use on a shared host, put `--threads N` immediately after the three positional counts and before any mode or cartridge path. It caps emulation threads including the caller. Use a positive decimal value up to 4294967295. The viewer still limits parallelism to the physical core count and the number of resident consoles. Omit the flag to keep automatic sizing. The cap does not limit threads managed independently by SDL or the graphics driver.

Build the viewer separately. It requires SDL2 and an accelerated renderer. On Windows x86-64, put the 64-bit `SDL2.dll` on PATH or beside the wall executable. Apple Silicon uses Homebrew SDL2. The Linux grid links libSDL2-2.0.so.0 and requires glibc 2.34 or newer for the worker entry point. The command-line runner has no SDL dependency. The Linux x86-64 and Apple Silicon grids were cross-compiled only. Runtime tests used Windows x86-64.

```sh
omega build --offline --build-dir build/nes/wall apps/nes/wall/build.omg
build/nes/wall/omega-program 32 32 0 game-a.nes game-b.nes
build/nes/wall/omega-program 128 32 360 game-a.nes
build/nes/wall/omega-program 32 32 1 --threads 2 --offscreen 2 tests/nes/fleet/run.pads game-a.nes
build/nes/wall/omega-program 32 32 1 --threads 2 --offscreen-from 740 tests/nes/fleet/run.pads game-a.nes
```

To open the directory browser, replace the image arguments with `--library DIRECTORY`. Jump by initial letter, move with the arrows or page keys, mark a set with Space and press Enter. With an empty set, Enter runs the highlighted item. Click the bracket column to toggle a mark, double-click a name to launch or use Play. The set repeats in directory sort order. For a multi-game archive specify the exact member on the command line.

Run `build/nes/wall/omega-program 2 2 0 --check IMAGE` to exercise checkpoint distribution during a held input, input routing, focus, preview switching, checkpoint restore, fork replay, single and group steps, and reset. Supply just one cartridge so both slots can fork. The check feeds keyboard and mouse events into the same decoder as the window and verifies browser navigation, selection and the button latch. It does not exercise hardware gamepads or speaker output.

Use `--offscreen-from FRAME INPUT.pads IMAGE ...` to start a hidden benchmark during play. Supply a positive frame number. The viewer runs the shared tape through that frame once per image argument and copies the resulting states into the other boards. Each board keeps its own CPU and memory. One full presentation runs before timing, so the first measured frame is FRAME + 2. The tape continues forward, including any buttons held across the checkpoint and their eventual release. No rewinds occur during the measurement.

The report separates `warmup_board_frames` from `work`. The latter counts all board frames in the presentation loop, including the first untimed one. Compare final slot lines to an uninterrupted `--reference` fleet run at `from_frame + presented` with the same tape and image order. Only slots with active previews on the last presentation include a picture digest. The [example results](PERFORMANCE.md#starting-the-wall-at-a-checkpoint) show both a repeated and a mixed workload.

For a hidden accelerated window without speaker output, replace `--bench` with `--offscreen`. The same render loop runs, but the compositor may treat a hidden window differently. For a timed presentation run, pass `INSTANCES VISIBLE SECONDS --bench WARMUP INPUT.pads IMAGE ...`. A page change every 120 presentations exercises the transition between visible and headless execution. Escape cancels a measurement. Use the ordinary limit form below for interactive sessions.

The arguments are resident console count, initial preview count, presentation limit and cartridge paths. Use zero as the limit to keep the window open. The limit counts presentations, including while paused. Hidden consoles keep running. Each GPU texture receives the pixels generated by its own board. The window caption reports the focused console, its frame rate, total throughput, an inspected RAM byte and the audio source.

| Key | Action |
|---|---|
| F1 | Toggle the shortcut summary in the title bar |
| Tab, Page Up, Page Down | Change focus and page through previews |
| M | Toggle a single large preview |
| [ and ] | Reduce or increase previews down to zero or up to the whole group |
| Arrows, Z, X, Right Shift, Enter | Direction, A, B, Select, Start |
| Click / double-click | Focus a tile or toggle zoom |
| B | Switch between focused and broadcast input |
| K | Hold the current keyboard buttons on the focused slot. Press with all buttons released to clear |
| G | Transfer the first other attached SDL gamepad to the focused slot, swapping bindings if occupied |
| Space, P | Toggle global pause or hold the focused console |
| N, period | Advance the whole group or the selected console one frame, then pause it |
| R, F2 | Reset the selected console or the group |
| F5, F9 | Save or restore the focused slot |
| C | Fork into the next slot using the same image argument and focus the new branch. This replaces its state and checkpoint |
| A, U | Listen to the focused console or toggle mute |
| F | Toggle unpaced execution |
| Comma, slash | Move the CPU RAM address backward or forward |
| Esc | Close the viewer |

## Where the code lives

* [Board runner](../boards/runner.omg) owns session lifetime and measurements. [Instances](../boards/instance.omg) own mutable emulation state. [Workers](../boards/scheduler.omg) receive non-overlapping tickets and publish completion before the coordinator reads them.
* [Desktop](../wall/wall.omg) drives the grid. [Controls](../wall/controls.omg) update input, focus and visibility between frames. [Checkpoint operations](../boards/branch.omg) preserve emulation state separately from host controller and texture ownership.
* [Audit](../audit/audit.omg) checks cartridge compatibility and fails on replay differences. [Scene measurements](../boards/scene.omg) use the same checkpoint mechanics as desktop branches.

## Design and scheduling

The persistent pool and single compositor follow the approach studied in Starlet. Atlantis informed the choice to advance clocks only through intervals known to have no observable edge. Neither project is needed at build time or runtime. The automatic pool size uses the physical processor count, subject to the SDK worker limit and the board count. There is no hard affinity or performance-core pinning. A fast worker can claim another unstarted board in the same batch. In synchronized mode the slowest remaining board determines when a new set of inputs can be published.

The desktop keeps checkpoints outside the worker records. The CLI reserves no rewind ring. Debug fields that are part of the existing board layout remain in its address space. The OS supplies zeroed pages as they are touched. The CPU still observes every interrupt sample and the PPU still performs background and sprite fetches.

## Ownership and synchronization

The coordinator owns a typed page buffer and a separate image buffer. The latter lives until all threads have joined. Workers borrow the payload for a dispatch and pass it to the processor bus, mapper and PPU as a read-only slice. An empty slice selects the original onboard storage for single-console clients and the reference audit. Each fleet board still reserves that address space for layout compatibility. Fleet loading leaves those pages untouched. It publishes the address and length of the current slice before raising the atomic epoch. Resident workers and the caller claim individual indices using fetch-add. An index is exclusively owned for one batch. The caller waits for all worker acknowledgements before observing the buffer, changing inputs, or reclaiming memory. No worker keeps a pointer to a board between dispatches. The SDK handles topology discovery, waiting, waking and joining. The native thread adapters allow typed console storage to live across dispatches.

## Initial Windows measurements

These are pre-optimization headless measurements using Omega 0.1.0 dc282c62 on an i9-12900K with other jobs running. Both used 420 warm-up frames followed by 60 seconds of synchronized dispatch with [the same input sequence](../../../tests/nes/fleet/run.pads). Each board still renders every pixel and generates PCM. The sequence is an input stress workload and does not establish gameplay on every title.

| Workload | Threads | Frames each | FPS each | Total FPS | p50 / p95 / p99 ms | Misses | Peak working set |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 32 alternating Contra, Super Mario Bros. 3, Gradius and Kirby's Adventure, US images | 16 | 3,003 | 50.05 | 1,601 | 17.55 / 33.80 / 44.60 | 1,663 | 23,400,448 B |
| 128 Contra, US image | 20 | 933 | 15.54 | 1,990 | 59.50 / 104.70 / 136.80 | 933 | 48,422,912 B |

Process CPU usage including warm-up was 35.05% and 45.13% of the 24 logical processors respectively. Working set includes the executable and touched pages. Untouched memory reserved for cartridge and debug buffers is excluded by the OS.

## Local library checks

The library held 938 loose iNES files, one UNIF file and a collection ZIP containing another 938 NES entries plus non-cartridge files. The UNIF file, Super Mario Bros Malee 2, is outside the iNES loader. The collection entries were excluded from the loose-file count.

For each batch of up to 24 loose images, run `build/nes/fleet/omega-program 48 120 8 --render 24 first.nes second.nes ...`. Adjust the first count to twice the number of paths and the render count to the number of paths. Compare the two halves of the report after removing slot and picture fields. Keep failures in the denominator.

* 926 images were accepted, 922 finished 120 frames and 844 of those recorded at least one controller poll. All 922 produced samples. An advancing sample counter can include silence.
* 12 images were rejected. These included two mapper 163 images, a mapper 85 translation and modifications with other mapper numbers. The mapper field alone cannot distinguish an unsupported board configuration from malformed media.
* Four CPUs jammed before finishing. Death Race stopped at frame 15, Dr.Luigi at 3, Somari at 4 and Stadium Events at 6. Other slots in the same batches kept running.
* All 938 pairs matched on the recorded values, including failures. This covers frame count, PC, cycles, polls, sample count, load and jam status, mapper, CPU RAM, work RAM, nametables, OAM, palette, PPU status and final PCM buffer. This short run does not establish gameplay or rendering accuracy.

The separate three-path directory audit also covered all 938 loose images. The owned reference, shared renderer and shared headless boards yielded 922 completions, 12 rejections, four jams and zero mismatches. The rendered pair also compared the full final palette-index and emphasis planes.

## Studio movie checks

Only two supplied images had exact SHA-256 matches to the recording headers under [tests/nes/tapes](../../../tests/nes/tapes). The test runner accepts `movie IMAGE MOVIE [DIGEST]` and reuses Studio's identity check and full-run hash. The first command reproduced the established [competition replay digest](../../../tests/nes/tapes/checks.mk). The second produced a local baseline for the Power Pad run, with no independent oracle comparison.

~~~sh
build/checks/omega-program movie "Nintendo World Championships 1990 (U) [!].nes" tests/nes/tapes/event.gcm aaab9be36b2e815383bdf27561383ac55581d355aa6889d9d70358b698afe97e
build/checks/omega-program movie "Short Order - Eggsplode (U).nes" tests/nes/tapes/short.gcm d146d5f8fdc4f2fcc6ba6f1b4d6543d29a977925e722df1d0f0b6952c5aa1b9e
~~~

The Windows interpreted/native comparisons passed 102 core checks, one lab check and two host checks. Native host and controller checks also passed. The original Apple Silicon Studio workspace requires its pinned UI packages, including Scribe. They were unavailable in this Windows checkout. No independent processor or external emulator oracle was run here.

## Windows compiler observation

With Omega 0.1.0 dc282c62, `omega build --offline --compare-tests consoles/nes/core/build.omg` on the original 5ee1c18 tree rejected `test_mmc5_audio` at native instruction selection. This reproduces with only the Mmc5Tests group registered. Setting `OMEGA_COMPILER_CHECK_SITES=1` identifies integer_arithmetic.rs line 1294, operation 136. Spelling out the interrupt clear on a write with bit 7 low preserved all assertions and allowed the full 102-test core comparison to pass.
