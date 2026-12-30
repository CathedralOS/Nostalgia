# GBA Whole-Frame Tier 0 vs Tier 1 vs Tier 2 Provider Verifier & Benchmark

Pure-Omega, zero-`unsafe` end-to-end equivalence verifier and whole-frame FPS benchmark comparing all three GBA execution tiers inside `Nostalgia`'s full `GbaConsole` (ARM7TDMI + PPU + OAM + VBlank/VCount IRQs + Clean-Room BIOS + Bus/Waitstates):

- **Tier 0** — Cycle-accurate ARM7TDMI interpreter (`tier1_enabled = false, tier2_enabled = false`).
- **Tier 1** — SMC-guarded direct-slice Thumb16/ARM32 superblock cache (`tier1_enabled = true, tier2_enabled = false`).
- **Tier 2 Provider** — Native `GbaHotTier2Provider` emitted at runtime by `{silicon_arm}/tier2_mem_emitter.omg::emit_arm_tier2_provider_module` and statically bound into `consoles/gba/core/console.omg` via `Build::select_provider::<ArmTier2BlockProvider, GbaHotTier2Provider>` (`tier1_enabled = true, tier2_enabled = true`).

## Architecture

1. **Full-Frame GBA Cartridge ROM ([`workloads.omg`](workloads.omg))**
   - Valid 192-byte GBA cartridge header (`GBAT2BENCH` / `BT2E`, verified complement checksum) + ARM32 bootloader.
   - Mode 0 PPU (`DISPCNT = 0x1140`, BG0 32×32 4bpp tilemap + 16 hardware 8×8 OAM sprites + scrolling `BG0HOFS`/`BG0VOFS`).
   - Clean-room 16 KiB GBA BIOS (`SWI 0x02` Halt + authentic `[0x0300_7FFC]` IRQ dispatch for VBlank & VCount=0).
   - Two hot Thumb16 IWRAM inner loops running ~167,000 active cycles/frame (~85% of active HDraw):
     - `0x0300_0100`: 16-op EWRAM/IWRAM Entity Physics & Spatial Hash (2,048 entities/frame = 32,768 ops).
     - `0x0300_0140`: 11-op `PUSH`/`POP` + `LDMIA`/`STMIA` Staging Burst Copy & Checksum (512 chunks/frame = 5,632 ops).
2. **Provider Emitter ([`emit_cli.omg`](emit_cli.omg), [`build.omg`](build.omg))**
   - Lifts both hot Thumb16 kernels into a `reaches none` `GbaHotTier2Provider` implementing `{silicon_arm}/tier2_provider.omg::ArmTier2BlockProvider`.
3. **Whole-Frame Verifier & Benchmark ([`runner.omg`](runner.omg))**
   - Executes **180 full GBA frames** (50,561,280 master cycles, 6,912,000 hot Thumb16 ops) across all **6 configurations** (Tier 0 / Tier 1 / Tier 2 Provider × Full Render / Logic-Only Headless).
   - Asserts **100% bit-exact parity** across all 16 GPRs, CPSR, PC, `total_cycles`, full 256 KiB EWRAM / 32 KiB IWRAM / 96 KiB VRAM / 1 KiB OAM FNV-1a checksums, Frame 181 rendered RGB555 framebuffer hash, and Frame 182 post-logic-only re-rendered framebuffer hash.
4. **Pure-Omega Orchestrator ([`run_bench.omg`](run_bench.omg), [`driver.omg`](driver.omg))**
   - Builds `gba_tier2_emit`, emits `gba_hot_tier2_provider.omg`, compiles `runner.omg` with `Build::select_provider`, runs the verifier & benchmark, and cleans up all temporary build files on exit.

## Running

From the `Nostalgia` repository root:

```sh
$OMEGA run --psi-work-budget 100000000 --run-allow ProgramLaunch \
  --run-directories-readwrite .::/ \
  --run-directories-readonly <path-to-omega-bin-dir>::/omega-bin \
  tools/gba_tier2_bench/run_bench.omg
```

Verify manifests without running:

```sh
$OMEGA --check tools/gba_tier2_bench/build.omg
$OMEGA --check tools/gba_tier2_bench/run_bench.omg
```

## Measured Native Results (`macos_x86_64`)

Observed end-to-end output from `omega run ... tools/gba_tier2_bench/run_bench.omg` over **180 full GBA frames** (50,561,280 master cycles, 6,912,000 hot Thumb16 ops, Mode 0 BG0 + 16 OAM Sprites + VBlank/VCount IRQs):

| Execution Tier | Mode | Elapsed | Whole-Frame FPS | Speedup vs T0 | T2 Blocks | Parity |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Tier 0 (Interpreter) | Full Render | 1031.19 ms | 174.55 FPS | 1.00x | 0 | PASS (bit-exact) |
| Tier 1 (Superblock) | Full Render | 259.41 ms | 693.86 FPS | 3.97x | 0 | PASS (bit-exact) |
| Tier 2 (Provider) | Full Render | 190.20 ms | 946.37 FPS | **5.42x** | 46,080 | PASS (bit-exact) |
| Tier 0 (Interpreter) | Logic-Only | 888.57 ms | 202.57 FPS | 1.00x | 0 | PASS (bit-exact) |
| Tier 1 (Superblock) | Logic-Only | 161.42 ms | 1115.08 FPS | 5.50x | 0 | PASS (bit-exact) |
| Tier 2 (Provider) | Logic-Only | 87.88 ms | **2048.10 FPS** | **10.11x** | 46,080 | PASS (bit-exact) |
