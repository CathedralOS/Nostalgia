# SNES branch search

Use [main.omg](main.omg) to warm one headless console from a tape and [search.omg](search.omg) to score a batch of alternative inputs from that checkpoint. Each candidate holds one pad-one mask for a fixed number of fields, with pad two neutral. The score is the final unsigned byte at a WRAM offset. The earliest ticket wins ties.

## Run a trial

From the Nostalgia root, use Omega `05825ff962779` and the sibling Silicon checkout described in the [player guide](../../../docs/snes/README.md). The smoke test generates its own tiny cartridge. The gameplay examples require your own US Super Mario World image.

```powershell
omega build --offline --compare-tests --build-dir build/snes/search apps/snes/search/build.omg
$app = "build/snes/search/nostalgia_snes_search.exe"
python apps/snes/search/smoke.py $app
$rom = "Super Mario World (USA).zip"
& $app verify 64 26 8 2934 148 tests/snes/island.sgc $rom
& $app verify 4096 1 24 2934 148 tests/snes/island.sgc $rom
& $app compact 4096 1 24 2934 148 tests/snes/island.sgc $rom
& $app tier1 4096 1 24 2934 148 tests/snes/island.sgc $rom
python apps/snes/search/benchmark.py $app $rom --count 2048 > build/snes/short.csv
python apps/snes/search/benchmark.py $app $rom --count 64 --fields 26 > build/snes/long.csv
```

```text
nostalgia_snes_search full|compact|tier1|verify COUNT FIELDS THREADS WARMUP WRAM_OFFSET TAPE IMAGE
nostalgia_snes_search tier2|verify2 COUNT FIELDS THREADS WARMUP WRAM_OFFSET TAPE IMAGE OMEGA PACK_DIR [--pack-cache TRUSTED_DIR]
nostalgia_snes_search compare2 COUNT FIELDS THREADS WARMUP WRAM_OFFSET TAPE IMAGE OMEGA PACK_DIR ROUNDS [--pack-cache TRUSTED_DIR]
```

