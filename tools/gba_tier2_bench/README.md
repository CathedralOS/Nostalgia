# GBA Whole-Frame Tier 0 / Tier 1 / Independent-Component Tier 2 Verifier & 64/128-Instance Fleet Benchmark

Pure-Omega end-to-end equivalence verifier, hot-block profiler, `Build::export_provider` + `CompositionMode::Independent` component pipeline, and single-core + 64/128-instance multi-threaded headless fleet benchmark comparing all three GBA execution tiers inside `Nostalgia`'s full `GbaConsole` (ARM7TDMI + PPU + OAM + VBlank/VCount IRQs + Clean-Room BIOS + Bus/Waitstates):

- **Tier 0** — Cycle-accurate ARM7TDMI interpreter (`tier1_enabled = false, tier2_enabled = false`).
- **Tier 1** — SMC-guarded direct-slice Thumb16/ARM32 superblock cache (`tier1_enabled = true, tier2_enabled = false`).
- **Tier 2 Independent Component** — Standalone zero-`Unsafe` `gba_tier2_provider_pack` package (`pack.omg` + `build.omg` calling `Build::export_provider::<ArmTier2BlockProvider, GbaHotTier2Provider>`, verified via `omega --emit-psi`) emitted at runtime by `{silicon_arm}/tier2_mem_emitter.omg` + `{silicon_arm}/lifter.omg::emit_arm_tier2_provider_build_source` and linked into `gba_tier2_runner` via `Build::select_provider::<ArmTier2BlockProvider, GbaHotTier2Provider>(builder, <target>, CompositionMode::Independent)` -> content-addressed `libomega-component-<blake3>.{dylib,so,dll}` (zero `dlopen`, zero `ForeignCodeExecution`, zero `unsafe` inside the provider package or GBA core).

## Architecture

1. **Full-Frame Built-in GBA Cartridge ROM ([`workloads.omg`](workloads.omg))**
   - Valid 192-byte GBA cartridge header (`GBAT2BENCH` / `BT2E`, verified complement checksum) + ARM32 bootloader.
   - Mode 0 PPU (`DISPCNT = 0x1140`, BG0 32×32 4bpp tilemap + 16 hardware 8×8 OAM sprites + scrolling `BG0HOFS`/`BG0VOFS`).
   - Clean-room 16 KiB GBA BIOS (`SWI 0x02` Halt + authentic `[0x0300_7FFC]` IRQ dispatch for VBlank & VCount=0).
   - Multi-block chained Thumb16 IWRAM hot kernels (39,936 hot Thumb16 ops/frame):
     - `0x0300_0100` + `0x0300_0120`: 16-op EWRAM/IWRAM Entity Physics & Spatial Hash loop (2,048 entities/frame) + `BX LR` return stub.
     - `0x0300_0140`/`0x0300_0142` → `BL 0x0300_0180` → `BX LR` → `0x0300_014E` → `BNE 0x0300_0142`: 512-chunk `PUSH`/`POP` + `LDMIA`/`STMIA` burst copy chaining directly through a Thumb16 checksum mixer callee inside `GbaHotTier2Provider`.
2. **Real Retail ROM Loader, Profiler & Standalone Component Package Emitter ([`rom_loader.omg`](rom_loader.omg), [`emit_cli.omg`](emit_cli.omg), [`build.omg`](build.omg))**
   - Zero `unsafe`, zero Python. Supports both default built-in mode and `--rom <path.gba>` real retail GBA ROM mode (up to 32 MiB via `{system}/virtual_memory/pages.omg`, auto-detecting `SRAM`/`Flash64`/`Flash128`/`EEPROM` save media and cartridge GPIO peripherals).
   - `--out <dir/pack.omg>` writes the emitted `GbaHotTier2Provider` module; `--manifest-out <dir/build.omg>` (with optional `--silicon-arm-path <path>`) emits the standalone zero-`Unsafe` `BuildProduct::Package` manifest (`gba_tier2_provider_pack`) via `{silicon_arm}/lifter.omg::emit_arm_tier2_provider_build_source`.
   - In `--rom` mode, warms up 60 frames with clean-room BIOS (`skip_bios = true`), runs a 30-frame instruction-level profiling pass with `{silicon_execution}/profiler.omg::HotBlockProfiler<512>`, selects up to 32 top hot liftable ROM blocks (≥ 2 lifted ops each, verifying step-target integrity), and prints `PROFILED rom=<name> hot_blocks_found=<N> emitted_blocks=<M> emitted_bytes=<B>`.
