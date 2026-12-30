# Nostalgia Handheld Parallel Benchmark (`nostalgia_handheld_bench`)

Pure-Omega CLI benchmark measuring single-core throughput, multi-core parallel throughput, logic-only headless execution (`--logic-only`), and 4 KB dirty-page delta checkpoint speedups (`--delta-bench`) across both the Game Boy Advance (`{nostalgia_gba_core}`) and Game Boy Color (`{nostalgia_gbc_core}`) cores.

## Features

- **100% Pure Omega**: Zero Python, shell, or C wrappers.
- **Multi-Core Worker Pool**: Built on `{system}/worker_pool` (`WorkerPoolState`, `hardware_concurrency`, `initialize`, `wait_idle`, `shutdown_and_join`) and `{system}/wait_wake` (`AtomicWaitWake`).
- **OS Virtual-Memory Page Allocation**: Allocates 128 simultaneous `GbaRamBuffers` + `GbaResultSlot`, 128 simultaneous `GbcSlot`, and all delta checkpoint bases/snapshots/savestate buffers via `{system}/virtual_memory/pages.omg` (with per-worker 4 MiB pthread stacks holding Tier-1 `GbaExecutionCache`s) so stacks never overflow.
- **Logic-Only Headless Mode (`--logic-only`)**: Disables pixel rendering and audio synthesis (`set_logic_only(..., true)`) while keeping cycle-exact CPU, DMA, timer, PPU timing/IRQ, and memory behavior intact, and emits a deterministic CPU + RAM `xor_state_hash` across all instances.
- **4 KB Dirty-Page Delta Checkpoint Benchmark (`--delta-bench`)**: Benchmarks full binary savestates (`NGBCST01` on GBC, `ATLSST01` on GBA) against 4 KB dirty-page delta checkpoints (`GbcDeltaBase`/`GbcDeltaSnapshot` and `GbaDeltaBase`/`GbaDeltaSnapshot`) on built-in demos and up to 4 distinct retail GBA ROMs (`--rom-dir`), verifying 100% bit-exact CPU and architectural RAM restore parity on every iteration.
- **Nanosecond Monotonic Timing**: Uses `{system}/time/time_host.omg` (`monotonic_ticks` / `monotonic_ticks_per_second`).
- **Direct `.zip`, `.gba`, & `--rom-dir` Loading**: Extracts `.zip` archives and loads packed multi-game retail `.gba` directories in pure Omega, with clean-room built-in GBA & GBC demo ROM fallbacks.

## Build

```bash
export OMEGA=/Users/zcanann/Documents/Projects/Omega/target/release/omega
export OMEGA_LIBRARY_ROOT=/Users/zcanann/Documents/Projects/Omega/source/library
$OMEGA build --build-dir build/handheld_bench tools/handheld_bench/build.omg
```

## Usage

```bash
# Full-render built-in clean-room GBA + GBC demos (1-core 300f, 16-inst 60f, 128-inst 60f)
./build/handheld_bench/nostalgia_handheld_bench

# Logic-only headless mode (skips pixel rasterization & audio synthesis; emits xor_state_hash)
./build/handheld_bench/nostalgia_handheld_bench --logic-only

# Logic-only multi-game retail GBA benchmark (16 distinct games & 128 parallel instances)
./build/handheld_bench/nostalgia_handheld_bench --logic-only --rom-dir /path/to/gba_roms

# 4 KB dirty-page delta checkpoint vs full savestate benchmark (GBC demo + GBA demo + first 4 retail GBA ROMs)
./build/handheld_bench/nostalgia_handheld_bench --delta-bench --rom-dir /path/to/gba_roms

# Retail GBA ROM (.zip or .gba) or single console subset
./build/handheld_bench/nostalgia_handheld_bench --rom "/path/to/game.zip" --skip-bios
./build/handheld_bench/nostalgia_handheld_bench --only gbc --workers 12 --single-frames 300 --multi-frames 60
```

## Output Schema

Throughput runs emit one structured `BENCH` line per mode:

```text
BENCH mode=<mode> instances=<N> workers=<W> frames_per_instance=<F> total_frames=<N*F> elapsed_ms=<ms> aggregate_fps=<fps> per_instance_fps=<fps> max_60fps_instances_est=<est> nonzero_fb=<ok>/<N> xor_fb_hash=<0x...>
```

With `--logic-only`, `BENCH` lines include `logic_only=1` and `xor_state_hash=<0x...>`.

Delta checkpoint runs (`--delta-bench`) emit one structured `DELTA_BENCH` line per target:

```text
DELTA_BENCH mode=<mode> iterations=<N> warmup_frames=<W> step_frames=<S> full_capture_us=<us> full_restore_us=<us> full_restores_per_sec=<rps> full_bytes=<B> delta_capture_us=<us> delta_restore_us=<us> delta_restores_per_sec=<rps> avg_dirty_pages=<pages> avg_delta_bytes=<B> restore_speedup_x=<x> bit_exact=PASS
```
