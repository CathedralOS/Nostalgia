# Shared In-Process Chi JIT Host (`nostalgia_host_chi`)

Console-agnostic host wrapper compiling `CHI\0` v1 wire modules in-process via
Omega's `CompilerInvocation` and installing them directly into hardware W^X
`CodePlacement` memory with **zero `Unsafe`**, **zero `dlopen`**, **zero
`ForeignCodeExecution`**, and **zero subprocesses**.

## Authority Boundary

`host/chi/build.omg` grants only two host services:
- `OsPageMemory` (for hardware W^X executable page placement)
- `CompilerInvocation` (for in-process `CHI\0` -> native Mach-O 64 lowering)

No filesystem, process launch, or unsafe FFI capabilities are requested.

## Modules

- [chi_host.omg](chi_host.omg) — `ChiHostSession`, single-cluster
  `ChiCompiledCluster`, 4-cluster `ChiClusterPool4` (up to `4 x 64 = 256` blocks),
  and 8-cluster `ChiClusterPool8` (up to `8 x 64 = 512` blocks, composing two
  `ChiClusterPool4` halves).
  - **R3000A (PS1)**: `invoke_r3000a_cluster`, `invoke_r3000a_pool4`,
    `invoke_r3000a_pool8` (`@mutable [u32]` word-addressed RAM).
  - **VR4300 (N64)**: `invoke_vr4300_cluster`, `invoke_vr4300_pool4`,
    `invoke_vr4300_pool8` (`@mutable [u8]` byte-addressed RDRAM).
- [bindings.omg](bindings.omg) — platform target binding helpers.
- [build.omg](build.omg) — package manifest depending strictly downward on
  `{system}`, `{silicon_execution}`, `{silicon_mips}`, `{silicon_chi_provider}`,
  and `{silicon_chi_native_macos_arm64}`.