3. **Whole-Frame Single-Core Verifier & 64/128-Instance Multi-Threaded Headless Fleet Runner ([`runner.omg`](runner.omg))**
   - Runs **180 measured frames** (built-in) or **60 warmup + 120 measured frames** (`--rom`) across all **6 single-core configurations** (Tier 0 / Tier 1 / Tier 2 Independent Component × Full Render / Logic-Only Headless), plus Frame N+1 post-logic-only re-render parity.
   - Asserts **100% bit-exact single-core parity** across all 16 GPRs, CPSR, PC, `total_cycles`, full 256 KiB EWRAM / 32 KiB IWRAM / 96 KiB VRAM / 1 KiB OAM FNV-1a checksums, Frame N rendered RGB555 framebuffer hash, and Frame N+1 re-rendered framebuffer hash.
   - Captures exact post-warmup `NGBAST01` snapshots and runs **64-instance & 128-instance multi-threaded headless GBA fleets** (Tier 1 Logic-Only vs Tier 2 `CompositionMode::Independent` Logic-Only) across all hardware cores via `{nostalgia_host_threading}/worker_pool.omg` + `threading.omg` (`RawMemoryRead`/`RawMemoryWrite` confined strictly to `GbaFleetWorkerDispatch` OS-page slot borrowing; zero `ForeignCodeExecution`), verifying **64/64** and **128/128** bit-exact determinism against the single-core architectural golden hash.
4. **Pure-Omega 5-Stage Orchestrator ([`run_bench.omg`](run_bench.omg), [`driver.omg`](driver.omg))**
   - `[1/5]` Builds `gba_tier2_emit` into `.gba_t2_run/emit_build`.
   - `[2/5]` Emits standalone zero-`Unsafe` `gba_tier2_provider_pack` into `.gba_t2_run/provider/{pack.omg, build.omg}`.
   - `[3/5]` Verifies `Build::export_provider` via `omega --emit-psi .gba_t2_run/provider/pack.psi .gba_t2_run/provider/build.omg` (`Build::export_provider Psi=OK`).
   - `[4/5]` Stages `.gba_t2_run/runner/{workloads.omg, rom_loader.omg, runner.omg, build.omg}` with `CompositionMode::Independent` (all 6 targets) + `WorkerDispatch` (all 6 targets), compiles natively, and verifies an emitted `libomega-component-*.{dylib,so,dll}` artifact in `.gba_t2_run/runner_build/`.
   - `[5/5]` Runs single-core parity + 64/128-instance fleet benchmarks, then always removes `.gba_t2_run/` before exiting.

## Running

From the `Nostalgia` repository root:

Built-in multi-block chained benchmark (single-core + 64/128-instance fleet):

```sh
$OMEGA run --psi-work-budget 100000000 --run-allow ProgramLaunch \
  --run-directories-readwrite .::/ \
  --run-directories-readonly <path-to-omega-bin-dir>::/omega-bin \
  tools/gba_tier2_bench/run_bench.omg
```

Real retail GBA ROM profiling, single-core verification & 64/128-instance fleet benchmark (`--rom`):

```sh
$OMEGA run --psi-work-budget 100000000 --run-allow ProgramLaunch \
  --run-directories-readwrite .::/ \
  --run-directories-readonly <path-to-omega-bin-dir>::/omega-bin \
  --run-directories-readonly <path-to-rom-dir>::/roms \
  tools/gba_tier2_bench/run_bench.omg -- --rom /roms/retail_game.gba
```

Verify manifests and formatting without running:

```sh
$OMEGA --check tools/gba_tier2_bench/build.omg
$OMEGA --check tools/gba_tier2_bench/run_bench.omg
$OMEGA source format --check tools/gba_tier2_bench/*.omg
```

## Measured Native Results (`CompositionMode::Independent`)

### Built-in Multi-Block Chained Workload (180 Measured Frames, 50,561,280 Cycles)

Emitted **6 chained Thumb16 blocks** (`90,016` bytes), `Build::export_provider Psi=OK`, verified `libomega-component-*.dylib`:

#### Single-Core (All 6 Configurations 100% Bit-Exact)

