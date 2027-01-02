# `consoles/gamecube` — Nintendo GameCube (Gekko + Flipper) Console Package

Pure-Omega GameCube (`nostalgia_console_gamecube`) hardware core implementing the IBM Gekko PowerPC 750CXe CPU, live Tier 1 ALU + MEM1/FPU/Paired-Singles superblock cache, Hot-PC Profiler + live Tier 2 native superblock dispatch (`Tier 2 -> Tier 1 -> Tier 0`), ArtX/ATI Flipper Northbridge/GPU/MMIO subsystems, Macronix 16-bit DSP (LLE + HLE uCode mailbox), Memory Card EXI peripheral, BS2/`main.dol` disc loader, and full `SGCST001` binary savestate + `SGCDLT01` dirty-page CoW delta codec.

All core silicon machines outside `tests/` are total (`reaches none`, zero `crashes?`, zero `Unsafe`) and verified for bit-exact native/Psi agreement via `omega build --compare-tests consoles/gamecube/build.omg`.

## Retail compatibility checks

Follow the [CLI comparison](../../apps/cli/README.md#checking-gamecube-retail-input) with a local Melee USA revision 2 disc to exercise controller identification, large display lists and asynchronous DVD callbacks. A missing memory card is expected with the default direct boot.

For an interactive check, enter 1-P Mode, Regular Match, Classic. Use the main stick to place the cursor over a fighter, press A to select and press Start. Check for a visible stage and both fighters, a running match clock after Go, movement under input and a working pause screen. A moving HUD alone can hide a depth regression. In the Bowser vs. Mario test, projected triangles crossing the camera plane used to occlude the entire stage.

The [EXI IPL device](core/memcard.omg) serves an [original fallback font](core/ipl_font.omg) for games that read Western font data at ROM offset 0x1FCF00. The guest decompresses its Yay0 stream and expands the tiled sheet. Printable ASCII is available. Extended characters use a question mark and the Japanese font region remains unimplemented. A state saved during a font transfer uses IPL phase 5 and requires a reader that recognizes this phase.

Some retail loaders clear MEM1 with `dcbz` while executing from the same cache line. With HID0 instruction caching enabled, the [fetch window](core/fetch_window.omg) retains that line and its sequential neighbor for instruction fetches. Data reads see the cleared memory immediately. This two-line approximation ends on a fetch outside the window, cache disable, `icbi` or `isync`. Only snapshots taken while the window is active require a reader that supports SGCST flag 0x08.

## PowerPC execution cache

Start at [ppc_cache.omg](core/ppc_cache.omg) for cache lifetime, code-page
invalidation, the Tier 1 budget check and the Tier 2 slot table.

- [MEM1 mapping](core/ppc_cache/mapping.omg) checks supervisor BAT coverage and shadowing. An instruction mapping needs execute permission. Direct memory operations require read and write permission.
- [Tier 1](core/ppc_cache/tier1.omg) resolves the PC, looks up or lifts a block and charges completed operations against the budget. Cached and newly lifted blocks share the same compiled-page write guard.
- [Storage](core/ppc_cache/storage.omg) holds tags, blocks, page generations and counters outside console snapshots. Eviction keeps profiling data and rejected PCs. A full reset clears both.
- [Profiling](core/ppc_cache/profile.omg) ranks eligible entries for Tier 2 by operations, then hits, then slot. Return to the slot table to trace registration and stale-code rejection.

## Directory Layout & Entry Points

| Path | Role |
| --- | --- |
| [`console.omg`](console.omg) | Top-level `GameCubeConsole` facade: `create_gamecube`, `step_gamecube`, `step_gamecube_quantum_with_cache`, `step_gamecube_cycles_with_cache`, `step_gamecube_quantum_with_tier2`, `step_gamecube_cycles_with_tier2`, `poll_pending_disc_read`, `complete_external_disc_read`, and GX video flushes. |
| [`domains.omg`](domains.omg) | Refined GameCube hardware domains (`Mem1Offset`, `Mem1PageIndex`, `PpcCacheSlot`, `EfbX`, `EfbY`, `TevStageIndex`, `TexMapIndex`, `ExiChannel`, `SiChannel`, `DspRegIndex`, etc.). |
| [`ppc_cache.omg`](core/ppc_cache.omg) | Decoupled Tier 1 PowerPC 750 superblock cache (`PpcExecutionCache`) running both pure-ALU (`execute_ppc_superblock`) and MEM1 + FPU + Paired-Singles (`execute_ppc_mem_superblock`) loops, embedded `HotPcProfiler` (`extract_top_hot_superblocks`, `emit_hot_superblock_tier2_module`), and SMC-validated `PpcTier2Table` / `PpcTier2Slot` metadata table. |
| [`tier2_host.omg`](core/tier2_host.omg) | Pure `reaches none` Tier 2 native superblock dispatch bridge: exact `PpcTier2MemState` / `PpcTier2ExitReason` ABI matching `{silicon_ppc}/tiers/tier2_mem_emitter.omg`, `Tier2Dispatch<HostContext>` capability trait, event-horizon iteration budgeting, and guarded `try_execute_ppc_tier2` with SMC epoch validation and seamless fallback. |
| [`savestate.omg`](state/savestate.omg) | Full `SGCST001` binary savestate container (`save_gamecube_savestate`, `restore_gamecube_savestate`, `save_gamecube_console_only`, `restore_gamecube_console_only`) with FNV-1a integrity verification, atomic staged restore, `PpcExecutionCache` invalidation, and `SGCDLT01` dirty-page CoW delta snapshots (`capture_mem1_dirty_pages`, `restore_mem1_dirty_pages`). |
| [Save format](state/savestate.omg) | Field order, checksum and delta snapshots. [Stream primitives](state/savestate_codec.omg) handle RLE, typed slices and decode failures. |
| [Subsystem codecs](state/codec/) | [Faults and events](state/codec/system_state.omg), [Gekko](state/codec/gekko_state.omg), [Flipper I/O](state/codec/io_state.omg), [GX](state/codec/gx_state.omg) and [DSP](state/codec/dsp_state.omg). Keep each encoder and decoder together. |
| [`memory_map.omg`](core/memory_map.omg) | Gekko physical bus decoder (`MEM1`, `EFB`, Flipper MMIO, 16 KiB Locked L1 Data Cache wrap aliasing, IPL ROM) and Micro-TLB integration. |
| [`dol_loader.omg`](core/dol_loader.omg) | GameCube disc header (`0xC2339F3D`) parser, BS2 low-memory / `bi2.bin` / FST initializer, and `main.dol` section/BSS loader. |
| [`memcard.omg`](core/memcard.omg) | EXI Macronix Memory Card serial protocol state machine + IPL RTC/SRAM. |
| [`flipper_io.omg`](core/flipper_io.omg) | Aggregate `FlipperIo` board facade composing [`flipper/`](flipper/README.md). |
| [`flipper/`](flipper/README.md) | Flipper Northbridge I/O blocks: [`pi_mi.omg`](flipper/pi_mi.omg), [`vi_ai.omg`](flipper/vi_ai.omg), [`di.omg`](flipper/di.omg), [`si_exi.omg`](flipper/si_exi.omg). |
| [`gx/`](gx/README.md) | Flipper GX 3D subsystem facade ([`gx.omg`](gx/gx.omg), public [`rasterizer.omg`](gx/rasterizer.omg) contract) split into two rooms: [`gx/pipeline/`](gx/pipeline/README.md) (`xf.omg`, `xf_light.omg`, `rasterizer.omg`, `tev.omg`, `textures.omg`) and [`gx/memory/`](gx/memory/README.md) (`bp.omg`, `efb.omg`, `flush.omg`, `gather_pipe.omg`). |
| [`dsp/`](dsp/README.md) | Macronix 16-bit DSP: [`dsp.omg`](dsp/dsp.omg), [`lle.omg`](dsp/lle.omg), [`lle_exec.omg`](dsp/lle_exec.omg), [`ucode.omg`](dsp/ucode.omg). |
| [`hardware/`](hardware/README.md) | Physical `DOL-001` Fabrica hardware package (`nostalgia_console_gamecube_hardware`): Flipper `.fab` RTL circuits, 4-layer `DOL-CPU-01` + `DOL-CTRL-01` + `DOL-ODD-01` PCBs, sculptural enclosure + internals CAD, `DOL-002` multi-rail power/thermal model, and 1:1 PBR 3D sculpted CAD mesh (`dol_sculpt.omg`, `dol_mesh.omg`). |
| [`tests/`](tests/tests.omg) | Deterministic Psi + Native verification suites: [`tests/tests.omg`](tests/tests.omg) and [`tests/glitch_tests.omg`](tests/glitch_tests.omg). |
| [`build.omg`](build.omg) | Package build and test plan (`StarletGameCubeTests::run` and `StarletGameCubeGlitchTests::run`). |

## Verification

```powershell
omega build --compare-tests consoles/gamecube/build.omg
omega --check consoles/gamecube/hardware/build.omg
```
