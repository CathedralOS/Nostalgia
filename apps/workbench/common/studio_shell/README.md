# `apps/workbench/common/studio_shell` — Unified Pure-Omega Nostalgia Studio Shell

Shared two-mode (`Console Hero` <-> `Hardware Workbench`) UI shell built directly on `CathedralOS/Gui` (`core/` + `scene/` + `backends/{software,gpu,web}`) and consumed by all 12 Nostalgia console workbenches.

## Choose the glyph atlas

[`init`](studio_shell.omg) clears and exposes Gui’s standard 512 × 512 RGBA8 atlas. The rest of the backing array is scratch. Use `init_tall_atlas` for the [AGB font](../../agb001/workbench_state.omg) or another face requiring more shelves. It clears all 512 × 2048 pixels while retaining the rasterizer’s 512-pixel row. Select the extent during initialization. Only the reported width and height contain valid pixels for sampling or upload. [Tests](tests.omg) prefill both sides of the default boundary.

## Discoverability Map

- [studio_shell.omg](studio_shell.omg) — **Entry point**: owns initialization, spring tick including suppression of hidden outliner pulses, pointer/wheel/keyboard routing, night-sky backdrop toggle, and 3-phase `emit_frame`.
- [types.omg](types.omg) — Console-agnostic `ConsoleProfile`, `ShellFinish`, `DisplayProfile`, `StudioFrameInput`, `StudioActionBatch`, `StudioState`, and `StudioBuffers`.
- [text_format.omg](text_format.omg) — Safe text measurement, clipping-aware truncation, numeric formatting, brand emblem, and twilight pill button drawing.
- `scenery/`
  - [night_sky.omg](scenery/night_sky.omg) — Procedural 320×200 RGBA8 pixel-art twilight sky, crescent moon, mountains, and lake reflection.
- `chrome/`
  - [console_hero.omg](chrome/console_hero.omg) — Default Console Hero floating top bar, bottom interaction hints, and `Powered by Omega` credit.
  - [workbench_bar.omg](chrome/workbench_bar.omg) — Workbench top frosted-glass bar (view tabs, telemetry pill, Console/Load/Export/Settings/Fullscreen/Rail controls).
  - [tool_dock.omg](chrome/tool_dock.omg) — Bottom 3D dock (`Pause`, `Step`, `Power`, `Cutaway`, fixed-label `Explode`, `X-Ray`, live-swatch `Shell` trigger, `Screen` trigger), sliders tray, and camera presets.
- `panels/`
  - [outliner_rail.omg](panels/outliner_rail.omg) — Collapsible spring-animated right rail with live case-insensitive Outliner search (`Gui/core/text_input`), snapped row list, hardware probe table, and contextual actions.
  - [isolation_eye.omg](panels/isolation_eye.omg) draws the isolation control beside each component in the 3D view.
  - [pickers.omg](panels/pickers.omg) — Anchored frosted-glass **Shell Finish** swatch picker and **Display Profile** picker popovers (`Gui/core/layout::place_overlay`).
  - [input_hud.omg](panels/input_hud.omg) shows live keyboard and gamepad input. [remap.omg](../../../../host/input/remap.omg) owns the bindings.
- `modals/`
  - [settings_modal.omg](modals/settings_modal.omg) — Volume/Mute, saves, controls/devices links, shell/display shortcuts, front view, mode switch, and exports.
  - [devices_modal.omg](modals/devices_modal.omg) — Quick Save/Load, Rewind, Link Tabs, Rumble, Boktai Solar, WarioWare Gyro, and local BIOS controls.
  - [export_modal.omg](modals/export_modal.omg) — Grouped `.3mf` shell and Gerber `.zip` PCB download actions.
