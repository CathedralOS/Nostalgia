# Nostalgia benchmark

[main.omg](main.omg) parses the command line and dispatches workers. The
[build plan](build.omg) produces the native `nostalgia_bench` executable.

Run from the Nostalgia root with Silicon checked out alongside it.

```sh
omega build --offline --compare-tests --build-dir target/nostalgia-bench apps/bench/build.omg
./target/nostalgia-bench/nostalgia_bench --suite all
```

## Standard suites

Use a suite name in place of `all` to isolate a workload. Check the reported
hashes and parity counts when comparing runs. Throughput varies with host load.

| Suite | Workload |
| --- | --- |
| [single](suites/single_core.omg) | Single-core throughput for NES, SNES, N64, GBA, PS1, GameCube and Wii |
| [cartridge](suites/fleet_cartridge.omg) | NES and SNES cartridge fleets |
| [gamecube](suites/fleet_gamecube.omg) | 64 GameCube instances |
| [ps1](suites/fleet_ps1.omg) | 64 PlayStation instances |
| [n64](suites/fleet_n64.omg) | 64 Nintendo 64 instances |

## Live Tier 2 suites

These run separately from `all`. They launch Omega to build native code and
load it through the [Tier 2 loader](suites/tier2_loader.omg). Use separate
output directories under `target` so the generated plans can resolve their
relative dependencies. Supply the compiler executable and its matching
`source/library` directory.

```sh
./target/nostalgia-bench/nostalgia_bench --suite tier2 --omega ../Omega/target/release/omega --omega-lib ../Omega/source/library --tier2-dir target/bench-gc
./target/nostalgia-bench/nostalgia_bench --suite tier2-ps1 --omega ../Omega/target/release/omega --omega-lib ../Omega/source/library --tier2-dir target/bench-ps1
```

On Windows, include `.exe` in the compiler path. The [GameCube suite](suites/tier2_gamecube.omg)
checks the shared library against the reference execution. The [PS1 suite](suites/tier2_ps1.omg)
also builds a [provider and runner](suites/tier2_ps1_provider.omg) in sibling
directories with the `_provider` and `_runner` suffixes.
