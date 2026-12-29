# Nostalgia Desktop (`apps/desktop/`)

Unified multi-console desktop application (`nostalgia_desktop`) for **CathedralOS/Nostalgia**, running all 5 Milestone-1 consoles (**NES**, **SNES**, **GBA**, **GameCube**, **Wii**) inside one docked studio built on `{gui}`, `{window}`, and `{audio}`.

## Room Map

- **`main.omg`**: Slim CLI & interactive desktop coordinator (OS demand-paged virtual memory allocation, native `{window}` loop, 48 kHz `{audio}` PCM output, config persistence).
- **`app_state.omg`**: CLI options, desktop runtime state, `{window}` surface presentation, 60 FPS pacing, and keyboard/mouse event routing.
- **`desktop_io.omg`**: Bounded byte/number utilities, file I/O, recursive multi-console ROM/disc directory scanner feeding `host/library::LibraryCatalog`, and `DesktopPagePool` OS virtual-memory allocations.
- **`config/`**:
  - `config.omg`: Strict type-level separation between `DeterministicHardwareProfile` (console kind, region, silicon revision, crystal ppm trim, initial RTC, RAM seed, flags, verified FNV-1a hash — per-GameID overrides & `.ntas` lock) and `DesktopHostConfig` / `HostPresentationSettings` (scale, aspect ratio, audio volume, vsync, fast-forward %, theme, scan directories — never passed to simulation cores).
  - `persistence.omg`: Pure `reaches none` key=value text serializer/parser + file load/save.
- **`sessions/`**:
  - `sessions.omg`: Unified multi-console `DesktopSessionManager` wrapping `runtime/sessions::Session` + all 5 consoles (`NES`, `SNES`, `GBA`, `GameCube`, `Wii`), `.zip`/cartridge/disc loaders, `host/input::PadState` mapping, and `host/audio::RationalResampler` + `StereoRingBuffer`.
  - `multi_grid.omg`: Live 1×1, 2×2, and 3×2 (up to 6 mixed consoles stepping together on ONE `UniverseTime`) RGBA8 framebuffer conversion via `host/graphics`.
  - `savestates.omg`: `F1`–`F4` savestate bank (`NTST0001` whole-universe envelope + native `NNESST01`, `NSNSST01`, `NGBAST01`, `SGCST001`, `SWIST001`) + whole-universe `RewindRing` restoration.
- **`tas/`**:
  - `tas.omg`: `.ntas` v2 (`NTAS0002`) recording, `ColdBoot` & `FromSavestate` playback, deterministic hardware profile lock, and physical event timeline editor (controller plug/unplug, MemCard pull/insert/swap, disc cover open/close, power cycle).
- **`ui/`**:
  - `ui.omg`: Docked multi-panel shell using `{gui}/ui.omg` (`Rect`, `Layout`, `Ui`, `Slot`, `Input`, `Response`), top toolbar (All/NES/SNES/GBA/GC/Wii filter pills, Play/Pause, Reset, Power Cycle, Grid 1×1/2×2/3×2, Rewind, F1–F4, TAS, Settings), and bottom status bar.
  - `library_panel.omg`: Left dock multi-console Game Library browser.
  - `viewport_grid.omg`: Center viewport live 1×1 / 2×2 / 3×2 RGBA8 framebuffer canvas + software 5×7 font/panel primitives.
  - `settings_panel.omg`: Right dock Session Inspector (`UniverseTime`, `ClockIslands`, FPS/cycles) + Hardware Profile vs Presentation Settings.
  - `tas_panel.omg`: Right/bottom dock TAS Studio status, lock indicator, physical event toggles, and event timeline list.
- **`tests/`**:
  - `tests.omg`: Automated test suite (`NostalgiaDesktopTests::run`).

## Hotkeys

- `Space`: Play / Pause
- `F1`–`F4`: Select savestate slot (`Shift+F1..F4` or `F5`: Save, `F6`: Load)
- `Backspace`: Rewind whole universe to previous checkpoint
- `1`–`6`: Focus viewport tile in 2×2 / 3×2 multi-console grid
- `F9` / `F10`: Toggle `.ntas` v2 recording / playback
- `Tab`: Toggle Fast-Forward
- `Esc`: Return to library / quit

## Build & Verify

```powershell
omega run tools/boundary_check/build.omg
omega build --tests apps/desktop/build.omg
omega build --build-dir build/desktop apps/desktop/build.omg
```
