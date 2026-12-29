# `apps/bench/compare/` — Pure `omega run` Nostalgia vs Dolphin Harness

Standalone nested Omega package (zero PowerShell, zero bash, depends only on `{system}`) replacing the legacy `dolphin_compare.ps1` script.

## Files (3)

| File | Responsibility |
| --- | --- |
| `README.md` | Room guide (this file) |
| `build.omg` | Standalone `omega run` manifest granting `{system}/program_launch` + `{system}/filesystem` + `{system}/time` |
| `dolphin_compare.omg` | Cross-platform runner invoking `nostalgia_bench` (building via `omega build` if absent) and optional `DolphinNoGUI.exe` with OS-measured `peak_rss_bytes` |

## Run

```sh
# Portable synthetic DOL mode (zero external files required):
omega run --run-allow ProgramLaunch apps/bench/compare/build.omg

# Full retail GameCube + live Tier 2 + Dolphin comparison:
omega run --run-allow ProgramLaunch \
  --run-directories-readwrite .::/ \
  --run-directories-readonly path/to/Dolrus::/dolrus \
  --run-directories-readonly path/to/omega/target/release::/toolchain \
  --run-directories-readonly path/to/omega/source/library::/omega-lib \
  apps/bench/compare/build.omg
```
