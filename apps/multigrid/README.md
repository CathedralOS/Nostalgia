# Atlantis 4×4 Multi-Console Native GPU Grid (`atlantis_multigrid`)

Pure-Omega native GPU/window desktop application running **16 simultaneous live headful consoles** in a **4×4 grid** (`--mode mixed` for 8 live GBA + 8 live GBC, `--mode gba` for 16 live GBA, or `--mode gbc` for 16 live GBC).

## Architecture

- **100% Pure Omega**: Zero C/Python/JS glue; uses `{window}/window.omg`, `{system}/worker_pool`, `{system}/virtual_memory`, `{atlantis_core}`, and `{atlantis_core_gbc}`.
- **Parallel 16-Console Emulation**: Spawns 16 persistent OS worker threads over `{system}/worker_pool` (`WorkerPoolState` + `AtomicWaitWake`). Each worker permanently owns one cell's live console and Tier-1 `GbaExecutionCache` across all frames with zero serialization or cache flushes.
- **Single-Pass Batched GPU Presentation**: Composites all 16 RGB555 live framebuffers (pixel-perfect 1:1 `240×160` for GBA, zero-division fixed-point scaled `178×160` for GBC) with per-cell bezels, badges, and a live aggregate/per-cell FPS status bar into one `1040×798` `0x00RRGGBB` GPU surface presented in a single `WindowHost::present` call per frame.
- **Interactive Controls**: Click any cell to focus it (`Arrows` = D-pad, `Z` = A, `X` = B, `Enter` = Start, `Backspace` = Select, `A`/`S` = L/R, `Space` = Pause, `Esc` = Quit).

## Build

```bash
export OMEGA=/Users/zcanann/Documents/Projects/Omega/target/release/omega
export OMEGA_LIBRARY_ROOT=/Users/zcanann/Documents/Projects/Omega/source/library
$OMEGA build --build-dir build/multigrid apps/multigrid/build.omg
```

## Usage

```bash
# Interactive 4x4 mixed grid (8 live GBA + 8 live GBC)
./build/multigrid/atlantis_multigrid --mode mixed

# Interactive 16x GBA grid running a retail ROM (.zip or .gba)
./build/multigrid/atlantis_multigrid --mode gba --rom "/path/to/game.zip"

# Automated 120-frame headful GPU window smoke test & FPS benchmark
./build/multigrid/atlantis_multigrid --mode mixed --smoke-test 120
./build/multigrid/atlantis_multigrid --mode gbc --smoke-test 120
./build/multigrid/atlantis_multigrid --mode gba --rom "/path/to/game.zip" --smoke-test 120
```
