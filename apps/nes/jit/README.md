# NES tiered runner

[main.omg](main.omg) runs one cartridge with the fleet input format. This
opt-in experiment leaves the default console, Studio and debugger paths
unchanged. Use a development Omega SDK with native shared library support.
Run from the Nostalgia root with Silicon checked out alongside it.

```powershell
$omega = (Get-Command omega -CommandType Application).Source
& $omega build --offline --compare-tests --build-dir build/nes-jit/product apps/nes/jit/build.omg
$runner = (Resolve-Path build/nes-jit/product/nostalgia_nes_jit.exe).Path
python apps/nes/jit/verify.py $runner --omega $omega --warm 10 --frames 30 --render 1
$cache = Join-Path $env:LOCALAPPDATA 'Nostalgia/nes-packs'
python apps/nes/jit/verify.py $runner $rom --omega $omega --pairs 2 --cpu 20 --cache $cache
python apps/nes/jit/cache_test.py $runner --omega $omega
```

Set `$rom` to a local iNES file. Omitting it runs an in-memory test
program written to a temporary NROM image. [verify.py](verify.py)
compares the endpoint report and a rolling digest over each field's
snapshot hash, pixel and emphasis buffers and PCM buffer. It requires
both accelerated paths to retire work. Use `--render 1` to check rendered
output. Timing rounds disable per-field auditing and still compare
endpoints. On Windows, `--cpu 20` pins to logical CPU 20 and prints
whole-process cycles. It also samples the Windows process cycle counter
when the runner prints `measuring`, after warmup and compilation.
The difference through process exit includes final reporting and cleanup.
The marker is read asynchronously, so use sufficiently long runs.
Choose a valid logical CPU for the host.

## Direct invocation

```powershell
$pack = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
& $runner 2 480 500 0 1 tests/nes/fleet/run.pads $rom $omega $pack $cache
```

Arguments are `TIER WARM FRAMES RENDER AUDIT INPUT IMAGE [OMEGA PACK_DIR [CACHE_DIR]]`.
Use 0 for burst, 1 for cached blocks, 2 for native compilation and 3 for
the reference dot scheduler. Both switches take 0 or 1. Only Tier 2 uses
the optional paths. Supply a trusted compiler and a fresh, absolute,
private pack directory per invocation. The host uses exclusive writes.
Keep this directory to inspect generated code.

A cold Tier 2 launch profiles Tier 1 during warmup, freezes up to
eight entries and emits Omega. The [shared host](../../../host/tier2/README.md)
stores both the profile and the compiled library in the private cache.
On a profile hit, Silicon re-decodes each entry from the cartridge and
Tier 2 can run from the first field. Requested warmup fields still run
and consume input normally. Pass zero warmup to the direct runner to
start timing immediately with an existing profile. For a different
workload on the same image, use a fresh directory to train a new profile.
**Anyone who can write the cache can run code as you.**
Omit the last argument to compile on each launch. The verifier defaults
to a temporary cache shared by its own subprocesses. Use `--cache` to
retain it between runs. Each timed Tier 2 process must restore both records.
[cache_test.py](cache_test.py) checks cold loads, hits, damaged and
truncated files, code changes, zero warmup and live compiled links.

Missing candidates or a failed build or load select Tier 1.
Check `native_ops` and `cached_ops` for the measured window. Divide
`ticks` by `hz` for measured seconds. The separate `compile_ticks`
(`build` in the verifier) covers profile lookup, source generation,
cache lookup, compilation on a miss and library loading. A successful
restore reports `cache_hit=1`. The independent `profile_hit` flag
records successful profile reconstruction. A profile hit can still
need compilation after a compiler or emitter change.

## Execution scope

[tiers.omg](../../../consoles/nes/core/tiers.omg) probes likely control
transfers during settled NTSC visible intervals on simple mappings.
Silicon MOS decodes up to eight body instructions, with an optional
absolute jump or same-page conditional branch. A straight-line prefix
needs at least three instructions. Non-looping blocks run once. Each
positive lookup checks the physical PRG mapping and code bytes,
including the branch dummy read. The lifter accepts accumulator and
register operations, transfers, flag changes and selected immediate,
zero-page and stable zero-page X operands. It also handles CPX and CPY
with immediate or zero-page operands. Absolute LDA and STA can use
plain, X and Y addressing within the board's 2 KiB of internal RAM.
These accesses must stay above the zero page and fit for every index.
Indexed loads require a page-aligned base. Mixed indexed and unindexed
zero-page operands, a changing zero-page index or a bank boundary
limit the decoded span.

