# Atlantis Multi-Console Parallel Benchmark (`atlantis_bench`)

Pure-Omega CLI benchmark measuring single-core and multi-core throughput across both the Game Boy Advance (`{atlantis_core}`) and Game Boy Color (`{atlantis_core_gbc}`) cores.

## Features

- **100% Pure Omega**: Zero Python, shell, or C wrappers.
- **Multi-Core Worker Pool**: Built on `{system}/worker_pool` (`WorkerPoolState`, `hardware_concurrency`, `initialize`, `wait_idle`, `shutdown_and_join`) and `{system}/wait_wake` (`AtomicWaitWake`).
- **OS Virtual-Memory Page Allocation**: Allocates 128 simultaneous `GbaRamBuffers` + `GbaResultSlot` and 128 simultaneous `GbcSlot` instances via `{system}/virtual_memory/pages.omg` (with per-worker 4 MiB pthread stacks holding Tier-1 `GbaExecutionCache`s) so stacks never overflow.
- **Nanosecond Monotonic Timing**: Uses `{system}/time/time_host.omg` (`monotonic_ticks` / `monotonic_ticks_per_second`).
- **Anti-DCE Verification**: Computes a deterministic rotating XOR fold across all per-instance `framebuffer_hash` values and verifies non-zero framebuffers.
- **Direct `.zip` & `.gba` Loading**: Extracts `.zip` archives in pure Omega via `{atlantis_core}/archive/zip.omg`, with clean-room built-in GBA & GBC demo ROM fallbacks.

## Build

```bash
export OMEGA=/Users/zcanann/Documents/Projects/Omega/target/release/omega
export OMEGA_LIBRARY_ROOT=/Users/zcanann/Documents/Projects/Omega/source/library
$OMEGA build --build-dir build/bench tools/bench/build.omg
```

## Usage

```bash
# Built-in clean-room GBA + GBC demos (1-core 300f, 16-inst 60f, 128-inst 60f)
./build/bench/atlantis_bench --skip-bios

# Retail GBA ROM (.zip or .gba) + built-in GBC demo
./build/bench/atlantis_bench --rom "/path/to/game.zip" --skip-bios

# GBA only or GBC only with custom worker / frame counts
./build/bench/atlantis_bench --only gbc --workers 12 --single-frames 300 --multi-frames 60
./build/bench/atlantis_bench --only gba --rom "/path/to/game.zip" --skip-bios
```

## Output Schema

Each benchmark emits one structured line:

```text
BENCH mode=<mode> instances=<N> workers=<W> frames_per_instance=<F> total_frames=<N*F> elapsed_ms=<ms> aggregate_fps=<fps> per_instance_fps=<fps> max_60fps_instances_est=<est> nonzero_fb=<ok>/<N> xor_fb_hash=<0x...>
```
