# NES tiered runner

[main.omg](main.omg) runs one cartridge with the fleet input format. This
opt-in experiment leaves the default console, Studio and debugger paths
unchanged. Use a development Omega SDK with native shared library support.
Run from the Nostalgia root with Silicon checked out alongside it.

```powershell
$omega = (Get-Command omega -CommandType Application).Source
& $omega build --offline --compare-tests --build-dir build/nes-jit/product apps/nes/jit/build.omg
$runner = (Resolve-Path build/nes-jit/product/omega-program.exe).Path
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

Tier 2 profiles Tier 1 during warmup, freezes up to eight entries, then
emits Omega. The [shared host](../../../host/tier2/README.md) can reuse
a compiled library across processes when given the same private cache
directory. **Anyone who can write the cache can run code as you.**
Omit the last argument to compile on each launch. The verifier defaults
to a temporary cache shared by its own subprocesses. Use `--cache` to
retain it between runs. Each timed Tier 2 process must hit the cache.
[cache_test.py](cache_test.py) checks cold loads, hits, damaged and
truncated files and a source change under an unchanged ROM path.

Missing candidates or a failed build or load select Tier 1.
Check `native_ops` and `cached_ops` for the measured window. Divide
`ticks` by `hz` for measured seconds. The separate `compile_ticks`
(`build` in the verifier) covers preparation, including source generation,
cache lookup, compilation on a miss and library loading. A successful
restore reports `cache_hit=1`.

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
A compiled entry can span up to eight visible scanlines. [Video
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
sprite evaluation and prefetch. Ordinary instructions in the tiered
driver can defer video through sprite fetch and settled vertical blank
within a scanline. Rendering still performs pixel output.

The compiler and library loader run in the app. Other boards can
reuse the MOS lifter by providing their own memory, timing and interrupt
guards. Other ISAs can reuse Silicon's bounded weighted profile,
source writer and pack build plan with the shared host loader.
No host handles or decoded instructions enter snapshots.

## Headless measurements

Windows x86-64, Core i9-12900K, logical CPU 20, Omega 0.1.0 dc282c62.
US images with [run.pads](../../../tests/nes/fleet/run.pads), 480 warmup
fields and 500 measured fields. The burst control uses the same executable,
ROM loader, input and reporting with lifting disabled. Each game passed
the headless and rendered reference checks over 980 fields.

[Raw samples](cache-benchmark.csv) include four timings per tier in
orders 012210 and 210012 per variant. The audit before timing each image
populated a fresh cache. Every timed native process reused its pack.
The table uses the final `edges` variant. Rates divide measured fields
by mean wall time after warmup and pack preparation.

| Image | Burst fps | Tier 1 fps | Tier 2 fps | Tier 2 / burst | Tier 2 / Tier 1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Contra | 281.9 | 533.4 | 678.4 | 2.41x | 1.27x |
| Super Mario Bros. 3 | 336.2 | 518.3 | 633.8 | 1.88x | 1.22x |

The geometric mean was 2.13x burst and 1.25x Tier 1. Mario fell short
of 2x wall throughput. Host load varied throughout. Compare tiers within
a run and treat small differences with caution. The [previous loop-only
benchmark](benchmark.csv) used a fresh build on every native launch.

| Image | Burst Mcycles | Tier 1 Mcycles | Tier 2 Mcycles | Tier 2 / burst work per cycle |
| --- | ---: | ---: | ---: | ---: |
| Contra | 3389 | 2136 | 1552 | 2.18x |
| Super Mario Bros. 3 | 3563 | 2278 | 1738 | 2.05x |

These are mean measured-window CPU cycle estimates. Windows parent
process counts exclude the child compiler. The `shared` rows capture
the preceding run before tightening the MMC3 interrupt deadline.
With the tighter bound Mario retired 3,037,538 native guest instructions
instead of 3,001,728 and averaged 1,738 Mcycles versus 1,802. Contra
uses mapper 2 and retired 3,225,061 native instructions in both runs.

### Startup and short runs

| Image | Cold preparation (one audit) | Median hit preparation | Mean process seconds for burst / Tier 1 / Tier 2 |
| --- | ---: | ---: | ---: |
| Contra | 1.754 s | 13.6 ms | 3.67 / 2.08 / 2.07 |
| Super Mario Bros. 3 | 1.459 s | 19.3 ms | 3.20 / 2.05 / 2.03 |

The hit avoids compilation. The 480 fields of profiling still run in
each process. Counting the full launch through exit, warm-cache Tier 2
averaged 1.67x burst and 1.01x Tier 1 by geometric mean. Reusing a pack
does little for the steady-state rate once native code is loaded.