Tier 1 runs a decoded block until a branch exits or the current
visible interval ends. Tier 2 emits specialized code for each hot
block using the shared host's 128-word state and memory calling
convention. A single LDA poll can collapse all taken iterations into
one load and flag update because the board guarantees stable RAM.
Generated code can follow up to 31 direct transfers per invocation.
Identical layouts share live zero-page cells. Other transfers commit
stores before reading the next layout from the borrowed zero page. The board prepares
destination masks once per frame while borrowing the immutable image.
A PC filter skips impossible native lookups. Every positive entry
still checks the current bank and instruction bytes. The generated code debits both cycle and instruction budgets.
The `links` counter excludes ordinary loop repetitions.

A board interval can span up to 64 visible scanlines. [Video
scheduling](../../../consoles/nes/core/video/idle.omg) bounds the window
by the end of the field and the earliest possible mapper interrupt.
The CPU budget also stops before a frame IRQ or sample fetch.
The board commits actual cycles, registers, RAM and bus latches and
advances the APU and video to the same emulated time.

Both accelerated modes omit intermediate headless tile data when
sprite-zero collision is impossible and two later complete tiles
replace every shift-register bit before observation. They retain the
OAM comparisons, scroll changes, mapper address edges and final
sprite status sample. Complete hidden lines can advance directly to
sprite evaluation and prefetch. On long intervals the scheduler records
which rows could contain sprites. It can omit an empty row if the next
complete line replaces all fetch latches. IRQ timing and scroll still
advance. Ordinary RAM and ROM cycles share this deadline and batch
audio clocks up to the next possible IRQ or sample request. Settled
vertical blank stops at each line boundary. Rendering still performs
pixel output.

The compiler and library loader run in the app. Other boards can
reuse the MOS lifter by providing their own memory, timing and interrupt
guards. Other ISAs can reuse Silicon's bounded weighted profile,
source writer and pack build plan with the shared host loader.
No host handles or decoded instructions enter snapshots.

## Headless measurements

Windows x86-64, Core i9-12900K, logical CPU 20, Omega development
compiler from the 05825ff962779 build. US images with
[run.pads](../../../tests/nes/fleet/run.pads), 480 warmup fields and
500 measured fields. The burst control uses the same executable,
ROM loader, input and reporting with lifting disabled. The host was
under variable CPU contention throughout.

### Mapped reads, sprite lists and silent audio clocks

Tier 2 reached **6.50x burst by measured CPU cycles** and **1.16x
Tier 1**. The 7x cycle goal remains open. Wall time gave 7.03x
burst on this contended host. Including startup and warmup gave
6.81x burst by parent process cycles. The ratios use the mean per
game followed by the geometric mean across games.

| Image | Burst Mcycles | Tier 1 Mcycles | Tier 2 Mcycles | vs burst | vs Tier 1 | Tier 2 fps |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Contra | 3136.9 | 531.2 | 452.3 | 6.94x | 1.17x | 2460.3 |
| Super Mario Bros. 3 | 3328.2 | 625.2 | 545.6 | 6.10x | 1.15x | 2164.9 |

[All 124 timing samples](mapped-benchmark.csv) include each paired
trial and the final six measurements per tier and game. Use
`--pairs 3` and a fresh cache to reproduce the `full` rows for
`final8`. Tier 2 ranged from 444 to 466 Mcycles on Contra and
532 to 554 on Mario. A separate alternating Tier 2 comparison
against `final7` went from 505 to 438 Mcycles on Contra and
632 to 562 on Mario. Compare candidates within each pair because
CPU load varied between rounds.

Counters in a separate instrumented run of the previous build
recorded over 265,000 DMC deadlines on each game. Of the ordinary
CPU steps after a window miss, RTS accounted for 60,137 on Contra
and 24,228 on Mario. The new [read map](../../../consoles/nes/core/tiers.omg)
checks the final RTS read and the provisional read of indexed loads.
The [APU](../../../consoles/nes/core/audio/apu.omg) batches silent
reader clocks and muted pulses and emits all intervening PCM samples.
The [PPU](../../../consoles/nes/core/video/idle.omg) indexes OAM only
while the CPU cannot change it. On hidden lines it retains attributes,
sprite-zero checks, overflow evaluation and mapper edges.

