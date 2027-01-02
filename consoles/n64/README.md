# `consoles/n64` — Nintendo 64 (`NUS-001` / `NUS-CPU-04`)

Pure-Omega, hardware-faithful, statically crash-free (`reaches none`, zero `Unsafe`) Nintendo 64 emulation core, deterministic savestate & physical device-event TAS layer, and Fabrica physical hardware model (`NUS-CPU-04` 4-layer mainboard + `NUS-01A-01` cartridge PCB + `.fab` circuits + `NUS-001` shell).

## Frame scheduling

Start at [run_n64_until_frame](core/console.omg) for the public entry points
and [board.omg](core/board.omg) for console state and results.
The [standard runner](core/scheduling/frame.omg), [Tier 2 runner](core/scheduling/tier2.omg)
and [Chi fallback](core/scheduling/fallback.omg) share [device synchronization](core/scheduling/devices.omg).
Single stepping runs the RSP directly. Batched execution preserves deferred
GPU ticks and checks faults, RSP wakeups, GPU flushes and read watches.
Only a continuing batch can [repeat a stable PI or VI poll](core/scheduling/polls.omg).
The completed step counts against the grant before any poll repeats.

The standard frame runner keeps one Silicon `MaskedPollPath` on the
stack while it owns both CPU caches. A PI status loop can reuse its
block layout between batches when the PC, instruction-cache generation
and lift count still match. Each batch checks PI timing and reads a
fresh sample. The path expires on return, including a read watch or
early exit, and adds nothing to snapshots.

Both Tier 2 entry points in [console.omg](core/console.omg) use
[`run_tier2_frame`](core/scheduling/tier2.omg). [Pack dispatch](core/tier2_host.omg) differs between
the host callback and the build-selected provider. On a miss, the same
remaining grant goes to Tier 1, then to a single bus step if necessary.
Each batch runs at most 256 instructions before synchronizing the devices
and checking for a frame, Transfer Pak request, GPU flush or read watch.

## VR4300 Chi execution

Start at the [core console](core/console.omg). The host invokes the
provider between preparation and commit. Choose the path by its state buffer.

- For a byte buffer, follow `console_try_stage_chi_frame` and
  `console_commit_chi_frame` into the [frame hook](core/chi_frame_hook.omg).
  Check `console_step_fallback_for_chi` when a slot declines a step.
- For a multi-block cluster, follow `console_load_chi_cluster`,
  `console_prepare_chi_cluster_call` and `console_commit_chi_cluster_call`
  into the [cluster hook](core/chi_cluster_hook.omg). Check
  `console_flush_chi_cluster_state` when returning CPU and dirty cache
  lines to the board. Each dirty bit marks one 16-byte line. Both
  directions clear the lowest set bit from a local copy of each mask,
  so offsets stay relative to the original group of 64 lines.
  The separate RDRAM bitmap covers 2,048 pages of 4 KiB each. Skip
  groups of four empty words. For each set bit, advance that page’s
  code generation and mark its 32 KiB RDRAM chunk dirty. Clear each
  consumed word once, including the last word at the end of RDRAM.
  The grant covers every continuation. It is capped at 65,535 steps
  and leaves two COP0 Count ticks before Compare. Recheck the timer
  at the next entry, including when Count has wrapped. Use Silicon's
  `fixed_compare_grant` for the same calculation on custom paths.
  Register Chi and Tier 2 code pages with Silicon’s
  `retain_vr4300_rdram_span`. Include both pages if the span crosses
  a page boundary.
  A write can leave all instructions unchanged. Even after the current
  mask passes validation again, the next write must trigger another
  check, including a write that restores the original bytes.
  Pair the hook with a cluster emitter that records `CHI_W_LAST_DELAY`.
  The last completed instruction can be a delay slot even when there
  is no pending branch. On a fault before slot completion, the hook
  restores the pending target and the branch PC for exception handling.
- Flush cluster state before falling back. A caller using the ordinary
  frame scheduler can pass the remaining 1 to 256 instructions of its
  current interval to `console_step_scheduled_for_chi`. Start each frame
  run with a fresh `MaskedPollPath` and reuse it within that run. Honor
  `stop_batch` and synchronize the RCP at the same boundaries as
  `run_n64_until_frame`. This permits the same stable VI and PI reads
  as the board. Keep `console_step_fallback_for_chi` for short grants
  when the host needs more frequent opportunities to try a slot.

## Signal and display processors

