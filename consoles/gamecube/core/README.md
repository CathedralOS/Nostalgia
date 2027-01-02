# GameCube core

Start at [the console](../console.omg) for reset, stepping and dispatch.
The [DOL loader](dol_loader.omg) places executable sections in memory.
Follow [instruction fetch](fetch_window.omg) and the [memory map](memory_map.omg)
for CPU accesses. For device traffic see [Flipper registers](flipper_io.omg),
the [IPL font](ipl_font.omg) and [memory cards](memcard.omg).

## PowerPC execution cache

Start at [ppc_cache.omg](ppc_cache.omg) for cache lifetime, code-page
invalidation, the Tier 1 budget check and the Tier 2 slot table.

- [MEM1 mapping](ppc_cache/mapping.omg) checks supervisor BAT coverage and shadowing. An instruction mapping needs execute permission. Direct memory operations require read and write permission.
- [Tier 1](ppc_cache/tier1.omg) resolves the PC, looks up or lifts a block and charges completed operations against the budget. Cached and newly lifted blocks share the same compiled-page write guard.
- [Storage](ppc_cache/storage.omg) holds tags, blocks, page generations and counters outside console snapshots. Eviction keeps profiling data and rejected PCs. A full reset clears both.
- [Profiling](ppc_cache/profile.omg) ranks eligible entries for Tier 2 by operations, then hits, then slot. Return to the slot table to trace registration and stale-code rejection. The [Tier 2 host](tier2_host.omg) dispatches a valid entry.