* `COUNT` selects 1–4096 distinct masks including opposing directions. Tickets 0 and 1 hold Y+Right and B+Y+Right, the controls from the [island experiment](../../../docs/snes/VERIFICATION.md#gameplay-input). Each subsequent pair differs only in B. The output reports the winning mask in decimal.
* `FIELDS` is 1–65535 per candidate. `THREADS` is 1–64 including the coordinator. `WRAM_OFFSET` is a decimal byte offset from 0 to 131071.
* `WARMUP` is the number of tape fields to consume before branching. Use `-` for neutral input. The prefix includes power markers and any audio clock selected on the first field. Zero warm-up starts at power-on without reading tape records. No candidate consumes the suffix.
* Exit 2 indicates invalid arguments or tape loading, 3 indicates execution, image, worker or verification failure, and 4 indicates page allocation failure. Exit 5 indicates a pack preparation, loading or shutdown error. Discard measurements on any nonzero exit.

## Share work before input

For large searches from a single checkpoint, try `--share-prefix`. Append it last on the raw executable after any compiler, pack and cache arguments. It works with compact, Tier 1, Tier 2 and their verification modes. The full interpreter reference always starts at the original checkpoint. To compare both paths in the same process, use the benchmark with `--reuse-pack`.

```powershell
python apps/snes/search/benchmark.py $app $rom --threads 24 --skip-full --reuse-pack --omega $omega --share-prefix --parallel-only --count 4096 --fields 1
python apps/snes/search/benchmark.py $app $rom --threads 24 --skip-full --reuse-pack --omega $omega --share-prefix --count 256 --fields 26
```

The [coordinator](prefix.omg) walks the first field with two connected neutral pads. While the strobe stays low, reads use bits already in the shift register. It excludes the step that raises either latch, changes the poll count or finishes the field. This also covers a short pulse that begins and ends within one step. A second walk reconstructs the state just before that step with the original polling history and remaining watchdog. The sound CPU catches up to that master clock and the PCM cursor stays at the previous field boundary. All workers restore this extra immutable checkpoint, apply their own buttons and finish the field. Subsequent fields run in full.

An already high latch, an immediate observation or a noncompact board leaves the original checkpoint in use. No mid-field state is written to disk. `prefix_cycles` counts shared master clocks per ticket. `prefix_ticks / hz` measures one-time host preparation separately. Include that cost once when estimating total batch time. Only the first field is shared, so longer branches amortize less work per field.

With both flags the CSV pairs each original `base-` mode with its shared counterpart and reverses all eight rows on alternate rounds. Both use the same pack and worker count. Without `--reuse-pack` each timed mode runs in its own process. `--profile` always measures the original compact workload.

## Where time goes

Add `--profile` to the Python benchmark or run `profile COUNT FIELDS 1 WARMUP WRAM_OFFSET TAPE IMAGE` directly. The [diagnostic runner](costs.omg) replays each ticket with compact restore, checks its state and PCM evidence against the full serial interpreter and reports raw host ticks at `hz`. The benchmark checks the ordered digest and prints microseconds per field. Separate throughput runs use the ordinary field loop without timers.

The mutually exclusive spans cover restore, CPU and bus work, DMA and HDMA, steps touching sound ports, multi-step polling, field completion and PCM hashing. A port step includes the instruction that caused the sync. Field completion includes sound catch-up and any field-end coprocessor sync. Headless execution skips picture output. PPU registers and beam events are charged to the step that runs them. Host preemption and a timer pair per step can skew these wall-clock proportions. The `steps` counter counts field-loop calls. `transfers` charges the full number of steps consumed by batched DMA, including each transferred byte. Use `port_cycles / sound_cycles` for the exact fraction of emulated sound cycles executed before field completion.

A 32 × 26 island sample spent 40% of measured time in port steps, 31% on other CPU work, 13% on transfers, 10% on polling and 6% finishing the field. About 86% of sound cycles ran at ports, also true of the 512 × 1 sample. For F-Zero at field 1490 the fraction was 92%. All samples agreed with the serial reference. These proportions describe the instrumented interpreter only.

### Sound replay

The [sound replay](../../../consoles/snes/lab/sound_replay.omg) samples each field up to the first sound port step or field completion. A single CPU store changes the pins only after synchronization. The profiler skips ambiguous multi-access stores, windows under 256 sound cycles, unaligned clocks and traces exceeding 4,096 flushes. It resumes an initial partial instruction before timing and stops at a whole instruction.

The recorder runs Silicon's SPC700 on the ordinary streaming bus. It records DSP flush lengths and CPU writes. The two timed runs execute the same window from identical memory. `apu` covers processor, timers, bus and DSP. `dsp` replays the flushes and writes alone. Both runs must match the recorder's clock, phase, frame count and entire PCM ring. `errors` fails the command on disagreement. `sampled / sound_cycles` measures coverage and `skipped` counts fields with no replay.

These timings are separate from the field breakdown. Neither auxiliary run contributes throughput fields. The remainder after DSP replay estimates CPU and bus work. Replay overhead and preemption affect the estimate. A stall can even push aggregate `dsp / apu` above one.

Use `dsp_median_permille` for the typical window. It gives every window with positive combined time one vote. `timed_windows` counts those votes. The raw ratio weights longer windows more heavily. `restore_median_us` measures a serial compact restore after a full reference ticket. It includes different cache effects from the worker probe. Both medians use the lower middle bucket, rounded down to whole units. Bucket 1001 means over 1000. An empty sample reports zero.

## What runs in parallel

The [shared branch queue](../../../host/threading/branch_queue.omg) assigns each worker a scratch console and each ticket a result slot. The caller retains all backing pages through thread join. The image, tape and checkpoint are shared read-only during a batch. Candidate execution has no heap allocation or per-field barrier. The coordinator reduces results in ticket order.

* `full` uses a complete [fleet checkpoint](../boards/branch.omg) per restore.
* `compact` uses [headless rollback](../../../consoles/snes/lab/rollback.omg) on ordinary, fixed-map boards. After one full seed it restores WRAM, installed SRAM, PPU, sound, timers, CPU, DMA, controllers, cursor and PCM digest. It skips disconnected pixel storage, unused SRAM and inactive cartridge devices. New mutable board fields must be reviewed here. Other cartridges use full restores and report `compact=0`.
* `tier1` uses the same rollback as `compact` with [guarded W65C816 blocks](../../../consoles/snes/core/bus/tier1.omg). Every [scratch console](../boards/instance.omg) has its own cache, initially cold and retained between tickets. The worker never changes ROM. DMA, interrupt dispatch, I/O, writable code, unsupported instructions and enhancement boards retain the interpreter. `tier1_ops` counts retired instructions and `tier1_misses` counts decoded block lookups that missed. Misses include unsupported entries. Neither metric participates in replay equality.
* `verify` first runs all tickets serially with full restores and the original bus decoder. It then checks every Tier 1 worker result against that reference, including score, master clock, polls, sample count, PCM digest and the [console state hash](../../../consoles/snes/state/savestate.omg). The hash covers selected registers and memory. It cannot establish complete coprocessor equivalence. Use the [lab tests](../../../consoles/snes/lab/tests.omg) for device-specific checks.
* `tier2` runs the same queue and checkpoint with a generated Omega library. `verify2` additionally compares every ticket with the full serial reference. Supply an absolute trusted compiler path and a fresh, private, existing absolute directory for `pack.omg`, `build.omg` and the native output. The scripts create a temporary directory for each batch.

## Generated Omega packs

The [coordinator](main.omg) profiles tickets 0 and 1 for up to eight fields each, restoring the root after each sample and flushing the profiling cache. Silicon selects up to 96 entries from those samples and resolves direct successors before compilation. The [host](../../../host/tier2/small_pack.omg) compiles a shared library and checks the export before launching workers. The library stays loaded through the last join. The [worker](tier2.omg) resolves its entry once per candidate. All guest registers, RAM, counters and Tier 1 caches stay worker-local.

For a direct-mapped cartridge, both tiers can read absolute and indexed table operands from the same immutable upper bank that supplies the instructions. The complete operand must fit, the data bank must match and each byte costs the current fetch price. An unhandled transfer goes back through the normal storage or bus path. Generated blocks borrow the worker’s current ROM view and never embed table values.

By default a fresh process builds a fresh pack. To reuse compiled code across processes, add `--pack-cache` to a benchmark command. For example, run this twice with a directory writable only by you.

```powershell
python apps/snes/search/benchmark.py $app $rom --omega $omega --pack-cache $privateCache --reuse-pack --skip-full --threads 24 --count 256 --fields 26
```

The benchmark scopes the directory to the OS, architecture and SHA-256 digests of the compiler and runner binaries. The raw executable expects an existing directory already scoped to those versions. Treat its contents as executable code. The [host cache](../../../host/tier2/pack_cache.omg) detects accidental corruption. It cannot authenticate a malicious writer. On damage it can publish a replacement beside the old file using up to two alternate names.

Each process still profiles the checkpoint and regenerates the dispatch table. Identical generated source and build plan can reuse a checked image. `pack_hit=1` identifies rows backed by that image. The verification process can prime the cache for later timed processes. With `--reuse-pack` all native rows in one comparison share one preparation.

Code outside the profiled set, refused data transfers and blocks too close to an event continue through Tier 1 and the interpreter. A checkpoint with no eligible blocks needs no compiler and reports zero slots. The benchmark rejects that case when measuring Tier 2. `tier2_calls` counts attempts including guard exits, and `tier2_ops` counts retired native instructions. `tier1_ops` excludes native instructions. `tier2_links` counts additional blocks that committed inside a native call. A target that fails its guard adds no link.

For matched comparisons, `--reuse-pack --skip-full --omega $omega` runs `compare2` after the separate verification passes. A worker count shares one warm-up and compilation across all timed rounds. Every round runs compact, Tier 1, single-block Tier 2 and chained Tier 2, reversing the order on alternate rounds. The single-block control uses the same compiled entries and limits each call to one block. Each measurement starts with a new team, the same checkpoint and cold Tier 1 caches. The two native rows repeat the one preparation cost for that process. Valid round counts are 1 through 65535. Omit `--reuse-pack` for fresh-process timings.

```powershell
$omega = (Get-Command omega).Source
python apps/snes/search/smoke.py $app --omega $omega
python apps/snes/search/benchmark.py $app $rom --omega $omega --threads 24 --skip-full --count 4096 --fields 1 --parallel-only
python apps/snes/search/benchmark.py $app $rom --omega $omega --threads 24 --skip-full --count 256 --fields 26
```

## Reading the benchmark

The [benchmark script](benchmark.py) verifies the batch, alternates measurement order and checks the winner, score range and ordered digest across restore modes and worker counts. `ticks / hz` measures the scored batch including dispatch, rollback, simulation, reduction and any verification hashing. It excludes warm-up, profiling, compilation, worker startup, the serial reference, a separate probe and shutdown. `compile_ticks / hz` measures source generation, cache lookup, any compilation and image loading separately. It excludes launcher hashing and profile sampling. Use `--skip-full` to compare compact and Tier 1 with identical rollback. Add `--parallel-only` to omit single-thread timings. Verification always runs before the timed trials. The common digest omits the verification-only state hash.

`probe_ticks` times a separate batch with the same ticket count, dispatch, restoration and score reads but no field execution or reduction. Its ratio to batch time estimates the scale of rollback overhead. A second control, `dispatch_ticks`, runs the same worker queue and score reads with restoration disabled. It follows the restore probe, so it can benefit from warm workers. Cache residency and scheduling can differ between epochs. Compare medians rather than treating their difference as exact copy time. The [fleet scene timer](../fleet/README.md) measures synchronous whole-fleet restores and has different semantics.

### Initial measurements

Windows x86-64 on a shared i9-12900K, default optimization, US Super Mario World, field 2934, WRAM offset 148. Each entry is the median of three runs. Background load varied during these trials.

| Fields per trial | Tickets | Threads | Full trials/s | Compact trials/s | Compact probe / batch |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2048 | 1 | 655 | 886 | 2.30% |
| 1 | 2048 | 8 | 3855 | 4112 | 2.59% |
| 26 | 64 | 1 | 36.0 | 29.1 | 0.15% |
| 26 | 64 | 8 | 252.7 | 239.1 | 1.06% |

The one-field score stayed at 41. The 26-field scores ranged from 33 to 97, with ticket 1 winning. All trials agreed with serial verification. Compact rollback reduced short-branch probe time. Longer trials showed no consistent throughput benefit.

In a separate scaling check, all 4096 one-field candidates agreed with serial replay at both 16 and 24 threads. The ordered digest was `1242888874546029349`. Three compact batches with 24 threads interleaved with 16-thread runs reached 14607, 14560 and 14371 candidates/s. The median probe/batch ratio was 3.47%. Each timed batch took about 0.28 seconds. These are burst measurements on a shared host. The one-field case checks throughput, while the longer window checks that the score responds to input.

A later set of three compact batches at 24 threads with 256 tickets and 26 fields each reached 7922–11711 fields/s, median 8605. The winning mask stayed 49408. Interleaved one-thread batches of 4096 single-field trials reached 416–748 fields/s, median 657. Repeat on a quiet host before attributing changes in throughput to an optimization.

### W65C816 Tier 1 comparison

US Super Mario World at field 2934, WRAM byte 148, Windows x86-64, Omega `05825ff962779`. These medians use three alternating trials per case on a shared i9-12900K. Both modes used the same executable, compact rollback, checkpoint, masks, headless video and audio. Each batch started with cold worker caches.

| Workload | Threads | Compact | Tier 1 | Tier 1 change | Tier 1 probe / batch | Target |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 4096 tickets × 1 field, candidates/s | 24 | 18,250 | 19,085 | +4.6% | 3.64% | 15,000 |
| 256 tickets × 26 fields, fields/s | 1 | 1,737 | 1,671 | −3.8% | 0.13% | 2,000 |
| 256 tickets × 26 fields, fields/s | 24 | 21,102 | 20,272 | −3.9% | 0.45% | 25,000 |

The short case cleared its target in all three Tier 1 trials, ranging from 17,690 to 19,338 candidates/s. Its score stayed at 41. The longer case produced scores of 33–97 with ticket 1 winning. The 24-thread Tier 1 runs ranged from 19,086 to 21,996 fields/s. Keep the interpreter available for gameplay searches. A short-branch win does not establish a sustained speedup.

Serial verification reported zero mismatches for both workloads. Their ordered digests were `1242888874546029349` and `778764332017868111`. The 24-thread verification passes retired 14,915,584 and 14,057,911 lifted instructions respectively. Counts can vary with cache replacement and worker scheduling. F-Zero also matched serial execution for 16 eight-field branches at field 1490. The Star Fox check at field 180 used full rollback and retired zero lifted instructions as expected for Super FX.

To repeat the two comparisons, use the executable and image from the example above.

```powershell
python apps/snes/search/benchmark.py $app $rom --threads 24 --skip-full --count 4096 --fields 1 --parallel-only
python apps/snes/search/benchmark.py $app $rom --threads 24 --skip-full --count 256 --fields 26
```

### Generated Omega comparison

The commands under [Generated Omega packs](#generated-omega-packs) use the same island checkpoint, image, compiler and ticket sets as the Tier 1 comparison. The table gives medians of three alternating runs per case on the shared Windows x86-64 host. Concurrent builds put the host under heavy load. Even compact rollback reached only 7,462 candidates/s here versus 18,250 in the earlier run. Use the controls from this table when comparing modes. The timing run used the stack-capable build before formatting and an explicit fallback check. The final build repeated both parity checks.

| Tickets × fields | Threads | Compact | Tier 1 | Tier 2 | Tier 2 vs Tier 1 | Tier 2 probe / batch | Pack preparation | Target |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4096 × 1, candidates/s | 24 | 7,462 | 7,319 | 6,887 | -5.9% | 3.93% | 1.67 s | 15,000 |
| 256 × 26, fields/s | 1 | 475 | 312 | 265 | -15.0% | 0.03% | 2.61 s | 2,000 |
| 256 × 26, fields/s | 24 | 5,880 | 7,930 | 7,484 | -5.6% | 0.19% | 2.68 s | 25,000 |

Tier 2 ranged from 6,238 to 7,541 candidates/s, 199 to 343 single-thread fields/s and 5,900 to 7,778 aggregate fields/s. The highest individual Tier 2 probe ratio was 4.36%. Building the library took longer than a timed 24-thread batch. The three throughput targets remain open. Keep Tier 2 opt-in while evaluating longer native runs and amortizing pack preparation over more candidates.

Both Tier 1 and Tier 2 matched all 4,352 serial results and the two ordered digests above. Each pack selected 32 entries. The one-field check retired 2,693,120 native instructions in 1,017,856 calls. The longer check retired 2,508,000 in 964,754 calls. That represents 18.06% and 17.84% of lifted instructions, respectively. These figures exclude interpreter work. F-Zero matched in 16 eight-field branches with 119,529 native instructions. All eight two-field Star Fox branches used full rollback and zero native instructions.

### Native chaining comparison

Repeat the island workloads with the same compiler and ROM as above. The current pack selects up to 96 entries. Earlier 32-entry results also used a narrower instruction set. Use the single-block column to isolate the effect of linking within the new pack.

```powershell
python apps/snes/search/benchmark.py $app $rom --omega $omega --threads 24 --skip-full --reuse-pack --count 4096 --fields 1 --parallel-only
python apps/snes/search/benchmark.py $app $rom --omega $omega --threads 24 --skip-full --reuse-pack --count 256 --fields 26
```

Three alternating rounds on Windows x86-64 with concurrent builds gave these medians. The host reported 100% CPU use before timing. The measurements used the initial two-pointer loader. The PR integrates the same calling convention with the shared host compiler and loader.

| Workload | Threads | Compact | Tier 1 | Single-block Tier 2 | Chained Tier 2 | Chained probe / batch | Pack preparation | Target |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4096 × 1, candidates/s | 24 | 6,290 | 6,571 | 5,764 | 6,445 | 1.36% | 12.61 s | 15,000 |
| 256 × 26, fields/s | 1 | 648 | 519 | 555 | 678 | 0.10% | 3.42 s | 2,000 |
| 256 × 26, fields/s | 24 | 10,896 | 10,579 | 9,748 | 7,596 | 0.33% | 4.88 s | 25,000 |

The chained trials ranged from 5,760 to 7,145 candidates/s, 483 to 688 single-thread fields/s and 7,473 to 11,694 aggregate fields/s. All three throughput targets remain open. Keep Tier 2 opt-in. The overlapping ranges and lower aggregate median warrant a quiet-host retest.

Chaining reduced calls by 36.61% for short branches and 34.03% over 26 fields. The two cases averaged 5.11 and 4.79 native instructions per call. Native code retired 31.21% and 31.16% of all lifted instructions. The 24-thread verification runs followed 526,336 and 471,475 native links. Both matched every serial candidate and the earlier digests. F-Zero matched all 16 branches with 9,204 links. Star Fox matched all eight branches with no native calls.

### ROM reads and persistent images

A diagnostic run counted 115,962 refused data reads across 64 island branches of 26 fields. Of these, 107,784 were same-bank indexed ROM reads. The new generated pack covered 16 blocks with table reads. The following three-round medians use the same commands and controls as the chaining comparison above. The host was still at 100% CPU utilization. The runs measured the new execution path before adding disk reuse.

| Workload | Threads | Compact | Tier 1 | Single-block Tier 2 | Chained Tier 2 | Chained probe / batch | Target |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4096 × 1, candidates/s | 24 | 4,799 | 4,308 | 6,609 | 4,965 | 1.44% | 15,000 |
| 256 × 26, fields/s | 1 | 393 | 397 | 654 | 711 | 0.14% | 2,000 |
| 256 × 26, fields/s | 24 | 8,479 | 8,635 | 8,699 | 8,644 | 0.23% | 25,000 |

Both verification modes matched every serial ticket and the earlier ordered digests. Chaining avoided 38% and 34% of native calls. Native blocks retired 28.26% and 28.36% of lifted instructions and averaged 5.32 and 4.83 instructions per call. Single-worker chained throughput ranged from 635 to 823 fields/s while compact ranged from 357 to 736. The ranges overlap and parallel medians are close. Keep Tier 2 opt-in. F-Zero matched 16 eight-field branches and Star Fox matched eight two-field branches on fallback.

With four workers and 64 × 26 island fields, the verification process prepared a new pack in 3.76 s. The comparison process reused it in 39.5 ms. Both chained passes retired 1,042,372 native instructions and reported digest `15686239271157402757`. This comparison measures startup separately from simulation throughput.

### Shared first-field work

On the same Windows x86-64 host with concurrent builds, the shared checkpoint saved 307,068 master clocks per Mario ticket. Three paired rounds with 24 workers gave these median one-field candidates per second. Each row compares the same engine from the original field boundary and from the shared branch point. The last column counts the one-time setup once per batch.

| Image and batch | Engine | Original | Shared | Speedup | Shared including setup |
| --- | --- | ---: | ---: | ---: | ---: |
| Mario, 4,096 | Compact | 4,897 | 17,418 | 3.56× | 17,176 |
| Mario, 4,096 | Tier 1 | 5,322 | 19,208 | 3.61× | 18,915 |
| Mario, 4,096 | Single-block Tier 2 | 5,243 | 17,347 | 3.31× | 17,107 |
| Mario, 4,096 | Chained Tier 2 | 5,023 | 15,573 | 3.10× | 15,380 |
| F-Zero, 2,048 | Compact | 4,519 | 25,565 | 5.66× | 23,746 |
| F-Zero, 2,048 | Tier 1 | 4,554 | 22,318 | 4.90× | 20,919 |
| F-Zero, 2,048 | Chained Tier 2 | 4,496 | 21,401 | 4.76× | 20,111 |

F-Zero used the US image, mute city fleet tape, warm-up 1490 and WRAM byte 148. It shared 307,222 clocks. Both verification modes matched all tickets for both images. The shared Mario Tier 1 probe was 8.00% of batch time. F-Zero's compact probe reached 48.81%. The probe includes worker dispatch, so interpret it as a separate cost estimate on this busy host. The fastest engine depends on the workload.

For 256 Mario branches of 26 fields each, the same three paired rounds produced these medians in fields/s. Both verification passes matched all 256 serial results and the original ordered digest.

| Engine | Original, 1 worker | Shared, 1 worker | Original, 24 workers | Shared, 24 workers |
| --- | ---: | ---: | ---: | ---: |
| Compact | 314 | 440 | 8,267 | 10,439 |
| Tier 1 | 515 | 389 | 9,732 | 9,550 |
| Single-block Tier 2 | 538 | 520 | 10,904 | 11,862 |
| Chained Tier 2 | 513 | 740 | 10,468 | 10,382 |

The shared segment covers roughly 3.3% of the emulated time in a 26-field branch. The ranges overlap and the host remained saturated. The one-field target of 15,000 candidates/s was met. The longer targets of 2,000 fields/s on one worker and 25,000 aggregate remain open. Keep sharing opt-in and measure representative checkpoint workloads before selecting an engine.

## Paired sound and rollback measurements

Tested on the shared Windows x64 host with Omega `05825ff962779` and Silicon [#154](https://github.com/CathedralOS/Silicon/pull/154). Use the island setup above, 24 threads, three rounds, `--skip-full --omega $omega --reuse-pack --pack-cache $cache --share-prefix --parallel-only`. Run 4,096 × 1 for branch rate and 256 × 26 for gameplay. Compare serial Tier 1 separately with the same warm-up, tape, offset and `--share-prefix`.

| Diagnostic | Windows | Sound clocks sampled | Median DSP / APU | Median serial restore |
| --- | ---: | ---: | ---: | ---: |
| Mario 32 × 26 | 832 | 85.9% | 60.7% | 45 µs |
| F-Zero 16 × 8 | 128 | 91.6% | 54.0% | 38 µs |

Every window agreed with the recorded clock and stereo ring. The DSP takes about half of sound time. Its share of the whole field is smaller. Batching complete voice groups and skipping zero mix contributions lowered process cycles in four of five alternating 96 × 26 Tier 1 pairs, with a median paired reduction of 2.45%. Windows process cycles include warm-up. Wall times were much noisier.

The compiler staged the 128 KiB WRAM assignment on the stack. Copying directly with the same byte-range primitive used for SRAM reduced median serial restore time from 56 and 64 µs to 45 and 40 µs in a control, change, change, control sequence on a 256 × 1 synthetic loop. The short-batch probe also includes worker scheduling. Dispatch-only medians were below 0.2% in shared modes, but the full probe was variable.

| Engine | 1-field original candidates/s | 1-field shared candidates/s | Shared probe / batch | 26-field shared fields/s |
| --- | ---: | ---: | ---: | ---: |
| Compact | 8,093 | 34,026 | 4.76% | 9,830 |
| Tier 1 | 8,533 | 32,534 | 4.44% | 8,735 |
| Single-block Tier 2 | 9,522 | 35,268 | 4.70% | 8,163 |
| Chained Tier 2 | 8,460 | 41,535 | 54.78% | 8,929 |

The shared Tier 1 serial control alternated three 256 × 26 batches per build against [#497](https://github.com/CathedralOS/Nostalgia/pull/497). Median throughput went from 335 to 412 fields/s. Median process cycles fell only 0.95% and the new wall rates ranged from 346 to 677 fields/s. Treat wall differences on this saturated host with caution. The 24-worker runs were separate, with other jobs active. All verification passes matched the serial interpreter and preserved the ordered digests.

The 15,000 one-field target and sub-10% median probe held together for compact, Tier 1 and single-block Tier 2. All engines spent about 0.11% on the probe in the longer workload. Chained Tier 2 retired 28.15% of lifted instructions there and avoided 33.47% of native calls, yet compact led. Retain opt-in selection. For 2,000 serial and 25,000 aggregate gameplay fields/s, focus on sustained processor, sound and DMA cost. Additional rollback tuning mostly helps very short branches.

## Sound timer polls and DMA windows

A temporary opcode counter on the [recording bus](../../../consoles/snes/lab/sound_replay.omg) found that about 30% of sampled Mario instructions belonged to one timer loop. [Silicon](https://github.com/CathedralOS/Silicon/pull/158) recognizes the stable register state. The [sound bus](../../../consoles/snes/core/audio/smp/README.md) limits each skip to whole pairs before the next observable event. In three alternating 96 × 26 Tier 1 pairs against [#502](https://github.com/CathedralOS/Nostalgia/pull/502), a decoder-only experiment saved a median 0.6% of process cycles. The retained implementation with timer polling saved 2.3%. It keeps the original load handlers.

[DMA batching](../../../consoles/snes/core/README.md) reduced field-loop calls from 3,710,650 to 2,468,591 in the 32 × 26 island profile while charging the same 1,375,012 transfer steps. The 16 × 8 Mute City profile went from 1,083,250 to 950,244 calls. All 960 sound windows agreed with the original bus recording.

The same three-round Mario matrix on the shared Windows host gave these medians for 24 workers with prefix sharing. Tier 1 and Tier 2 verification matched every reference ticket and both ordered digests.

| Engine | 4,096 × 1 candidates/s | Short probe / batch | 256 × 26 fields/s | Gameplay probe / batch |
| --- | ---: | ---: | ---: | ---: |
| Compact | 27,108 | 3.42% | 11,060 | 0.14% |
| Tier 1 | 31,258 | 10.24% | 12,844 | 0.15% |
| Single-block Tier 2 | 36,994 | 32.30% | 9,677 | 0.12% |
| Chained Tier 2 | 26,016 | 4.03% | 9,687 | 0.12% |

A separate control alternated #502 and this build using identical Tier 1 commands with prefix sharing, 256 tickets and 26 fields each. Windows `QueryProcessCycleTime` measures the entire process including warm-up. Throughput uses only the timed batch.

| Workers | Pairs | Previous fields/s | New fields/s | Change in median process cycles |
| --- | ---: | ---: | ---: | ---: |
| 1 | 3 | 620 | 643 | −6.4% |
| 24 | 8 | 11,037 | 11,184 | −5.9% |

The new build used fewer process cycles in all eight 24-worker pairs and ran faster in five. Wall rates ranged from 8,451 to 12,299 fields/s under contention. On F-Zero the median paired change in process cycles was +2.5% for 64 × 8 and −2.2% for 256 × 8 with the original tape setup and one Tier 1 worker. Treat that result as inconclusive. The 2,000 and 25,000 gameplay targets remain open. The 15,000 one-field target held across shared modes, but only compact and chained Tier 2 also cleared the 10% probe target in this sample.

## W65C816 storage accesses

Temporary CPU port counters on one island and one Mute City ticket found 28,675 of 32,912 and 25,304 of 27,478 writes went to WRAM. [Memory](../../../consoles/snes/core/bus/memory.omg) shares those offsets with Tier 1 and routes selected ROM reads through the cartridge address mapper. A separate Silicon opcode dispatch experiment changed median paired process cycles by −0.08% and was dropped.

Against [#509](https://github.com/CathedralOS/Nostalgia/pull/509), compact execution used 5.7% fewer process cycles on Mario (96 × 26) and 5.5% fewer on F-Zero (256 × 8). Each figure is the median of three alternating single-worker pair ratios without prefix sharing. The paired median change in timed batch duration was +28.4% and +0.04%, respectively. Windows process cycles include the run to the checkpoint. They cannot establish a speedup inside the timed search.

Tier 1 controls alternated the same 256 × 26 island command with prefix sharing on both builds. Rates and process cycles are medians per build.

| Workers | Pairs | #509 fields/s | New fields/s | Change in process cycles |
| --- | ---: | ---: | ---: | ---: |
| 1 | 3 | 228 | 197 | −3.5% |
| 24 | 4 | 7,513 | 7,481 | −3.4% |

All three serial batches ran slower. At 24 workers process cycles dropped in all four pairs. Throughput was essentially flat, with one win in four pairs. The shared host remained saturated. The separate three-round matrix below uses 24 workers with prefix sharing. The 2,000 serial and 25,000 aggregate gameplay targets remain open.

| Engine | 4,096 × 1 candidates/s | Short probe / batch | 256 × 26 fields/s | Gameplay probe / batch |
| --- | ---: | ---: | ---: | ---: |
| Compact | 23,081 | 43.66% | 7,016 | 0.08% |
| Tier 1 | 20,868 | 2.90% | 6,961 | 0.09% |
| Single-block Tier 2 | 20,566 | 38.59% | 6,803 | 0.08% |
| Chained Tier 2 | 22,560 | 41.95% | 6,787 | 0.09% |

Only Tier 1 cleared both 15,000 candidates/s and a median probe below 10%. The short probe varied from 2.65% to 26.32% even there. Both verification passes matched the serial reference on all 4,352 tickets. Mario and F-Zero profiles preserved the previous field-step counts and all 960 audio windows agreed.

## Bus scheduling across W65C816 instructions

A temporary counter on [the continuous field step](../../../consoles/snes/core/console.omg) saw a live CPU deadline on entry to 1,753,281 of 2,468,591 Mario dispatches (71%) and 664,638 of 950,244 F-Zero dispatches (70%). Both profiles kept the [#515](https://github.com/CathedralOS/Nostalgia/pull/515) step counts and all 960 audio windows matched. The timed builds omit the counters.

Three alternating pairs of single-worker compact searches without prefix sharing used 5.5% fewer process cycles for Mario (96 × 26) and 6.4% fewer for F-Zero (256 × 8). Median paired changes in timed duration were +4.6% and −12.3% respectively. Process cycles include warm-up. The timed batch excludes it.

The Tier 1 control alternated #515 and this build with prefix sharing, 256 island tickets and 26 fields each. Rates and changes in cycle counts compare medians per build.

| Workers | Pairs | #515 fields/s | New fields/s | Process cycles | Faster batches |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 3 | 476 | 492 | −3.6% | 1 of 3 |
| 24 | 4 | 7,105 | 7,234 | −3.0% | 3 of 4 |

The separate 24-worker matrix used three rounds with the same prefix. Interpreter and generated-pack verification matched the serial reference on all 4,352 tickets.

| Engine | 4,096 × 1 candidates/s | Short probe / batch | 256 × 26 fields/s | Gameplay probe / batch |
| --- | ---: | ---: | ---: | ---: |
| Compact | 35,172 | 4.55% | 7,207 | 0.09% |
| Tier 1 | 29,195 | 22.49% | 7,006 | 0.09% |
| Single-block Tier 2 | 28,635 | 22.98% | 6,331 | 0.08% |
| Chained Tier 2 | 33,726 | 26.92% | 6,547 | 0.09% |

Compact met the 15,000 one-field and sub-10% probe targets in every round. The other modes met the rate target but missed the median probe target. With the host still under load, wall-time differences alone give little reason to change engine selection. The 2,000 serial and 25,000 aggregate gameplay targets remain open.

## Sound bus and echo deadlines

The [sound bus](../../../consoles/snes/core/audio/smp/README.md) can deliver several unobserved DSP clocks together. [DSP phases 22–27](../../../consoles/snes/core/audio/dsp/README.md#catching-up-to-the-sound-cpu) now share one dispatch when all six clocks fit. A separate diagnostic replayed the recorded events through [#527](https://github.com/CathedralOS/Nostalgia/pull/527)'s single-clock DSP. All 832 Mario and 128 F-Zero windows matched on the tick, DSP phase, stereo frame count and entire PCM ring.

In three alternating pairs without prefix sharing, the median change in single-worker compact process cycles was −2.6% for Mario (96 × 26) and −3.0% for F-Zero (256 × 8). The median paired duration of the timed batch changed by +3.7% and −13.9% respectively. Windows process cycles include the warm-up to the checkpoint.

Tier 1 controls alternated the 256 × 26 island workload with prefix sharing. Rates and cycle changes compare medians per build. The serial control had a lower median rate despite winning two pairs. The baseline ranged from 170 to 237 fields/s under load.

| Workers | Pairs | #527 fields/s | New fields/s | Process cycles | Faster batches |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 3 | 221 | 201 | −3.0% | 2 of 3 |
| 24 | 4 | 7,673 | 6,949 | −3.0% | 2 of 4 |

Both controls used fewer cycles in every pair. Neither established a wall-time speedup. The separate 24-worker matrix used three rounds with prefix sharing. Both verification runs matched the serial reference for all 4,352 tickets.

| Engine | 4,096 × 1 candidates/s | Short probe / batch | 256 × 26 fields/s | Gameplay probe / batch |
| --- | ---: | ---: | ---: | ---: |
| Compact | 29,380 | 3.70% | 12,723 | 0.17% |
| Tier 1 | 29,103 | 3.84% | 11,801 | 0.14% |
| Single-block Tier 2 | 27,867 | 3.67% | 12,656 | 0.15% |
| Chained Tier 2 | 28,004 | 3.65% | 12,560 | 0.15% |

All four modes cleared 15,000 candidates/s and a median probe below 10%. One Tier 1 probe reached 62.06%. Throughput remained below 2,000 serial and 25,000 aggregate gameplay fields/s. Keep mode selection explicit while wall times vary this much.
