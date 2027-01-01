# Benchmark suites

[main.omg](../main.omg) selects the suite. Keep the same media,
frame budget, worker count and backend when comparing timings.

- For baseline execution see [single core](single_core.omg).
- For concurrency see the [cartridge](fleet_cartridge.omg), [GameCube](fleet_gamecube.omg), [N64](fleet_n64.omg) and [PS1](fleet_ps1.omg) fleets. See [PS1 soak](ps1_universe_soak.omg) for a sustained run.
- For translated execution see [GameCube](tier2_gamecube.omg), [N64](tier2_n64_provider.omg) and [PS1](tier2_ps1.omg). The [GameCube pack emitter](tier2_loader.omg) delegates native library handling to [host Tier 2](../../../host/tier2/README.md).
