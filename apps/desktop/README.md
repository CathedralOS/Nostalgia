# Nostalgia Desktop (`apps/desktop/`)

Unified multi-console desktop application (`nostalgia_desktop`) for **CathedralOS/Nostalgia**, running all consoles (**NES**, **SNES**, **N64**, **GBA**, **PS1**, **GameCube**, **Wii**) inside one docked studio built on `{gui}`, `{window}`, Apple Metal, and 48 kHz `{audio}` with lazy per-session virtual-memory allocation.

## Room Map

- **`main.omg`**: Slim unified desktop entry point opening ONE lightweight `DesktopHost` (~8.9 MiB UI/viewport buffers, zero upfront console RAM) and dispatching every console lazily through `session_trampoline`.
- **`session_host.omg`**: Shared desktop host buffers (`DesktopHostBuffers`), unified `SessionTarget` classifier/trampoline types, shared workspace render+present, 48 kHz `{audio}` PCM flush, and file-drop/dialog polling.
- **`app_state.omg`**: CLI options, desktop runtime state, `{window}` surface presentation, NTSC/PAL frame pacing, and keyboard/mouse/gamepad event routing.
- **`desktop_io.omg`**: Bounded byte/number utilities, file I/O, recursive multi-console ROM/disc directory scanner feeding `host/library::LibraryCatalog`, and lazy `LegacyGridPool` OS virtual-memory allocations.
- **`config/`**:
  - `config.omg`: Strict type-level separation between `DeterministicHardwareProfile` and `DesktopHostConfig` / `HostPresentationSettings` (including persisted N64 4-player remap & per-port Pak settings).
  - `persistence.omg`: Pure `reaches none` key=value text serializer/parser + file load/save.
- **`sessions/`**:
  - `sessions.omg`: Unified multi-console `DesktopSessionManager` wrapping `runtime/sessions::Session`, console stepping adapters, `host/input` mapping, and `host/audio::RationalResampler` + `StereoRingBuffer`.
  - `n64_session.omg`: Lazy per-session N64 runner wired to `host/saves/media_store.omg`, `sessions/n64_rewind.omg` (`runtime/timeline/delta_rewind.omg`), `host/input/remap.omg`, Metal Level-2 RDP Compute-Silicon (1x/2x/4x HD), `--tier2`, and live `NUS-019` Transfer Pak.
  - `ps1_session.omg`: Lazy per-session PS1 Single + 6-Console Live Universe runner with zero-copy `mmap` `.chd`/`.cue`/`.bin`/`.psx`, live `F11` disc swap, `.mcr` hot-load, Metal L2 + PGXP, and `ps1_rewind.omg`.
  - `legacy_grid_session.omg`: Lazy per-session runner for NES / SNES / GBA / GameCube / Wii single-console sessions and mixed Multi-Console Grids (`--grid-6`, `--grid-4`, `--grid-gc-gba`).
  - `n64_rewind.omg` & `ps1_rewind.omg`: Console adapters onto shared `runtime/timeline/delta_rewind.omg`.
  - `n64_saves.omg`: Thin N64 cartridge/MemPak/Transfer Pak save adapter onto shared `host/saves/media_store.omg`.
  - `multi_grid.omg` & `savestates.omg`: Multi-viewport RGBA8 composition and `NTST0001` savestate bank.
- **`tas/`**: `.ntas` v2 (`NTAS0002`) recording, playback, and physical event timeline.
- **`ui/`**: Docked `{gui}` panels (`ui.omg`, `library_panel.omg`, `viewport_grid.omg`, `settings_panel.omg`, `tas_panel.omg`).
- **`tests/`**: Automated pure test suite (`NostalgiaDesktopTests::run`).

## Build & Verify

```zsh
./tools/boundary_check/build/nostalgia_boundary_check
omega build --tests apps/desktop/build.omg
omega build --build-dir build/desktop apps/desktop/build.omg
./build/desktop/nostalgia_desktop --verify-n64-saves
```
