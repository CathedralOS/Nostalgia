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
- **SNES search** uses [small_pack.omg](small_pack.omg) with two fixed-size arguments and a borrowed read-only code window. NES keeps the two-argument entry. Match the entry signature to the emitted module.
- **Persistent images** are optional. Give `prepare` a private, trusted cache directory. Anyone who can write it can execute code as the runner. The [cache](pack_cache.omg) keys each entry by the generated source, build plan, target OS and architecture, compiler path, executable size and modification time in seconds. Compiler metadata is a change detector. Use a fresh root after replacing the SDK or its dependencies in place if the stamp could be unchanged.
- **Cache reads** verify a checksum over the key and native bytes, capped at 512 KiB per image. A hit stages a checked copy in a fresh pack directory and reports success only after loading. Missing, partial and damaged entries fall back to compilation. Publication uses exclusive creation and can use two alternate names after damage. Clear the affected files if all three copies are damaged. Old source-only keys are ignored.

## Fixed-size packs

For the two-pointer path, emit a freestanding module using Silicon's source writer. The host supplies the shared build plan and expects `nostalgia_tier2_exec` to take mutable arrays of 32 u64 words and 131072 bytes, returning one u64. The ISA defines the words and return convention. The optional shared chain emitter uses words 0, 2 and 20 for entry slot, remaining steps and block limit. Pass only generated code from a trusted emitter. Use the same trusted SDK as the application and a fresh, private, absolute directory for each image.

1. The coordinator calls `compile` before launching workers. A zero handle indicates an error. An existing module or build plan is never truncated by this path.
2. Share the handle and matching dispatch table read-only. Each worker calls `resolve` outside the instruction loop and keeps its own mutable arguments. See the [SNES worker](../../apps/snes/search/tier2.omg).
3. Join every worker before calling `close`. Discard the table, entries and image together on a mapping change. Callers own cleanup of the directory.

Run the [SNES smoke test](../../apps/snes/search/README.md#generated-omega-packs) with `--omega` to exercise compilation, loading, execution and shutdown.

## Persistent hot slots

[profile_cache.omg](profile_cache.omg) saves Silicon hot-slot keys and
weights for up to 256 entries. Supply a private root, a versioned ISA
and mapping identifier, and the immutable image bytes. The profile
checksum binds the records to that identity. Exclusive creation and two
alternate names allow recovery after partial writes. Use a separate root
or identity when changing workload policy. Discard incompatible keys and
reconstruct every block from the current code before dispatch. The profile
contains no executable code, guest snapshots or native handles.
