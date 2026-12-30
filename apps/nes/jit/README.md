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
zero-page and stable zero-page X operands. Mixed indexed and unindexed
RAM, unstable indexing or a bank boundary limit the decoded span.

Tier 1 runs a decoded block until a branch exits or the current
visible interval ends. Tier 2 emits specialized code for each hot
block using the shared host's 128-word state and memory calling
convention. A single LDA poll can collapse all taken iterations into
one load and flag update because the board guarantees stable RAM.
Compatible successors can share the same live zero-page cells and
registers for up to 31 direct transfers per invocation. The board validates
the immutable bank and destination bytes before supplying a destination
mask. The generated code debits both cycle and instruction budgets.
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