| Trial | Change relative to the paired control |
| --- | --- |
| reader8 | Batch silent DMC bit clocks |
| noise8 | Group samples between noise shifts |
| mapped8 | Allow mapped data reads and stack operations in Silicon MOS |
| rows8 | Build per-line sprite lists. This alone regressed on Contra |
| middle8 | Use those lists to skip fetches overwritten by the next full line |
| direct8 | Shorten dispatch for accumulator loads and zero-page stores |
| pulse8 | Advance muted pulse timers across reloads |
| muted8, dac8, edge8 | Discarded noise batching, DAC lookup and sample dispatch trials |
| final8 | Compare the retained changes against final7 |

Using the sampling method below, Mario spent 30.0% of 1,085 mapped
samples in the PPU, 21.3% in MOS and console, and 19.4% in audio.
For Contra those shares were 25.8%, 21.0% and 27.0% of 623 mapped
samples. Native operation and link counts stayed unchanged.

### Interpreter windows and PPU deadlines

Tier 2 reached **5.68x burst by measured CPU cycles** and **1.15x
Tier 1** across the two games. Both cleared 5x individually. Each
ratio uses the mean cycle counts for one image, followed by a
geometric mean across images. Wall time gave 5.95x burst on the
contended host. Counting the entire process including setup and
warmup gave 4.89x burst by CPU cycles.

| Image | Burst Mcycles | Tier 1 Mcycles | Tier 2 Mcycles | vs burst | vs Tier 1 | Tier 2 fps |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Contra | 3165.5 | 602.5 | 519.0 | 6.10x | 1.16x | 2107.5 |
| Super Mario Bros. 3 | 3313.7 | 707.6 | 625.9 | 5.29x | 1.13x | 1514.1 |

[All 148 timing samples](window-benchmark.csv) include intermediate
trials. Use `--pairs 3` with the verifier command above to repeat the
final comparison. The table uses the `full` rows for `final7`, six
runs per tier per game. Tier 2 ranged from 513 to 538 Mcycles on
Contra and 619 to 640 Mcycles on Mario. The separate `final7` paired
round compares the previous Tier 2 build (`final6`) with this one.
It went from 692 to 516 Mcycles on Contra and 834 to 618 on Mario.

Temporary counters recorded 1,249,834 ordinary CPU steps on Mario
and 1,168,045 on Contra in the old Tier 2 timing window. Mario alone
made 46,848 cartridge RAM reads during deferred intervals. Those reads
forced the PPU to finish partial rows. The board can now keep ordinary
cartridge RAM accesses inside an interval while checking protection
and open bus on each access. In a separate instrumented run with
the new interpreter windows and before that RAM change, ordinary
CPU steps fell to 379,776 on Mario and 353,710 on Contra. These
counters were removed before timing.

The same symbol sampling method as below gave the following shares
of mapped samples. The MOS interpreter now includes window execution.
The samples locate hot code and do not measure elapsed cycles.

| Build and game | Mapped samples | PPU | Audio | MOS and console | Bus and clocking | Blocks | Other |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before / Contra | 672 | 24.7% | 23.8% | 17.9% | 22.5% | 10.1% | 1.0% |
| After / Contra | 745 | 23.2% | 27.1% | 19.3% | 14.5% | 14.9% | 0.9% |
| Before / Mario | 891 | 32.8% | 18.4% | 12.3% | 23.9% | 9.0% | 3.6% |
| After / Mario | 1516 | 27.2% | 23.6% | 19.1% | 15.1% | 11.8% | 3.2% |

