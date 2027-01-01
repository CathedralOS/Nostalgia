# First source review follow-up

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

## Next review targets

The [N64 soak tool](../n64_soak/soak.omg) and [ROM sweep](../rom_sweep/n64_sweep.omg)
are now the largest Nostalgia files at 2,826 and 2,320 lines. Trace a single
failure from launch through reporting before choosing a split.
The x86 CPU and R3000A fast chain still have large dispatch loops. Keep
the order of fault checks, register commits and cycle accounting visible.
Require comparable execution traces and timings for changes inside those loops.