- Start at [rsp.omg](core/rsp/rsp.omg) for single stepping and cached execution. The [scalar decoder](core/rsp/scalar.omg) handles the fallback path. [Vector arithmetic](core/rsp/vu.omg) and [vector memory](core/rsp/vmem.omg) have separate handlers.
- For pixel output, [blender.omg](core/rdp/blender.omg) selects [specialized paths](core/rdp/blender/fast.omg), [general RGBA16](core/rdp/blender/rgba16.omg) or the [full commit path](core/rdp/blender/fallback.omg). Follow [cycle math](core/rdp/blender/cycle.omg) for weights and [depth](core/rdp/blender/depth.omg) for Z encoding.

## RDP commands

For GPU synchronization start at [the bridge](core/gpu_bridge.omg). The
[packet scan](core/gpu/drawn_buffers.omg) records color targets shared by
replay and the console. The [upload planner](core/gpu/uploads.omg) merges
dirty RDRAM ranges and protects GPU-owned buffers at chunk boundaries.

Start at [rdp.omg](core/rdp/rdp.omg) for DP register writes, command execution and packet APIs.

- [CPU execution](core/rdp/commands/execute.omg) waits for whole commands before dispatching triangles, rectangles and TMEM loads.
- [Packet extraction](core/rdp/commands/extract.omg) can advance registers without drawing. Keep register updates shared with the CPU in [settings](core/rdp/commands/settings.omg). Extraction tracks tile bounds and draw counts while the external renderer handles memory writes.
- [Replay](core/rdp/commands/replay.omg) runs packets through the CPU loop. [Packing](core/rdp/commands/packing.omg) writes the separate register, tile and TMEM buffer.

### Following a triangle

[triangle.omg](core/rdp/triangle.omg) reads the [command and optional attributes](core/rdp/triangle/decode.omg) and prepares the combiner, tiles and blender once per triangle. [rows.omg](core/rdp/triangle/rows.omg) walks the edges, clips each span and chooses a pixel loop.

- For coverage or a seam, follow the four subrows into [edge and interior pixels](core/rdp/triangle/pixels.omg).
- For a fully covered RGBA16 span, check the [opaque loops](core/rdp/triangle/opaque.omg) and their selection conditions in the row walker.
- For mipmaps and texture coordinates, follow the [span configuration and LOD calculation](core/rdp/triangle/span.omg).

## RSP vectors

- Start at [vu.omg](core/rsp/vu.omg) for arithmetic. Keep the register overlap checks there. The direct and scalar broadcast paths read live registers. The general MAC and lane paths [snapshot operands](core/rsp/vector/operands.omg) before updating the destination.
- Start at [vmem.omg](core/rsp/vmem.omg) for LWC2 and SWC2. Decode signed offsets and scales once. Keep wrapping and partial-register behavior in [loads](core/rsp/vector/loads.omg) and [stores](core/rsp/vector/stores.omg).

## Portable savestates

Start at [savestate_codec.omg](state/savestate_codec.omg) for I64S v2 offsets, section order, validation and cache invalidation. [wire.omg](state/codec/wire.omg) handles little-endian fields and block copies. Keep each new field in the same position in both directions in its device file.

Follow the register cursor through [VR4300](state/codec/cpu.omg), [RSP](state/codec/rsp.omg), [RDP](state/codec/rdp.omg), [RCP interfaces](state/codec/io.omg) and [PIF and clocks](state/codec/devices.omg). The [board tests](tests.omg) pin file offsets independently of round-trip and replay checks.

## Room Structure

- `console.omg` — Uniform Nostalgia console facade (`nostalgia_console_n64`) bridging onto `runtime/machines` (`93_750_000 / 1 Hz` `RationalClock`, `DeterministicHardwareProfile`, `FrameDescriptor`, `AudioFormat`) and `media/cartridges` (`N64HeaderInfo`).
- `core/` — Pure-LLE `nostalgia_n64_core` (`NEC VR4300` MIPS III via `Silicon/processors/mips`, exact 2:3 `RCP` clock, `RSP` VU/SU + DMA, pixel-exact `RDP` rasterizer/combiner/blender + 9-bit RDRAM coverage, `VI` 5×3 silhouette AA scanout, `AI`/`PI`/`SI`/`RI`, `PIF`/`CIC`/Joybus/`NUS-020` VRU mic).
- `state/` — Portable `"I64S"` binary savestate codec, instant savestate slots, subframe-exact physical device-event `"I64M"` TAS engine, and deterministic state/frame hashing.
- `hardware/` — Physical `NUS-001` / `NUS-CPU-04` / `NUS-01A-01` Fabrica hardware engineering package (`nostalgia_console_n64_hardware`), `.fab` circuits, power tree, and physical cable rig.

Use the [headless replay tool](../../tools/n64_replay/README.md) for
fixed-budget CPU timings and bytewise state comparisons on the
N64NICCC, Cube and LZ77 demos.
