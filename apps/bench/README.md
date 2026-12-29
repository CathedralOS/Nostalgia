# `nostalgia_bench` — Unified 5-Console & Parallel Fleet Benchmark Harness

Entry point: [main.omg](main.omg) · Build plan: [build.omg](build.omg)

`nostalgia_bench` measures single-core sustained stepping throughput across all five Milestone 1 consoles (NES, SNES, GBA, GameCube, Wii) alongside multi-core parallel fleet scaling and bit-exact determinism across `host/threading/` (1 vs 8 OS threads).

## Room Map

| File | Responsibility |
| --- | --- |
| [`build.omg`](build.omg) | Native application build manifest (`nostalgia_bench`) across all 6 hosted targets |
| [`README.md`](README.md) | Benchmark overview, room map, and build/run instructions |
| [`main.omg`](main.omg) | CLI flag parser (`--suite single\|cartridge\|gamecube\|all`), unified `BenchWorkerDispatch`, and suite orchestration |
| [`suites/single_core.omg`](suites/single_core.omg) | Single-core sustained throughput benchmarks for NES, SNES, GBA (Tier 1), GameCube (Tier 1), and Wii (dual-CPU) |
| [`suites/fleet_cartridge.omg`](suites/fleet_cartridge.omg) | 1,024-resident-machine NES & SNES parallel fleet (1 vs 8 OS threads, 100% bit-exact hash parity) |
| [`suites/fleet_gamecube.omg`](suites/fleet_gamecube.omg) | 64-resident-machine GameCube Tier 1 parallel fleet (1 vs 8 OS threads, aggregate MIPS/FPS & 64/64 bit-exact parity) |

## Build & Run

```sh
# Build native executable:
omega build --build-dir target/nostalgia-bench apps/bench/build.omg

# Run all suites (single-core + 1,024-slot cartridge fleet + 64-slot GameCube fleet):
./target/nostalgia-bench/nostalgia_bench --suite all

# Run individual suites:
./target/nostalgia-bench/nostalgia_bench --suite single
./target/nostalgia-bench/nostalgia_bench --suite cartridge
./target/nostalgia-bench/nostalgia_bench --suite gamecube
```
