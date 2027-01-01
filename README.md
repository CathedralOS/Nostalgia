# Nostalgia

**Nostalgia** is a unified, hardware-faithful, proof-checked retro console emulation suite written in **Omega**, targeting Gen III–VII hardware (NES, SNES, Genesis, N64, GBA, PS1, PS2, Dreamcast, GameCube, and Wii) inside one coherent architecture.

## Core Design Principles

1. **A `Session` of independently executing or physically coupled `Machine`s.**
   Playing a single cartridge, running 1,024 concurrent NES/SNES instances across a worker pool, or linking four GBAs to a GameCube over JOYBUS cables while swapping memory cards mid-run are all ordinary configurations of the same `Session` runtime.
2. **One `UniverseTime` (`u128` picoseconds), exact rational crystal clocks.**
   Every console advances via an exact integer Bresenham accumulator (`rate_num / rate_den`), guaranteeing zero float drift across mismatched hardware refresh rates (60.0988 Hz NES, 59.7275 Hz GBA, 59.9400 Hz GC/SNES, 50.0000 Hz PAL) while keeping zero abstraction overhead inside CPU hot loops.
3. **Strict type-level settings isolation.**
   `DeterministicHardwareProfile` is embedded and hashed inside every `.ntas` replay; `HostPresentationSettings` never enters simulation cores.
4. **Zero `crashes?` in core emulation runtimes.**
   Guest MMU violations, illegal opcodes, and bus faults surface as structured `FaultVerdict` values without bringing down the host or sibling consoles in the session.
5. **Diablo-like discoverability & strict acyclic DAG.**
   Five top-level pillars — each answering one question — enforced by [docs/dependency-rules.md](docs/dependency-rules.md).

## Repository Map

| Directory | Question | Contents |
|---|---|---|
| [consoles](consoles/README.md) | What machine are we emulating? | Board entry points, bus maps and device guides for all 13 consoles |
| `runtime/` | How do we execute and coordinate machines? | Strict 5-layer DAG: `machines/` -> `topology/` -> `execution/` -> `timeline/` -> `sessions/` |
| `media/` | What content can we load and interpret? | `cartridges/`, `discs/`, `saves/` |
| [host](host/README.md) | How do we interact with the real computer? | Media access, presentation, input and execution services |
| `apps/` | What does the user actually run? | [CLI runners](apps/cli/runners/README.md), [benchmarks](apps/bench/suites/README.md), [NES](apps/nes/boards/README.md) and [SNES](apps/snes/boards/README.md) board runners, [multigrid](apps/multigrid/README.md), desktop and workbench |
| [tools](tools/README.md) | How do we investigate a regression? | Dependency checks, source review, replay, performance and hardware tools |
| `tests/` | How do we prove cross-system correctness? | `integration/`, `boundary/` |
| `docs/` | How are boundaries and clocks specified? | `dependency-rules.md`, `universe-time.md` |

## External Foundational Repositories

Nostalgia keeps foundational infrastructure in sibling CathedralOS repositories rather than duplicating them:
- **`../Silicon`**: Processor ISAs (`mos`, `wdc65816`, `spc700`, `gsu`, `mips`, `arm`, `ppc`, `upd96050`, `hg51b`), CoW `PageStore`, interconnects, and Tier 2 lifting.
- **`../Fabrica`**: Physical PCB/CAD engineering, 3D Studio rendering, and hardware circuit simulation.
- **`../Gui` / `../Vector` / `../Scribe`**: Desktop windowing, immediate-mode UI, and vector graphics.

## Optical media development

The [Windows CHD probe](apps/chd_probe/README.md) reads PS2 and Dreamcast boot files. The [Dreamcast runner](consoles/dreamcast/README.md) steps the SH-4 and reports where execution stops. The [PS2 board](consoles/ps2/README.md) supports direct ELF entry and a separate [EE firmware reset probe](apps/ps2_rom_probe/README.md). The [Xbox media package](media/xbox/README.md) inspects original Xbox partitions and Xbox 360 XGD2 and XGD3 discs. The [Xbox 360 board](consoles/xbox360/README.md) runs flat and plaintext homebrew XEX2 guests with floating point, VMX and Xenon VMX128 and supports deterministic replay. Commercial Xbox 360 games are supported for metadata inspection only.

## NES and SNES

See the [NES and SNES guide](docs/nes-snes.md) for the players, single-process fleets, SDL2 grids, replay suites, hardware workbenches and migration checks.

## Historical Project Provenance

Each console room preserves its exact source repository and import commit in `consoles/<console>/PROVENANCE.md`:
- `consoles/nes/` — from `CathedralOS/GameCom`
- `consoles/snes/` — from `CathedralOS/SuperGameCom`
- `consoles/n64/` — from `CathedralOS/Iris64`
- `consoles/gba/` — from `CathedralOS/Atlantis`
- `consoles/ps1/` — from `CathedralOS/Yaroze`
- `consoles/gamecube/` & `consoles/wii/` — from `CathedralOS/Starlet`
