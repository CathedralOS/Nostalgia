# Adding a New Console to CathedralOS/Nostalgia

This guide is the exact plug-in checklist for migrating or authoring a console inside `CathedralOS/Nostalgia` (e.g., `genesis`, `n64`, `ps1`, `dreamcast`, `ps2`) without colliding with sibling console agents or violating [docs/dependency-rules.md](dependency-rules.md).

---

## 1. Zero-Collision Workflow

1. **Always start from latest `origin/main`** in an isolated worktree:
   ```sh
   git fetch origin main
   git worktree add -b feat/console-<name> ../wt-nostalgia-<name> origin/main
   ```
2. **Never duplicate shared infrastructure**:
   - **ISAs, chips, CoW `PageStore`, Tier 2 lifters** live in `../Silicon`.
   - **3D CAD/PCB/circuit/Studio rendering** lives in `../Fabrica`.
   - **Multi-console timing, topology, checkpoints, `.ntas` v2, and `Session`** live in `runtime/`.
   - **ROM/ZIP headers, ISO/GCM/RVZ/WBFS/NKit/CUE-BIN/GDI/CD-ROM sectors, battery/MemCard saves** live in `media/`.
   - **Pixel conversion, PPM, rational audio resampling, input packing, library scanning, OS worker pool (`CreateThread`/`pthread_create`), and Wasm HTML bundling** live in `host/`.
3. **Keep core emulation 100% pure (`reaches none`)**:
   - Zero `crashes?` and zero `Unsafe` inside `consoles/<name>/core/` and `consoles/<name>/state/`.
   - Report guest hardware faults via structured `FaultVerdict` (`runtime/machines/faults.omg`) rather than crashing the host.
4. **Update root `build.omg` last** (just before opening your PR) after rebasing on `origin/main` so parallel console agents never conflict.

---

## 2. Standard Console Room Exterior (`consoles/<name>/`)

Give every console a uniform exterior while letting internal chip rooms match real hardware:

```text
consoles/<name>/
├── build.omg          # Package `nostalgia_console_<name>` + registered test group
├── README.md          # Historical identity (e.g., Yaroze, Iris64, Katana, Deckard), specs, commands
├── PROVENANCE.md      # Source repo + exact commit SHA + migrated file summary
├── console.omg        # Clean Diablo-room facade (create, load, step_cycles, step_frame, reset, power_cycle, state_hash)
├── core/              # Hardware silicon (bus, video, audio, dma, memory, timing, tests)
├── state/             # Console-owned binary savestate codec (e.g., `NPS1ST01`, `NN64ST01`) with pre-mutation FNV-1a verify
└── hardware/          # Optional .fab circuits, PCBs, CAD enclosure, and 3D Studio mesh (zero imports from apps/ or host/)
```

### Mandatory Facade Surface (`consoles/<name>/console.omg`)
- **Clock**: expose exact rational master clock (`rate_num`, `rate_den` Hz) matching `runtime/machines/clocks.omg` (e.g., PS1 `33_868_800 / 1`, N64 `93_750_000 / 1`, Genesis NTSC `53_693_175 / 1`, Dreamcast `200_000_000 / 1`, PS2 `294_912_000 / 1`).
- **Settings Isolation**: accept ONLY `DeterministicHardwareProfile` (or console-specific deterministic hardware profile) — NEVER accept `HostPresentationSettings`.
- **Native Video/Audio**: expose the console's native pixel buffer (`Indexed8`, `Rgb555`, `Xrgb8888`, `Rgba8888`, or `Yuyv422`) and native PCM ring with zero hot-loop conversion; `host/graphics/` and `host/audio/` handle conversion at presentation time.
- **Savestates**: implement a fail-closed, pre-mutation-verified binary codec (`encode_state`, `decode_state`, `state_hash`) so `runtime/timeline/` can pack your console cleanly into whole-universe `NTST0001` checkpoints and `.ntas` v2 movies.

---

## 3. Optical & Cartridge Media Reuse

- **Cartridge consoles (`genesis`, `n64`, ...)**: add header detection to `media/cartridges/` (alongside `ines.omg`, `snes_header.omg`, `gba_header.omg`) so `host/library/` and `apps/cli/` classify your ROMs automatically.
- **CD-ROM / GD-ROM / DVD consoles (`ps1`, `dreamcast`, `ps2`)**: reuse `media/discs/formats/{cdrom,cue_bin,gdi}.omg` for 2352-byte Mode1/Mode2 Form1/Form2 XA sector decoding, MSF/LBA math, CUE sheet parsing, and Dreamcast GDI track tables.

---

## 4. Wiring Into Apps & GitHub Pages (`site/`)

Once `consoles/<name>/` passes 100% `--compare-tests` (Psi + native):

1. **Workspace manifest (`build.omg`)**: add `"consoles/<name>/core"` (if split), `"consoles/<name>"`, and `"consoles/<name>/hardware"` (if present).
2. **Headless CLI (`apps/cli/`)**: register your console in `inspect.omg` and `runner.omg` so `nostalgia inspect`, `nostalgia run --frames N --capture out.ppm`, and `nostalgia tas` work out of the box.
3. **Desktop (`apps/desktop/`)**: add a console slot adapter in `apps/desktop/sessions/` and filter pill in `apps/desktop/ui/` so games launch in both 1×1 and the live 6-viewport grid on `UniverseTime`.
4. **3D Physical Workbench (`apps/workbench/<hw_id>/`) & GitHub Pages (`site/`)**:
   - Place the thin workbench host in `apps/workbench/<hw_id>/` (e.g., `apps/workbench/scph1001/`, `apps/workbench/nus001/`, `apps/workbench/hkt3020/`), importing 3D CAD meshes downward from `consoles/<name>/hardware/` and Base64/streaming helpers from `host/web/`.
   - Bundle your standalone HTML workbench to `site/<hw_id>.html` and add one `<button class="tab" data-src="<hw_id>.html" data-id="<hw_id>" data-hint="...">...</button>` line to `site/index.html`. `.github/workflows/pages.yml` deploys `site/` automatically on merge to `main`.

---

## 5. Pre-PR Verification Checklist

Every console PR must pass all four checks before merging to `main`:

```sh
# 1. Format all created/edited .omg files
omega source format <changed_files...>

# 2. Enforce strict acyclic DAG & safety boundaries (MUST be 0 violations)
omega run tools/boundary_check/build.omg

# 3. Verify 100% Psi == Native agreement on your console tests
omega build --compare-tests consoles/<name>/build.omg

# 4. Verify your hardware/workbench packages (if present)
omega --check consoles/<name>/hardware/build.omg
```