| Execution Tier | Mode | Elapsed | Whole-Frame FPS | Speedup vs T0 | T2 Calls | Parity |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Tier 0 (Interpreter) | Full Render | 1339.22 ms | 134.40 FPS | 1.00x | 0 | PASS (bit-exact) |
| Tier 1 (Superblock) | Full Render | 315.33 ms | 570.81 FPS | 4.24x | 0 | PASS (bit-exact) |
| Tier 2 (Indep. Comp.) | Full Render | 225.62 ms | **797.79 FPS** | **5.93x** | 47,160 | **PASS (bit-exact)** |
| Tier 0 (Interpreter) | Logic-Only | 1063.34 ms | 169.27 FPS | 1.00x | 0 | PASS (bit-exact) |
| Tier 1 (Superblock) | Logic-Only | 198.92 ms | 904.85 FPS | 5.34x | 0 | PASS (bit-exact) |
| Tier 2 (Indep. Comp.) | Logic-Only | 109.35 ms | **1646.00 FPS** | **9.72x** | 47,160 | **PASS (bit-exact)** |

#### 64-Instance & 128-Instance Multi-Threaded Headless Fleet (12T, Logic-Only)

| Fleet Configuration | Slots | Threads | Wall Time | Aggregate FPS | Per-Instance FPS | Speedup vs T1 | Total T2 Calls | Determinism |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Tier 1 (Superblock) | 64 | 12T | 2430.40 ms | 4739.94 aggFPS | 74.06 FPS/inst | 1.00x | 0 | 64/64 |
| Tier 2 (Indep. Comp.) | 64 | 12T | 1430.80 ms | **8051.41 aggFPS** | **125.80 FPS/inst** | **1.69x** | 3,018,240 | **64/64** |
| Tier 1 (Superblock) | 128 | 12T | 5837.73 ms | 3946.73 aggFPS | 30.83 FPS/inst | 1.00x | 0 | 128/128 |
| Tier 2 (Indep. Comp.) | 128 | 12T | 3436.84 ms | **6703.81 aggFPS** | **52.37 FPS/inst** | **1.69x** | 6,036,480 | **128/128** |

### Real Retail GBA ROMs (60 Warmup + 120 Measured Frames, Independent Component + 64/128-Instance Fleet)

Every retail workload passed `Build::export_provider Psi=OK`, emitted a content-addressed `libomega-component-*.dylib`, and achieved **64/64 & 128/128** bit-exact headless fleet determinism:

| Retail Workload | Emitted Blocks | Single-Core T1 vs T2 (Full / Logic FPS) | 64-Inst Fleet T1 vs T2 aggFPS (Speedup) | 128-Inst Fleet T1 vs T2 aggFPS (Speedup) | Fleet Det. |
| --- | ---: | ---: | ---: | ---: | ---: |
| Commercial Racer (Mode 7 / 4 MiB) | 32 (445 KiB) | 264.26→**389.06** / 390.56→**745.45** | 1850.97→**3420.82** (**1.84x**) | 1510.21→**3223.82** (**2.13x**) | **64/64 & 128/128** |
| Commercial Platformer (8 MiB) | 32 (376 KiB) | 303.99→**401.69** / 398.49→**534.11** | 1920.29→**2737.24** (**1.42x**) | 1571.92→**2545.92** (**1.61x**) | **64/64 & 128/128** |
| Commercial Kart Racer (4 MiB) | 32 (351 KiB) | 450.87→375.09 / 1139.50→1137.55 (T1==T2 exact) | 5464.72→5404.08 (0.98x) | 5152.28→4655.25 (0.90x) | **64/64 & 128/128** |

> **Note on Retail ROM T0 vs T1/T2 Cycle Parity**: On commercial GBA ROMs executing from Game Pak ROM (`0x08..0x0D`) with `WAITCNT` Game Pak Prefetch enabled, Tier 0 models the stateful cycle-by-cycle prefetch FIFO (`consoles/gba/core/bus/memory_map.omg`), whereas Tier 1 (`consoles/gba/core/execution/tier1_chain.omg`) and Tier 2 (`Silicon/processors/arm/tier2_provider.omg::arm_tier2_fetch_cycles`) use flat ROM fetch-cycle estimates. Never commit any commercial ROM or BIOS files to this repository.
