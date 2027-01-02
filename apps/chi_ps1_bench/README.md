# PlayStation 1 Live Zero-`Unsafe` Chi JIT Parity Prover & Benchmark (`apps/chi_ps1_bench`)

End-to-end verification and benchmark driver for PlayStation 1's live in-process
`CHI\0` -> Mach-O 64 -> Apple Silicon hardware W^X `CodePlacement` JIT.

Guarantees verified on every run:
- **Zero `Unsafe`**, **zero `dlopen`**, **zero `ForeignCodeExecution`**, **zero subprocesses**
- **100.000% bit-exact parity** (`T1 == Chi` and `T0 == Chi` on CPU state, 2 MiB Main RAM, and 1 MiB VRAM FNV-1a hashes)
- **Shared-placement determinism**: 1 installed W^X `CodePlacement` pool shared across 64 concurrent PS1 instances (`Det=64/64`).

## Layout

- [main.omg](main.omg) — CLI entry point and parity/benchmark orchestrator.
- [cli.omg](cli.omg) — `BenchConfig`, argument parsing, memory-mapped file loader, stdout formatting, and FPS/timing helpers.
- [workloads.omg](workloads.omg) — built-in R3000A kernels (`--ext-ops`), FNV-1a state hashing, interactive warmup, and hot-PC profiling.
- [pool_driver.omg](pool_driver.omg) — 8-cluster `ChiClusterPool8` compilation, cross-cluster hopping frame driver, sync-storm/residency dynamic promotion, and 64-instance fleet harness.
- [diag.omg](diag.omg) — cycle residency attribution (`chi` / `t1_ff` / `t1_ops` / `t0_ops`), retired/missed hot-PC diagnostics, and PS1 board-specific MMIO hint mask (`compute_ps1_mmio_mask`).

## Usage

```sh
DYLD_LIBRARY_PATH=.../Omega/target/release \
  ./apps/chi_ps1_bench/build/nostalgia_chi_ps1_bench \
  [--bios <SCPH1001.BIN>] [--disc <game.chd|.bin|.exe>] \
  [--warmup 1200] [--frames 60] [--max-blocks 16] [--clusters 8] \
  [--dynamic] [--diag] [--ext-ops] [--no-fleet]
```