Each paired trial alternated control, candidate, candidate and control.
Compare within one round because the available CPU time varied.
`tail7` allowed the PPU to complete prefetch and boundary dots.
`linear7`, `run7` and `call7` added plain instructions, sequential
execution and direct transfers. `window7` consolidated those paths in
[Silicon #161](https://github.com/CathedralOS/Silicon/pull/161).
`wram7` cut Mario from 776 to 653 Mcycles by avoiding cartridge RAM
flushes. `quiet7` cut Contra from 646 to 529 Mcycles by grouping
blank dots across lines. The final build also supports board-owned
ROM and commits the sprite status sample at blank synchronization.
Experiments with whole-row sprite selection (`rows7`), multi-tile
shifts (`span7`) and additional bank-relative reads (`bank7`) produced
mixed or small gains and were dropped.

### CPU cycles and fallback costs

[Raw timings](cycle-benchmark.csv) include all forward/reverse samples.
The final run used three pairs per game. Each ratio divides mean burst
or Tier 1 cost by mean Tier 2 cost for the same 500 fields. The summary
uses the geometric mean of the two games. Mcycles count host process
cycles from the measurement marker through exit, including reporting.
They exclude compilation and warmup. Variable contention and marker
latency make small differences unreliable.

Tier 2 reached **4.22x burst by CPU cycles** and **1.10x Tier 1**.
Wall time gave 4.30x burst and 1.02x Tier 1. Super Mario Bros. 3 fell
just short of 4x on its own by cycles. On Contra, Tier 2 used fewer
cycles than Tier 1 but took more wall time. Including warmup and
setup, whole-process CPU cycles gave 3.73x burst across the two games.

The final paired Tier 2 comparison against the prior build (`native5`)
reduced Contra from 877 to 663 Mcycles and Mario from 1,024 to 811.
The table below uses only the separate six-run comparison within
the final binary (`full` rows for `final6`).

| Image | Burst Mcycles | Tier 1 Mcycles | Tier 2 Mcycles | vs burst | vs Tier 1 | Burst fps | Tier 1 fps | Tier 2 fps |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Contra | 3039.3 | 751.3 | 680.5 | 4.47x | 1.10x | 344.0 | 1521.5 | 1469.9 |
| Super Mario Bros. 3 | 3291.4 | 910.5 | 825.0 | 3.99x | 1.10x | 303.5 | 1215.8 | 1315.8 |

A Windows script sampled the main thread's instruction pointer in warmed
Tier 2 runs using the same images, input and CPU affinity. The sampling
interval varied from 45 to 100 microseconds between probes. The table
groups addresses by Omega symbol file. Interpreter includes MOS CPU
and NES instruction execution. Blocks includes both tier dispatch and
the Silicon cache and lifter. Addresses outside the symbol map are excluded.
These are sample counts, so compare shares within each run. Inlining
can charge work to the caller. The sampler pauses the runner and its
times are excluded from every throughput comparison.

| Build and image | PPU | Audio | Interpreter | Bus and clocking | Blocks | Other | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before / Contra | 329 | 403 | 240 | 349 | 251 | 9 | 1581 |
| Before / Super Mario Bros. 3 | 946 | 564 | 421 | 617 | 254 | 28 | 2830 |
| After / Contra | 166 | 160 | 120 | 151 | 68 | 7 | 672 |
| After / Super Mario Bros. 3 | 292 | 164 | 110 | 213 | 80 | 32 | 891 |

The early bus and clocking costs led to stable interrupt sampling
(`pins6`, `steady6`) and a shorter deferred read path (`read6`).
`sample6`, `noise6` and `audio6` moved sample boundaries inside the
noise window and reduced mixer work. `edges6`, `bg6` and `last6` reduced
mapper observations and repeated fetch decoding. `dma6` grouped
uncontested RAM sprite transfers in vertical blank. `reject6` used
[Silicon #160](https://github.com/CathedralOS/Silicon/pull/160) to remember
rejected block starts. `packet6` reused the dispatch buffer.

Each paired round ran the control, candidate, candidate and control
after a separate candidate audit. Compare within a round because host
load changed during the session. The sprite shift (`tile6`), VBlank
block probe (`vbl6`), muted noise (`muted6`), extra read guard
(`inline6`) and direct pattern fetch (`direct6`) experiments did not
show consistent gains and are excluded from the final build.

### Native blocks and chaining

[Raw samples](native-benchmark.csv) cover paired changes and full
verifier runs. The final build used two forward/reverse pairs per
image, with 480 warmup fields and 500 timed fields. Rates divide
500 by mean measured seconds. The 4x goal concerns this window.
The final geometric mean was **3.93x burst** and **1.11x Tier 1**
by wall time. Work per measured CPU cycle was 3.61x burst and
1.09x Tier 1.

| Image | Burst fps | Tier 1 fps | Tier 2 fps | Tier 2 / burst | Tier 2 / Tier 1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Contra | 267.2 | 1021.5 | 1065.8 | 3.99x | 1.04x |
| Super Mario Bros. 3 | 277.9 | 912.2 | 1077.1 | 3.88x | 1.18x |

| Image | Burst Mcycles | Tier 1 Mcycles | Tier 2 Mcycles | Burst / Tier 2 cycles | Tier 1 / Tier 2 cycles | Native ops | Links |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Contra | 3429 | 982 | 896 | 3.83x | 1.10x | 3,458,271 | 35,523 |
| Super Mario Bros. 3 | 3553 | 1124 | 1044 | 3.40x | 1.08x | 3,421,173 | 1,492 |

Contra's hottest block at $C057 jumps to itself, so its repetitions
do not increment the link counter. The fallthrough from $AECC to
$AED0 reads different zero-page cells ($07 and $05). The old layout
guard rejected that transfer. Borrowing zero-page RAM allowed 12,585
transfers per sample. Absolute RAM coverage raised this to 35,523.
Mario's $FD7F loop writes sprite data with Y indexing. Its pack
retired 3,140,930 native instructions before the RAM extension and
3,421,173 after it. All addresses here describe the measured US images.

#### Run history

Each row gives geometric means across the two images. The same
control and accelerated executables ran in alternating 012210 and
210012 orders. Tier 2 sometimes lost to Tier 1 by wall time under
contention. The cycle measurements were more consistent.

| Variant | Change | Samples per tier and image | Wall vs burst | Wall vs Tier 1 | Per cycle vs burst | Per cycle vs Tier 1 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| mask5 | RAM operations and prepared link masks | 6 | 3.88x | 1.15x | 3.67x | 1.09x |
| index5 | CPX and CPY | 6 | 3.43x | 0.97x | 3.67x | 1.09x |
| split5 | Separate link emission | 8 | 3.94x | 1.05x | 3.65x | 1.08x |
| native5 | Shared bus latch and frozen source mask | 4 | 3.93x | 1.11x | 3.61x | 1.09x |

All 48 timed native launches in full runs restored both caches.
Hit preparation ranged from 14.3 to 6210.9 ms under varying
host load. Including process launch, preparation and warmup, the
final warm native runs were 3.44x burst for Contra and
3.16x for Mario. Both games passed separate headless
and rendered reference comparisons over 980 fields.

In the CSV, rounds other than `full` compare two Tier 2 builds in
forward and reverse order. `sched4` is the previous scheduler.
`links5` adds transfers across cell layouts, `ram5` adds absolute
accesses, and `blank5` tried vertical blank execution. The blank
experiment showed little change and was dropped. `mask5` compares
against `ram5`. The last pair compares `index5` against `mask5`.

### Earlier scheduling results

The [scheduling samples](scheduling-benchmark.csv) include a fresh
baseline and the final run on the same machine. Each full run starts
with empty caches. After auditing each tier against the reference,
the verifier checks the endpoint and both Tier 2 cache hits on every
timed launch. The final run used `--pairs 4` for eight samples per
tier and image, alternating 012210 and 210012. Rates divide 500 by
mean measured seconds after warmup. All 16 timed Tier 2 launches
restored the profile and compiled library.

| Image | Burst fps | Tier 1 fps | Tier 2 fps | Tier 2 / burst | Tier 2 / Tier 1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Contra | 325.8 | 1315.5 | 1178.5 | 3.62x | 0.90x |
| Super Mario Bros. 3 | 303.7 | 868.7 | 902.5 | 2.97x | 1.04x |

The geometric mean was 3.28x burst. Mario narrowly missed 3x on
wall time. Tier 2 ranged from 0.39 to 0.77 seconds for Mario and
0.29 to 0.59 seconds for Contra. Contra was faster on Tier 1 by
wall time. Use the cycle estimates below alongside those timings.
Including process launch, preparation and warmup, warm Tier 2
averaged 3.32x burst for Contra and 2.81x for Mario.

| Image | Burst Mcycles | Tier 1 Mcycles | Tier 2 Mcycles | Burst / Tier 2 cycles | Compiled links per sample |
| --- | ---: | ---: | ---: | ---: | ---: |
| Contra | 3348 | 933 | 887 | 3.77x | 0 |
| Super Mario Bros. 3 | 3600 | 1172 | 1099 | 3.28x | 1494 |

The geometric mean for work per CPU cycle was 3.52x burst. Both tiers
benefit from scheduling. The native pack saved about 5% of Tier 1
cycles on Contra and 6% on Mario. Contra had no compatible direct
successors in the selected pack. Both images also passed separate
980-field rendered comparisons.

In the CSV, `round=full` identifies full verifier runs. The initial
`start4` used one pair, `low4` used two and `sched4` used four. Other
rounds compare two Tier 2 builds in forward and reverse order using
the same warm cache. Compare within each round given the changing
host load. The small paired runs measure direction only.

| Round | Change from paired control | Contra Mcycles before / after | Mario Mcycles before / after |
| --- | --- | ---: | ---: |
| event4 | Consume the first excluded APU clock immediately | 941 / 892 | 1292 / 1269 |
| tail4 | Allow CPU bursts to resume during late fetches | 934 / 900 | 1226 / 1136 |
| collect4 | Experimental sprite evaluator, omitted from subsequent builds | 935 / 947 | 1269 / 1219 |
| prefetch4 | Group complete background prefetch tiles | 944 / 935 | 1194 / 1182 |
| low4 | Bound MMC3 edges using the background table | 957 / 930 | 1228 / 1180 |
| voices4 | Advance noise separately between APU events | 958 / 887 | 1179 / 1109 |

The final `sched4` build retains the normal mixer check on every
active noise clock, even when the register output bit stays the same.
The remaining CPU, PPU and APU changes apply to the NES board.
The Silicon profile format, link guards and host pack ABI are unchanged.

### Earlier profile and chaining results

[Raw samples](chain-benchmark.csv) include four final timings per tier
in orders 012210 and 210012. Each audit populated an empty cache.
All eight timed Tier 2 launches hit both caches. Rates divide 500 by
mean measured seconds after preparation and warmup.

| Image | Burst fps | Tier 1 fps | Tier 2 fps | Tier 2 / burst | Tier 2 / Tier 1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Contra | 324.1 | 986.7 | 1106.8 | 3.41x | 1.12x |
| Super Mario Bros. 3 | 298.7 | 811.2 | 810.7 | 2.71x | 1.00x |

The geometric mean was 3.04x burst and 1.06x Tier 1. Mario missed the
3x wall target. Its Tier 1 and Tier 2 wall times were effectively tied.
The larger scheduling windows help both tiers. Mario took 1,494 compiled
links per sample and Contra had no compatible links in the frozen pack.
The synthetic link program in [cache_test.py](cache_test.py) exercises
forwarding through a shared zero-page cell.

| Image | Burst Mcycles | Tier 1 Mcycles | Tier 2 Mcycles | Tier 2 / burst work per cycle |
| --- | ---: | ---: | ---: | ---: |
| Contra | 3388 | 1057 | 990 | 3.42x |
| Super Mario Bros. 3 | 3527 | 1382 | 1315 | 2.68x |

Measured CPU cycle estimates gave 3.03x burst and 1.06x Tier 1 by
geometric mean. The process cycle counter excludes the child compiler.
The small sample and changing load limit precision.

### Startup and short runs

| Image | Cold preparation (one audit) | Median hit preparation | Mean process seconds for burst / Tier 1 / Tier 2 |
| --- | ---: | ---: | ---: |
| Contra | 639 ms | 28 ms | 3.19 / 1.14 / 1.06 |
| Super Mario Bros. 3 | 1466 ms | 64 ms | 3.60 / 1.39 / 1.52 |

Including launch, preparation and 480 warmup fields, warm Tier 2
averaged 2.67x burst and 0.99x Tier 1 by geometric mean. The measured
window and warmup both execute guest work. Restoring the profile allows
the runner to use native code during warmup and avoid training again.

### Incremental results

The first two variants used SDK dc282c62 and one forward/reverse pair.
From the third variant onward the runner used the newer compiler and
two pairs. Compare variants within each SDK. The table shows mean
parent process cycles for Tier 2, including warmup. A blank column
in the CSV means a metric was unavailable in that runner.

| CSV variant | Change | Contra Mcycles | Mario 3 Mcycles |
| --- | --- | ---: | ---: |
| baseline3 | Loop and one-shot packs with compiler compatibility fix | 3818 | 4104 |
| profile3 | Profile restore and compiled links | 3063 | 3355 |
| dev3 | Longer interrupt-bounded windows across CPU and PPU work | 2348 | 2874 |
| empty3 | Group unoccupied lines during long hidden spans | 2221 | 2797 |
| audio3 | Share sound deadlines with ordinary RAM and PRG cycles | 2026 | 2665 |

The [original loop samples](benchmark.csv) and [first compiled cache
samples](cache-benchmark.csv) document earlier implementations.
