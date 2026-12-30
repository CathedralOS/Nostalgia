# `host/tier2` — Shared Host Tier 2 Compiler & Dynamic Loader (`nostalgia_host_tier2`)

Unified pure-Omega host layer for compiling and dynamically executing Tier 2 native superblock packs across all 6 hosted platforms (`macos_arm64`, `macos_x86_64`, `linux_x86_64`, `linux_arm64`, `windows_x86_64`, `windows_arm64`).

Depends strictly downward on `{omega}`, `{system}`, `{silicon_execution}`, and `{silicon_mips}` (zero `consoles/` or `apps/` imports).

## Module Layout & Future Upgrade Seams

| File | Responsibility | Future Omega Seam |
|---|---|---|
| [compiler.omg](compiler.omg) | Pack directory/file I/O and shared-library compilation (`compile_tier2_pack_build`, `compile_tier2_pack_shared_lib`, `compile_default_tier2_pack_library`) via `{system}/console_process`. | **Chi fast codegen seam**: the single file to replace when Omega Chi in-process codegen ships. |
| [loader.omg](loader.omg) | Isolates `NativeImageLoad`, `ForeignCodeExecution`, 6-platform OS library open/lookup/close, C-ABI `DispatchOnly` calling policies, and zero-copy `reaches none` execution (`invoke_state_mem_pack`, `invoke_state_addrs_pack`, `invoke_vr4300_symbol`). | **`ProviderLoader<R>` seam**: the single file (with `bindings.omg`) to replace when Omega ships native runtime `ProviderLoader<R>::load_provider`. |
| [bindings.omg](bindings.omg) | Single source of truth (`bind_tier2_targets`) for all 6-target native `dlopen`/`dlsym`/`dlclose`, `LoadLibraryExW`/`GetProcAddress`/`FreeLibrary`, and `FunctionFieldBinding` bindings. Invoked automatically by [build.omg](build.omg). | Replaced alongside `loader.omg` once native `ProviderLoader<R>` handles target dispatch. |
| [vr4300_loader.omg](vr4300_loader.omg) | N64 VR4300 superblock selection, loop-header expansion, pack source emission, and adapter calling `compiler.omg` + `loader.omg`. | Unchanged when Chi or `ProviderLoader<R>` lands. |

## Consumers

- **N64 (`vr4300_loader.omg`)**: `tools/n64_tapes`, `tools/n64_torture`, `tests/fleet_n64`
- **GameCube & PS1 (`compiler.omg` + `loader.omg`)**: `apps/bench` (`suites/tier2_loader.omg`, `suites/tier2_gamecube.omg`, `suites/tier2_ps1.omg`)
