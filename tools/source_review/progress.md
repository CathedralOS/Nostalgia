# Source review follow-ups

## First review

Use the [review commands and counting rules](README.md) with the scanner from
[Nostalgia #783](https://github.com/CathedralOS/Nostalgia/pull/783).
Run it from each clean checkout, with the output file outside the checkout.
Compare rows by path. The initial Nostalgia tree was `0b4321ef` with the tool
added. The first Silicon tree was `11852d9`. The second readings use
Nostalgia `07c5fd81` and Silicon `d0c331b`.

## Repository totals

| Metric | Nostalgia before | After | Silicon before | After |
| --- | ---: | ---: | ---: | ---: |
| Implementation files | 1,508 | 1,529 | 396 | 414 |
| Test files | 359 | 360 | 82 | 83 |
| Build plans | 196 | 196 | 40 | 41 |
| Implementation lines | 653,507 | 652,537 | 163,309 | 165,215 |
| Files with at least 800 lines | 268 | 265 | 48 | 49 |
| At least 1,000 | 172 | 168 | 36 | 36 |
| At least 1,500 | 39 | 36 | 23 | 21 |
| One-letter locals | 2,464 | 2,442 | 391 | 380 |
| One-letter parameters | 8,740 | 8,666 | 1,455 | 1,179 |
| One-letter import aliases | 15 | 18 | 7 | 0 |
| Repeated guard lines | 1,967 | 1,956 | 1,027 | 1,024 |
| Crowded directories | 65 | 65 | 17 | 17 |
| Crowded without a recognized entry | 26 | 8 | 4 | 0 |
| Missing local Markdown targets | 25 | 0 | 0 | 0 |

Both scans completed without errors. Files, tests and plans sum to the
tracked inventories of 2,085 and 538 Omega files. The Nostalgia boundary
scan covered 196 manifests and 1,672 path edges with zero violations.

These snapshots include concurrent changes, including the Dreamcast tile
accelerator moving to Silicon. Use the pull requests below to attribute
changes. Moving a function to its owner can add imports and documentation.
A smaller entry file measures how much code a reader first encounters.

## Where the code went

| Entry file | Lines before → after | What to open next |
| --- | ---: | --- |
| [Genesis routes](../../apps/genesis_probe/replays/routes.omg) | 3,791 → 33 | [Replay groups](https://github.com/CathedralOS/Nostalgia/pull/785) separate input, openings, gameplay and other route families. Largest module 747 lines. |
| [Multigrid pool](../../apps/multigrid/pool.omg) | 2,628 → 371 | [Workers](https://github.com/CathedralOS/Nostalgia/pull/788) own individual loops. The caller retains the pages through shutdown. |
| [N64 frame driver](../../consoles/n64/core/console.omg) | 2,060 → 2,034 | [Poll scheduling](../../consoles/n64/core/scheduling/polls.omg) accounts for the remaining grant. See [the edge test](https://github.com/CathedralOS/Nostalgia/pull/787). |
| [N64 GPU bridge](../../consoles/n64/core/gpu_bridge.omg) | 1,451 → 726 | [Drawn buffers](../../consoles/n64/core/gpu/drawn_buffers.omg) and [dirty uploads](../../consoles/n64/core/gpu/uploads.omg) own tracking and chunk bounds. |
| [GameCube workbench](../../apps/workbench/dol001/gc_emu.omg) | 2,908 → 904 | [Storage, disc reads, display and Tier 2](https://github.com/CathedralOS/Nostalgia/pull/790) share capacities across the DOL and RVL builds. |
| [ARM memory emission](https://github.com/CathedralOS/Silicon/pull/221) | 3,956 → 523 | Follow lift, lowering, operations and block emission under `processors/arm/tier2_memory/`. Largest module 936 lines. |
| [R3000A fast chain](https://github.com/CathedralOS/Silicon/pull/224) | 3,521 → 2,991 | `fast_chain/lift.omg` and `packed.omg` separate block construction from execution. |
| [x86 span emission](https://github.com/CathedralOS/Silicon/pull/222) | 1,572 → 1,462 | `span_decode.omg` checks the input and preserves bounds tied to the actual slice. |
| [x86 CPU](https://github.com/CathedralOS/Silicon/pull/220) | 5,831 → 5,523 | Follow `system/cpuid.omg` and `system/msr.omg` for identification and register behavior. The isolated PR measured 5,867 → 5,516. |

## Naming, bounds and navigation

[The MIPS chain emitter](https://github.com/CathedralOS/Silicon/pull/230)
had 266 one-letter parameters and 12 one-letter locals. Naming the pending
PCs, operation indices, output cursor and dispatch slots removed all 278
without changing public signatures or generated source literals.
The [x86 translation](https://github.com/CathedralOS/Silicon/pull/228)
and [Chi projection](https://github.com/CathedralOS/Silicon/pull/229)
passes name the decoder architecture at the call site.

For a fixed hardware limit, follow the [N64 upload domain](https://github.com/CathedralOS/Nostalgia/pull/789).
For a bound that depends on a particular buffer, see the
[Xbox IDE checks](https://github.com/CathedralOS/Nostalgia/pull/786).
A repeated precondition can be the proof that a helper accepts a specific
slice. Check the callers before generalizing it.

[Link repairs](https://github.com/CathedralOS/Nostalgia/pull/784),
[board and app guides](https://github.com/CathedralOS/Nostalgia/pull/792)
and [processor guides](https://github.com/CathedralOS/Silicon/pull/227)
make existing paths easier to find. The eight remaining directories
without a recognized starting file contain enclosure parts. Keep the
part names directly searchable while the catalogs remain flat.

## Behavior checks and limits

- **Genesis**. Both generator modes reproduced all 675 paths and 8,686,720 bytes. This covers replay inputs. It does not establish game compatibility.
- **N64**. The 55 core and seven board tests agreed on native and Psi, including cold boot, poll limits, framebuffer handling and savestate replay.
- **Multigrid**. Both Linux binaries built. WSL failed to start, so both versions ran through the same temporary Windows Omega harness with a software presenter. All five modes matched emulated framebuffer hashes over 12 frames each, with zero crashed cells. See [the inputs and hashes](https://github.com/CathedralOS/Nostalgia/pull/788).
- **GameCube and Wii**. Three workbench checks passed on both versions under native and Psi. Both Wasm builds succeeded. Browser playback remains unverified.
- **Processors**. Native and Psi agreed on the affected packages. The final MIPS run covered 49 tests, x86 translation 54 and Chi projection four. ARM's four generated benchmark modules matched byte for byte and the Tier 2 equivalence checks passed. Physics went from 28.8 to 26.1 ms and copy from 66.0 to 81.6 ms. Unchanged PowerPC cases also varied under load. Repeat on an idle host before drawing a performance conclusion.

## Second review of execution and diagnostics

The [same scanner](README.md) counted the five entry files and their new
implementation modules, excluding tests, plans and pre-existing siblings.
Baselines were Silicon `83e39f0` and Nostalgia `ed7261fa`. The final scans
used Silicon `9a16065` and Nostalgia `43c3fb65`.

| Entry point and change | Before | Driver after | Largest new file | Driver and new files | One-letter locals and parameters |
| --- | ---: | ---: | ---: | ---: | ---: |
| [x86 execution](https://github.com/CathedralOS/Silicon/pull/233) | 5,523 | 4,679 | 404 | 5,559 | 11 → 0 |
| [MIPS R3000A dispatch](https://github.com/CathedralOS/Silicon/pull/235) | 2,991 | 1,109 | 913 | 3,031 | 31 → 0 |
| [N64 soak](../n64_soak/README.md) [#796](https://github.com/CathedralOS/Nostalgia/pull/796) | 2,826 | 145 | 684 | 2,894 | 80 → 0 |
| [N64 ROM sweep](../rom_sweep/n64/README.md) [#797](https://github.com/CathedralOS/Nostalgia/pull/797) | 2,320 | 115 | 533 | 2,381 | 50 → 0 |
| [N64 hardware diagnostics](../n64_torture/README.md) [#798](https://github.com/CathedralOS/Nostalgia/pull/798) | 2,011 | 209 | 424 | 2,055 | 38 → 0 |
| **Total** | **15,671** | **6,257** | **913** | **15,920** | **210 → 0** |

Including the [Silicon naming pass](https://github.com/CathedralOS/Silicon/pull/236),
the footprint grew by 249 lines. The smaller drivers separate memory access,
execution and reporting. Repository-wide, files at or above 1,500 lines fell
from 36 to 33 in Nostalgia and 21 to 20 in Silicon. These totals include
other changes merged during the review.

### Verification and limits

- The final native and Psi runs agreed on x86 (435), x86 translation
  (55), MIPS (49), PS1 core (42) and the seven new N64 diagnostic tests.
  Both scans found zero missing links. The boundary check covered 196 manifests
  and 1,672 edges without violations.
- Six x86 assertion workloads repeated 6,000 times took 19.60 and 16.90 seconds
  before, 17.01 and 19.74 after. The MIPS retained-RAM workload checked 200,000
  runs per process, including a 600-cycle deadline and MMIO waits. Wall times
  rose from 0.90 and 1.24 seconds to 1.09 and 1.45. Process CPU readings fell
  from 0.58 and 0.55 seconds to 0.47 and 0.53. These temporary harnesses ran
  under variable load. Repeat on an idle host before attributing a speed change.
- Super Mario 64 (USA) matched byte for byte on 12- and 300-frame captures
  and soak strips, a one-ROM contact sheet, and frame 260 oracle inputs and
  metadata. The short soak repeats checkpoints and can report STAGNANT.
  The pixel capture, IS-Viewer dump and profile counters also agreed. The
  IS-Viewer run still lacked a completion marker. This retail image checks
  output parity only. Live Tier 2 loading and hardware test ROMs remain unverified.

## Third review of instruction fetch and oracle comparison

These counts cover each driver and the files extracted from it. They exclude
tests, plans and existing callers. The x86 count includes the public CPU
entry points used by the reset core.

| Change | Driver before | Driver after | Largest new file | Driver and new files | One-letter locals and parameters |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Silicon #238](https://github.com/CathedralOS/Silicon/pull/238) from `9a16065` to `6b9b75d` | 4,679 | 3,330 | 386 | 4,862 | 0 → 0 |
| [Nostalgia #801](https://github.com/CathedralOS/Nostalgia/pull/801) from `2ae85688` to `6d5f10fb` | 1,274 | 197 | 251 | 1,232 | 70 → 0 |

### x86 fetch and dispatch

Follow [fetch](https://github.com/CathedralOS/Silicon/blob/6b9b75d45c6c0f87a78c2518456909bed1f897de/processors/x86/instructions/fetch.omg)
from page translation through decode, then
[dispatch](https://github.com/CathedralOS/Silicon/blob/6b9b75d45c6c0f87a78c2518456909bed1f897de/processors/x86/instructions/dispatch.omg)
through scalar fallback and retirement checks. Native and Psi agreed on
435 CPU, 107 reset and 55 translation tests.

Ten fetch, breakpoint, compatibility and fault cases ran 2,400 times per
process. Eight alternating runs per build took 0.699–0.731 seconds before
and 0.701–0.880 after. The first four pairs slowed down. The repeat
overlapped the baseline. A separate eight-million-instruction ADD/JMP loop
took 0.242–0.288 seconds before and 0.220–0.277 after. It checked EAX, RIP,
retirements, fetch count and a single page walk. The temporary Omega
benchmarks give mixed timing evidence.

### N64 oracle

The [comparison guide](../n64_soak/README.md#comparing-one-frame) explains
packed pixel differences, RGB error and short files. All 55 core and five
soak tests agreed on native and Psi. Recapturing frame 260 of Super Mario 64
(USA) reproduced both binary files. A 300-frame profile 1 soak reproduced
the strip and coverage line.

An Omega fixture derived reference data from the saved metadata. Equal,
altered, truncated and missing references all preserved the logs and exit
codes. All three generated PPMs matched byte for byte. The altered fixture
changed two RDRAM bytes and one hidden byte. The first differing pixel was
at (7, 2). This checks comparison behavior only. Independent validation
against an Angrylion render remains open.

Both scans found zero missing links and errors. The boundary check passed
on 196 manifests and 1,673 edges.

## Fourth review of x86 execution windows

Follow the [window guide](https://github.com/CathedralOS/Silicon/blob/b31c233ede43aae21a498a8d4c8f7d89e645b53d/processors/x86/README.md#cached-execution-windows)
from the board entry point to the ordinary, quiet or speculative path.
The CPU driver still selects the path and owns the single-step fallback.
The cached path handles clock accounting, early exits and fault delivery.
The read path keeps speculative execution and rollback together.

| Silicon source | Before | After |
| --- | ---: | ---: |
| `processors/x86/cpu.omg` | 3,330 | 1,498 |
| Ten new window modules | 0 | 2,044 |
| Driver and new modules | 3,330 | 3,542 |

The starting revision was `6b9b75d`. The largest new module is 500 lines.
Across these files, `windows/ram.omg` and `register_loop.omg`, production
code grew by 217 lines.
The [plan length](https://github.com/CathedralOS/Silicon/blob/b31c233ede43aae21a498a8d4c8f7d89e645b53d/processors/x86/register_loop.omg)
domain now covers 27 guards and requirements. It counts one to eight
register operations. Empty caches and incomplete scans can still use zero.

Native and Psi agreed on 437 CPU, 107 reset, 56 translation, 22 execution
and 168 Xbox tests. The new candidate test covers lengths 0, 1, 8 and 9.
The oversized plan was refused without consuming clocks or retiring work.

A temporary native Omega harness repeated 20 assertion cases 400 times
per run. These covered partial REP faults, early yields, aliased stores,
register re-entry and decode eviction. The last comparison used `99b5818`
as the baseline. It already includes the indexed window split and an
intervening change to page and byte checks.
Three interleaved runs per version took 4.21–4.79 s before and 4.27–5.27 s after.
All assertions passed. Concurrent builds make the timing inconclusive.

Both source scans passed. The boundary check found no violations in
197 manifests and 1,686 edges.

## Fifth review of startup, benchmarking and image comparison

| Entry point | Lines before | Lines after | Largest extracted file | One-letter locals and parameters across affected modules |
| --- | ---: | ---: | ---: | ---: |
| [x86 reset](https://github.com/CathedralOS/Silicon/blob/1a6c32b66bae47fd4edbe2d1f744339606f5efd1/processors/x86-reset/README.md) | 2,664 | 955 | 434 | 21 → 0 |
| [PS1 Tier 2 benchmark](../../apps/bench/README.md#tracing-a-ps1-tier-2-run) | 2,178 | 523 | 534 | 67 → 0 |
| [N64 WebGPU audit](../n64_webgpu_audit/README.md) and metrics | 1,857 + 874 | 304 + 355 | 495 | 340 → 0 |

The refactors added 119 production lines in total, including the benchmark
worker call site. Eight enclosure guides now connect workbench callers to
the mesh builders and individual parts.

Across both repositories, files of at least 1,500 lines fell from 52 to 49,
one-letter locals and parameters from 12,386 to 11,963 and flagged directories
without a guide from eight to zero. These totals include concurrent work on
main between Nostalgia `c348d8e2` and `f446876a` and Silicon `a19fb96` and
`1a6c32b`, plus the guides. Both scans passed. The boundary check found
no violations in 197 manifests and 1,686 edges.

### Verification and limits

- Native and Psi agreed on 107 reset, 437 CPU, 22 execution and 168 Xbox
  cases. Three interleaved pairs of native runs each repeated 13 startup
  cases 350 times. All assertions passed.
- The benchmark plan registers no comparisons. The built-in PS1 workload
  matched at one and twelve frames before and after. Both fleets matched
  64 of 64 instances. No retail disc was used.
- The audit passed six native and Psi tests. On 17 generated image pairs,
  all 12 statistics and 768 panel bytes per pair matched the old implementation.
  The stock macOS launcher could not collect telemetry on Windows. With
  temporary Windows Brave settings, the before and after comparison PNGs
  matched byte for byte at frames 24 and 260 of Super Mario 64. Both runs
  used the WebGL2 reference. The first baseline attempt at frame 24 missed
  its screenshot and passed on retry.
