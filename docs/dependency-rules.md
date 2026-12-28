# Nostalgia Dependency Rules & Discoverability Architecture

Every package in `CathedralOS/Nostalgia` obeys a strict acyclic dependency DAG so builds stay fast, parallelizable, and immune to circular imports.

## 1. Top-Level Pillar DAG

Arrows point strictly downward (a package may only depend on layers below it or external CathedralOS foundations `Silicon`, `Fabrica`, `Gui`, `Vector`, `Scribe`, `Prism`):

```text
apps/{desktop, cli, bench, workbench}
   │
   ├──▶ tests/integration
   ├──▶ consoles/{nes, snes, gba, gamecube, wii, ...}
   ├──▶ host/{graphics, audio, input, library, threading, web}
   ├──▶ runtime/{sessions -> timeline -> execution -> topology -> machines}
   └──▶ media/{cartridges, discs, saves}
```

### Hard Prohibition Rules (Checked by `tools/boundary_check`)
1. **`runtime/` NEVER imports `consoles/`, `host/`, or `apps/`.**
   `runtime/` defines console-agnostic contracts, `UniverseTime`, `ClockIsland` scheduling, wire topology, tiered checkpoint envelopes, and `.ntas` timelines.
2. **`media/` NEVER imports `consoles/`, `host/`, or `apps/`.**
   `media/` represents immutable ROM images, optical disc containers, and save storage formats.
3. **`consoles/<A>/` NEVER imports `apps/` or `host/`** (except optional thin `host/graphics` pixel format constants via `runtime/machines`).
   - In particular, **`consoles/*/hardware/` MUST NEVER import `apps/workbench/`**. Reusable CAD/sculpt/CRT primitives live in `Fabrica` (or a console-local `hardware/` helper), while `apps/workbench/` composes downward onto `consoles/*/hardware/` + `host/web/`.
   - Cross-console imports between `consoles/<A>/` and `consoles/<B>/` are forbidden except where hardware is physically backward-compatible by silicon (e.g., `consoles/wii/` reusing `consoles/gamecube/` Flipper/GX/DSP silicon).
4. **`host/` NEVER imports `consoles/` or `apps/`.**
   `host/` depends only on `{omega}`, `{system}`, `runtime/machines`, `media/`, and external UI/rendering libraries (`Gui`, `Fabrica`, OS native APIs).
5. **Strict 5-Layer Acyclic DAG inside `runtime/`:**
   - Layer 0: `runtime/machines/` (depends only on `{omega}`, `Silicon/core`)
   - Layer 1: `runtime/topology/` (depends only on `runtime/machines/`)
   - Layer 2: `runtime/execution/` (depends only on `runtime/machines/`, `runtime/topology/`)
   - Layer 3: `runtime/timeline/` (depends only on `runtime/machines/`, `runtime/topology/`, `runtime/execution/`, `Silicon/memory`)
   - Layer 4: `runtime/sessions/` (depends on `runtime/{machines, topology, execution, timeline}`)
   No reverse or lateral cycles are permitted inside `runtime/`.
6. **Zero `crashes?` and zero `Unsafe` in core emulation runtimes.**
   Only `host/threading/` (OS `CreateThread`/`pthread_create` + `WaitWake` pool), `host/` OS bindings, and `apps/` may request `ForeignCodeExecution` / raw OS bindings. All `runtime/` and `consoles/*/core/` packages remain pure, crash-free Omega (`reaches none`).

## 2. Diablo-Like Discoverability Rules

- Every subsystem folder has one clear entry file named for the room (e.g., `runtime/machines/machines.omg`, `runtime/execution/execution.omg`, `consoles/gamecube/console.omg`).
- Pure catalog folders (`consoles/`, `media/discs/formats/`, `tests/`) may hold uniform peer rooms without a single driver file.
- Keep each room focused (~3–8 sibling files/sub-rooms); split crowded rooms by responsibility before they grow into flat dumps.

## 3. Uniform Console Exterior

Every console under `consoles/<console>/` exposes a consistent exterior while owning its internal hardware organization:

```text
consoles/<console>/
├── build.omg
├── README.md
├── PROVENANCE.md
├── console.omg
├── core/          # Hardware behavior, bus, video, audio, memory, timing
├── state/         # Console-owned savestate codec (plugs into runtime/timeline)
├── hardware/      # Physical .fab circuits, PCBs, 3D enclosure meshes (when present)
└── tests/         # Psi + native --compare-tests
```
