# GBA Whole-Frame Tier 0 vs Tier 1 vs Chained Tier 2 Provider Verifier & Benchmark

Pure-Omega, zero-`unsafe` end-to-end equivalence verifier, hot-block profiler, and whole-frame FPS benchmark comparing all three GBA execution tiers inside `Nostalgia`'s full `GbaConsole` (ARM7TDMI + PPU + OAM + VBlank/VCount IRQs + Clean-Room BIOS + Bus/Waitstates):

- **Tier 0** — Cycle-accurate ARM7TDMI interpreter (`tier1_enabled = false, tier2_enabled = false`).
- **Tier 1** — SMC-guarded direct-slice Thumb16/ARM32 superblock cache (`tier1_enabled = true, tier2_enabled = false`).
- **Tier 2 Chained Provider** — Native multi-block `GbaHotTier2Provider` emitted at runtime by `{silicon_arm}/tier2_mem_emitter.omg::emit_arm_tier2_provider_module` (with intra-provider chaining up to `MAX_INTRA_PROVIDER_CHAINS = 64` sibling blocks per call) and statically bound into `consoles/gba/core/console.omg` via `Build::select_provider::<ArmTier2BlockProvider, GbaHotTier2Provider>` (`tier1_enabled = true, tier2_enabled = true`).

## Architecture

1. **Full-Frame Built-in GBA Cartridge ROM ([`workloads.omg`](workloads.omg))**
   - Valid 192-byte GBA cartridge header (`GBAT2BENCH` / `BT2E`, verified complement checksum) + ARM32 bootloader.
   - Mode 0 PPU (`DISPCNT = 0x1140`, BG0 32×32 4bpp tilemap + 16 hardware 8×8 OAM sprites + scrolling `BG0HOFS`/`BG0VOFS`).
   - Clean-room 16 KiB GBA BIOS (`SWI 0x02` Halt + authentic `[0x0300_7FFC]` IRQ dispatch for VBlank & VCount=0).
   - Multi-block chained Thumb16 IWRAM hot kernels (39,936 hot Thumb16 ops/frame):
     - `0x0300_0100` + `0x0300_0120`: 16-op EWRAM/IWRAM Entity Physics & Spatial Hash loop (2,048 entities/frame) + `BX LR` return stub.
     - `0x0300_0140`/`0x0300_0142` → `BL 0x0300_0180` → `BX LR` → `0x0300_014E` → `BNE 0x0300_0142`: 512-chunk `PUSH`/`POP` + `LDMIA`/`STMIA` burst copy chaining directly through a Thumb16 checksum mixer callee inside `GbaHotTier2Provider` (276,480 chained block transitions across 180 frames).
2. **Real Retail ROM Loader & Profiler ([`rom_loader.omg`](rom_loader.omg), [`emit_cli.omg`](emit_cli.omg), [`build.omg`](build.omg))**
   - Supports both default built-in mode and `--rom <path.gba>` real retail GBA ROM mode (up to 32 MiB via OS virtual memory pages `{system}/virtual_memory/pages.omg`, auto-detecting `SRAM`/`Flash64`/`Flash128`/`EEPROM` save media and cartridge GPIO peripherals).
   - In `--rom` mode, warms up 60 frames with clean-room BIOS (`skip_bios = true`), runs a 30-frame instruction-level profiling pass with `{silicon_execution}/profiler.omg::HotBlockProfiler<512>` tracking ROM (`0x08..0x0D`) & IWRAM (`0x03`) block PCs, ISA mode (Thumb/ARM), and backward-branch loop headers, selects up to 32 top hot liftable ROM blocks (≥ 2 lifted ops each, verifying target integrity), and emits `GbaHotTier2Provider`.
   - Prints `PROFILED rom=<name> hot_blocks_found=<N> emitted_blocks=<M> emitted_bytes=<B>`.
3. **Whole-Frame Verifier & Benchmark ([`runner.omg`](runner.omg))**
   - Runs **180 measured frames** (built-in) or **60 warmup + 120 measured frames** (`--rom`) across all **6 configurations** (Tier 0 / Tier 1 / Chained Tier 2 Provider × Full Render / Logic-Only Headless), plus Frame N+1 post-logic-only re-render parity.
   - Asserts **100% bit-exact parity** across all 16 GPRs, CPSR, PC, `total_cycles`, full 256 KiB EWRAM / 32 KiB IWRAM / 96 KiB VRAM / 1 KiB OAM FNV-1a checksums, Frame N rendered RGB555 framebuffer hash, and Frame N+1 re-rendered framebuffer hash.
4. **Pure-Omega Orchestrator ([`run_bench.omg`](run_bench.omg), [`driver.omg`](driver.omg))**
   - Builds `gba_tier2_emit`, profiles & emits `gba_hot_tier2_provider.omg`, compiles `runner.omg` with `Build::select_provider`, runs the verifier & benchmark, and always cleans up `.gba_t2_run/` on exit.

## Running

From the `Nostalgia` repository root:

Built-in multi-block chained benchmark:

```sh
$OMEGA run --psi-work-budget 100000000 --run-allow ProgramLaunch \
  --run-directories-readwrite .::/ \
  --run-directories-readonly <path-to-omega-bin-dir>::/omega-bin \
  tools/gba_tier2_bench/run_bench.omg
```

Real retail GBA ROM profiling & whole-frame benchmark (`--rom <path.gba>`):

