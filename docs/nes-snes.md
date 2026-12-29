# NES and SNES in Nostalgia

Run commands from the Nostalgia root with Omega 0.1.0 (`dc282c62`) on PATH and [Silicon](https://github.com/CathedralOS/Silicon/tree/7d287f032fcc31397730f485e9665bfe1ada4849) beside Nostalgia. Use a separate build directory per product. Windows adds `.exe` to the output. Bring your own cartridge images. Keep ROMs, firmware, saves and captures outside Git.

| Purpose | NES | SNES |
|---|---|---|
| Player, supported media and controls | [Studio and headless engine](nes/README.md) | [Desktop and headless player](snes/README.md) |
| Single-process worker pool, SDL2 wall, controls and audit | [NES fleet](../apps/nes/fleet/README.md) | [SNES fleet](../apps/snes/fleet/README.md) |
| Historical performance measurements | [NES](../apps/nes/fleet/PERFORMANCE.md) | [SNES](../apps/snes/fleet/PERFORMANCE.md) |
| Verification records | [NES](nes/VERIFICATION.md) | [SNES](snes/VERIFICATION.md) |
| Input tapes and diagnostic programs | [NES tests](../tests/nes) | [SNES tests](../tests/snes) |
| Hardware workbench | [NES-001](../apps/workbench/nes001) | [SNS-001](../apps/workbench/sns001) |

## Run a fleet

Each example runs four independent boards with two rendered pictures and one frame or field between synchronization points. Replace the sample cartridge paths with your own. For the interactive grid, make SDL2 available to the executable.

```sh
omega build --offline --build-dir build/nes/fleet apps/nes/fleet/build.omg
build/nes/fleet/omega-program 4 120 4 --run 1 tests/nes/fleet/run.pads --render 2 game.nes
omega build --offline --build-dir build/snes/fleet apps/snes/fleet/build.omg
build/snes/fleet/omega-program 4 120 4 1 --render 2 tests/snes/island.sgc game.sfc

omega build --offline --build-dir build/nes/wall apps/nes/wall/build.omg
build/nes/wall/omega-program 32 32 0 game.nes
omega build --offline --build-dir build/snes/wall apps/snes/wall/build.omg
build/snes/wall/omega-program 32 32 0 game.sfc
```

The specialized runners share the existing `consoles/<system>/core` implementations. Replay and checkpoint logic lives under `consoles/<system>/lab`. File access, workers, input and presentation live under `apps/<system>`. The shared desktop and mixed-system session tests retain their existing entry points. The root build plan lists workspace members. Pass a product's own build plan to Omega.

## Import record

The import combines GameCom [abff70e](https://github.com/CathedralOS/GameCom/commit/abff70ec47956530d0e2c957935a16169e4c05d2) and SuperGameCom [42584b0](https://github.com/CathedralOS/SuperGameCom/commit/42584b06e49f92c0d980686bb2ead7fbf6ba96f8) with local fleet work based on `5ee1c18` and `cd58b69`. No checkout of either former repository is required. The test trees include 15 GCM movies, four pad scripts, the rewind list and 87 SGC tapes. The guides retain previous experiments, their prerequisite data and their original limitations.

The NES make targets run as `make -f apps/nes/Makefile TARGET`. The optional [signal harness](../tests/nes/physical/README.md) uses historical Fabrica revisions. The [SNES circuit comparison](../consoles/snes/hardware/README.md) generates a local Omega module from the tracked netlist before building the bench. Each hardware workbench has separate `desktop`, `view_check`, `wasm` and `bundle_html` build plans. They depend on sibling graphics and CAD projects. The desktop plans also require Gpu.

## Verification at import

- On Windows x86-64, 307 Psi/native test comparisons passed across both cores, console facades, labs, hosts, the SNES desktop and hardware package, and the pinned NES physical and layout packages.
- Both fleet, headless, audit and wall programs built. Both control replays passed. Short runs completed with 32 offscreen pictures and 128 headless instances per console. These checks establish execution and input routing. They do not measure sustained visible or headless real-time capacity.
- Serial and parallel replay agreed for Contra, Castlevania III, Super Mario World and Star Fox. Two NES movie digests matched. Gameplay accuracy requires separate evidence.
- The existing `tests/fleet_cartridge` program passed with `--no-opt` for this SDK. Its optimized Windows build encountered an unsupported control-flow lowering. The NES Studio, platform-specific probes and both HTML bundlers were cross-built only.
- The optional EDA and workbench render paths remain unverified. Fabrica `755d45e` lacks required modules. With `35bab07`, this SDK could not resolve newer helpers in Fabrica. The historical NES PCB test at `61774e2` also needs newer library functions. The emulator builds above do not require these packages.
