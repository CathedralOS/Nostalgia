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
python apps/nes/jit/verify.py $runner $rom --omega $omega --pairs 3 --cpu 20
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
& $runner 2 480 500 0 1 tests/nes/fleet/run.pads $rom $omega $pack
```

Arguments are `TIER WARM FRAMES RENDER AUDIT INPUT IMAGE [OMEGA PACK_DIR]`.
Use 0 for burst, 1 for cached blocks, 2 for native compilation and 3 for
the reference dot scheduler. Both switches take 0 or 1. The final two
paths are only used by Tier 2. Supply a trusted compiler and a fresh,
absolute, private directory per invocation. The host creates source and
a build plan there with exclusive writes. Keep it to inspect generated
code. The Python verifier cleans up its own temporary directories.

Tier 2 profiles Tier 1 during warmup, freezes up to eight entries, emits
Omega and synchronously builds and loads one native library through the
[shared host](../../../host/tier2/small_pack.omg). No pack is persisted
for reuse. Missing candidates, build or load failure select Tier 1.
Check `native_ops` and `cached_ops` for the measured window. Divide
`ticks` and `compile_ticks` by `hz` for measured seconds and separate
source generation, build and load latency.

## Execution scope

[tiers.omg](../../../consoles/nes/core/tiers.omg) probes repeated and
backward PCs in settled NTSC visible intervals on simple cartridge
mappings. Silicon MOS caches up to eight instructions followed by a
direct jump or same-page branch back to the head. It supports immediate,
zero-page and stable zero-page X accumulator operations plus INX, DEX,
INY and DEY. Mixing indexed and unindexed RAM operands, changing the
index inside an indexed loop or crossing a bank boundary selects
ordinary stepping. Every positive lookup validates both the physical
PRG mapping and the bytes including any branch dummy read.

Tier 1 runs a decoded block until a branch exits or the current
visible interval ends. Tier 2 emits specialized code for each hot
loop using the shared host's 128-word state and memory calling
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
sprite status sample. Rendering still performs pixel output.

The compiler and library loader run in the app. Other boards can
reuse the MOS lifter by providing their own memory, timing and interrupt
guards. Other ISAs can reuse Silicon's bounded weighted profile,
source writer and pack build plan with the shared host loader.
No host handles or decoded instructions enter snapshots.

## Headless measurements

Windows x86–64, Core i9–12900K, logical CPU 20, Omega 0.1.0 dc282c62.
US images with [run.pads](../../../tests/nes/fleet/run.pads), 480 warmup
fields and 500 measured fields. Six timings per tier in orders 012210,
210012 and 012210. [Raw samples](benchmark.csv) include every timing
round and exclude the preceding audit. The burst control uses the same
executable, ROM loader, input and reporting with lifting disabled.

| Image | Burst fps | Tier 1 fps | Tier 2 fps | Tier 2 vs burst | Tier 2 vs Tier 1 |
| ––– | –––: | –––: | –––: | –––: | –––: |
| Contra | 230.5 | 372.5 | 413.2 | +79.3% | +10.9% |
| Super Mario Bros. 3 | 274.9 | 368.1 | 445.0 | +61.9% | +20.9% |

Rates divide measured fields by mean wall time after warmup and compilation.
Geometric mean throughput gains against burst were 47.1% for cached
execution and 70.3% for native execution. Native execution exceeded
cached execution by 15.8%. The target was 50% over burst. The host was
under variable load, so compare tiers within this set of runs.

| Image | Burst Mcycles | Tier 1 Mcycles | Tier 2 Mcycles | Tier 1 guest ops | Tier 2 guest ops |
| ––– | –––: | –––: | –––: | –––: | –––: |
| Contra | 3411 | 2540 | 1867 | 1,979,968 | 2,995,136 |
| Super Mario Bros. 3 | 3570 | 2657 | 2059 | 2,167,048 | 2,980,892 |

These are means of the measured–window CPU cycle estimates. Guest ops
count instructions retired by each accelerator, excluding normal stepping.
Windows process counts exclude the child compiler. Across both images
Tier 2 delivered 32.5% more work per measured CPU cycle than Tier 1.
Counting the full parent process including warmup, this fell to 12.8%.

### Compilation and short runs

| Image | Median compile | Compile range | Median process seconds for burst / Tier 1 / Tier 2 |
| ––– | –––: | –––: | –––: |
| Contra | 2.20 s | 1.29–36.33 s | 4.69 / 3.13 / 5.12 |
| Super Mario Bros. 3 | 1.59 s | 1.31–31.98 s | 4.09 / 2.97 / 4.16 |

Tier 1 finished these short runs fastest. Every native trial started
with a fresh directory and paid for compilation. No persistent library
cache was used. The two long compiler stalls are included in the CSV.

### What changed during tuning

A single pass per iteration with the same input tracked whole parent
process cycles, including warmup. These exploratory runs used an earlier
host adapter before the shared pack compiler landed.

| Tier 2 iteration | Contra Mcycles | Mario 3 Mcycles |
| ––– | –––: | –––: |
| Initial accumulator loops | 6052 | 6072 |
| Register and indexed coverage, stable load folding | 6040 | 6156 |
| Extend safe execution through sprite fetch | 5471 | 5867 |
| Omit unobserved headless tile data | 5047 | 5246 |
| Bound execution across visible lines using the shared compiler | 4685 | 4910 |
| Group OAM misses and remaining headless bursts | 4430 | 4749 |

Coverage alone had little effect on these polling loops. The main gain
came from running to a device deadline and reducing work between
observable events. Headless and rendered audits agreed with the reference
over 980 fields for both images. A missing compiler reproduced the Mario
3 headless digest using cached execution.