```sh
$OMEGA run --psi-work-budget 100000000 --run-allow ProgramLaunch \
  --run-directories-readwrite .::/ \
  --run-directories-readonly <path-to-omega-bin-dir>::/omega-bin \
  tools/gba_tier2_bench/run_bench.omg -- --rom /path/to/retail_game.gba
```

Verify manifests without running:

```sh
$OMEGA --check tools/gba_tier2_bench/build.omg
$OMEGA --check tools/gba_tier2_bench/run_bench.omg
```

## Measured Native Results

### Built-in Multi-Block Chained Workload (180 Measured Frames, 50,561,280 Cycles)

Emitted **6 chained Thumb16 blocks** (`89,371` bytes) including the `0x0300_0142` → `BL 0x0300_0180` → `BX LR` → `0x0300_014E` → `BNE 0x0300_0142` intra-provider chain:

| Execution Tier | Mode | Elapsed | Whole-Frame FPS | Speedup vs T0 | T2 Calls | Parity |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Tier 0 (Interpreter) | Full Render | 1285.30 ms | 140.04 FPS | 1.00x | 0 | PASS (bit-exact) |
| Tier 1 (Superblock) | Full Render | 319.99 ms | 562.51 FPS | 4.01x | 0 | PASS (bit-exact) |
| Tier 2 (Chained Prov) | Full Render | 236.12 ms | **762.29 FPS** | **5.44x** | 47,160 | **PASS (bit-exact)** |
| Tier 0 (Interpreter) | Logic-Only | 1114.56 ms | 161.49 FPS | 1.00x | 0 | PASS (bit-exact) |
| Tier 1 (Superblock) | Logic-Only | 179.15 ms | 1004.72 FPS | 6.22x | 0 | PASS (bit-exact) |
| Tier 2 (Chained Prov) | Logic-Only | 96.62 ms | **1862.87 FPS** | **11.53x** | 47,160 | **PASS (bit-exact)** |

### Real Retail GBA ROM Profiling & Verification (60 Warmup + 120 Measured Frames)

Exercised across commercial retail GBA ROMs using `HotBlockProfiler<512>` + `emit_arm_tier2_provider_module` (up to 32 hot ROM blocks each):

| Retail Workload | Hot Blocks Found | Emitted Blocks | T0 Full / Logic FPS | T1 Full / Logic FPS | Chained T2 Full / Logic FPS | T2 Speedup (Full / Logic) | T2 Calls | Observed Parity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Commercial Racer (Mode 7 / 4 MiB) | 96 | 32 (427 KiB) | 75.98 / 91.19 | 286.95 / 405.45 | **438.67 / 716.46** | **5.77x / 7.85x** | 76,258 | T0==T1==T2 EWRAM/VRAM/OAM/FB-N+1 exact; T0 vs T1/T2 prefetch-cycle diff |
| Commercial Platformer (8 MiB) | 143 | 32 (365 KiB) | 78.57 / 87.90 | 326.70 / 377.24 | **391.90 / 570.53** | **4.98x / 6.49x** | 93,750 | T0==T1==T2 EWRAM/VRAM/OAM/FB exact; T1==T2 IWRAM/PC exact (6-cyc end delta) |
| Commercial Action-RPG (8 MiB) | 145 | 32 (355 KiB) | 375.34 / 581.48 | 646.84 / 1445.46 | **587.80 / 1434.66** | 1.56x / 2.46x | 7,416 | **T1==T2 100% bit-exact** (all 16 GPRs, CPSR, PC, cycles, EWRAM/IWRAM/VRAM/OAM/FB); T0==T1==T2 VRAM/OAM/FB/PC/cycles exact |
| Commercial Kart Racer (4 MiB) | 388 | 32 (343 KiB) | 183.80 / 240.85 | 542.22 / 1330.93 | **502.96 / 1287.53** | 2.73x / 5.34x | 4,012 | **T1==T2 100% bit-exact** (all 16 GPRs, CPSR, PC, cycles, EWRAM/IWRAM/VRAM/OAM/FB) |
| Commercial Tactics (4 MiB) | 317 | 32 (403 KiB) | 83.25 / 98.44 | 205.69 / 203.59 | **202.73 / 222.46** | 2.43x / 2.25x | 1,027,352 | T0==T1==T2 EWRAM/VRAM/OAM/FB exact; T0 vs T1/T2 prefetch-cycle diff |

> **Note on Retail ROM T0 vs T1/T2 Cycle Parity**: On commercial GBA ROMs executing from Game Pak ROM (`0x08..0x0D`) with `WAITCNT` Game Pak Prefetch enabled, Tier 0 models the stateful cycle-by-cycle prefetch FIFO (`consoles/gba/core/bus/memory_map.omg`), whereas Tier 1 (`consoles/gba/core/execution/tier1_chain.omg`) and Tier 2 (`Silicon/processors/arm/tier2_provider.omg::arm_tier2_fetch_cycles`) use flat ROM fetch-cycle estimates. As a result, Tier 1 and Chained Tier 2 achieve **100% bit-exact parity with each other** across all registers, cycles, RAM banks, and framebuffers on retail games like the Action-RPG and Kart Racer above, while Tier 0 vs Tier 1/T2 can differ by a few cycles on ROM-resident code. Never commit any commercial ROM or BIOS files to this repository.
