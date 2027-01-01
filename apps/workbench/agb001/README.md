# `apps/workbench/agb001` — Nintendo Game Boy Advance (`AGB-001`) Hardware & Emulation Workbench

Interactive pure-Omega Fabrica workbench composing `consoles/gba/core` (`nostalgia_gba_core`), `consoles/gba/hardware` (`nostalgia_console_gba_hardware`), `CathedralOS/Silicon`, and `CathedralOS/Fabrica`.

## Browser controls

Open [the standalone page](../../../site/agb001.html) to start the built-in drawing cartridge. Left-drag to orbit opposite the pointer, right-drag to pan and scroll to zoom. Click **Reset view** or press **Shift + R** to restore the original angle. Use the fullscreen button in the top right to zoom into the LCD. Press **Esc** to return. The fullscreen controls reappear on pointer movement or a tap.

**Load ROM** and drag-and-drop both accept local `.gba` and `.zip` files. **Settings** holds volume, battery saves, controller mapping, keyboard shortcuts and shell selection.

### Map a controller on the web or macOS

1. Open **Settings → Controls** or press **Tab** and select the gamepad. The [shared remapper](../../../host/input/remap.omg) handles both keyboard and gamepad input.
2. The default handheld layout follows the positions of the buttons. Steam Controller **B** activates handheld **A**, and **A** activates **B**. Click a control to change its binding, then press the desired input.
3. For direct Steam Controller Puck input in a browser with WebHID, open the standalone page and choose **Settings → Connect Steam Controller**. Choose the Valve gamepad collection. **Disconnect** returns control to the standard browser gamepad path. Native hosts use the system controller API.

The [browser bridge](../common/studio_bundler/nostalgia_web_bridge.js) forwards reports to the [Omega decoder](steam_controller.omg). The host retains the shared keymap across sessions. The **Post** button opens an X composer with a public link to the console or workbench. It sends no cartridge or save data.

Open **Settings → States and devices** for quick save (**F5**), quick load (**F9**) and rewind (hold **R**). **Link tabs** connects up to four players on the same browser origin. Each linked tab shows its player number and the number of connected players. The same panel provides solar and gyro sliders, device orientation input, rumble status and local BIOS controls. Drop a 16 KiB BIOS file or use **Load BIOS**. **Reset BIOS** restores the clean-room implementation.

**Workbench** opens an angled view of the running handheld. Select a part in 3D or choose its name in **Components**. Hover over a row to locate its part. The arrows fold groups, and searching includes folded parts. Click **Pull back** under the probe, press **Esc** or click empty space to return to your previous view. Selecting hardware in the workbench leaves its power and inputs alone.

Click the eye beside a component to isolate it. Click its cyan eye again to show the surrounding hardware at the same zoom. The selection, live readings and history stay active. Clicking another name keeps the current isolation setting. Clicking another eye isolates that part. **I** toggles isolation while inspecting a part, unless you mapped it to a game control or are typing in search.

The [inspection camera](inspection.omg) follows the part's mesh and shows related hardware. The cyan links indicate logical relationships between parts. They do not trace individual PCB tracks. Video RAM lives in the CPU package. The probe shows live readings for the selected hardware and a rolling history of rail load or CPU cycles normalized to 100 ms. The action beneath it changes with the selection. Choose the cartridge to eject or insert it, or a battery to remove it and test reversed polarity.

Click a face on the orientation cube to align the camera. Click an aligned face again to see its opposite. The reset and board icons sit beside the cube. Hover over the dock icons for their names. Drag **Explode** for fine control or click its label to separate or reassemble the parts. The LCD stays seated for the first 75% of the slider's travel.

**Pause** or the keyboard’s **Pause/Break** key toggles emulation. **Step** advances a single frame. Space works in search and on keyboard-focused controls. It has no global shortcut.

PCB, Fit, Logic and Power share the emulator session. Power shows the live cartridge bus, waveforms and supply readings. **Console** reassembles the handheld and restores the original camera. The transition respects the system’s reduced motion setting.

Use [#workbench](../../../site/agb001.html#workbench) to open directly in inspection mode or [#bottom](../../../site/agb001.html#bottom) to see the assembled underside. The layout follows the [hardware manual](https://www.nintendo.com/eu/media/downloads/support_1/game_boy_advance_4/GBA_Manual_UK_DE_FR.pdf#page=3). Component positions are approximate.

### Shared interaction and rendering

Start at [workbench.omg](workbench.omg) for the emulator and the shared [session state](workbench_state.omg). The [studio adapter](studio_adapter.omg) connects the handheld to the [common studio shell](../common/studio_shell/studio_shell.omg). Follow [view rendering](workbench_views.omg) for the hardware diagrams and [workbench controls](workbench_ui.omg) for the compact interface.

The [shared shell](../common/studio_shell/README.md) owns navigation, panels and dialogs. The adapter supplies console-specific actions, probes and export choices.

The macOS host [desktop.omg](desktop.omg) submits the background, opaque and translucent meshes and UI overlay through CathedralOS/Gpu to Metal. Software rendering uses the same camera and component identifiers. Desktop fullscreen fills the client area. Load a cartridge at launch with `--rom FILE.gba` or `--rom FILE.zip`. The browser supplies a file picker, audio, gamepad input, local saves, downloads and share links. Omega chooses the corresponding settings for each host.

### How Omega reaches the GPU

[wasm.omg](wasm.omg) exports the session, input, `tick`, `paint` and pointers into WebAssembly linear memory. The page calls these exports and reads the mesh, part transforms, camera uniforms and 240 × 160 BGR555 framebuffer through typed arrays. Its JavaScript host uploads the buffers to the browser's WebGPU API and runs WGSL shaders. WebGL2 and software rendering are fallbacks. Fullscreen reads the LCD buffer directly and skips rendering the shell. Keyboard, controller, audio and saves all use the same session across views.

The [Wasm entry points](wasm.omg) expose the display list, atlas and backdrop buffers. The browser reads these buffers and polls the shell for host actions.

### Check shared behavior

Build [view_check_build.omg](view_check_build.omg) for the host, then run the resulting `agb001_view_check` from the repository root. The headless checks cover the hardware audit, mesh and clearance checks, LCD, stereo limiter, and eight diagram modes. The contact sheet and UI capture are in `build/gba_v3_views/`.

To check hover feedback in the browser, sweep across **Workbench**, **Load ROM**, **Settings** and **Fullscreen display**, then move onto the console. Each button should light up in turn and fade out on exit. Repeat on **Reset view** and **Controls**. In Settings, press and release **Mute** without moving the pointer. The button should return to its hover color. Restore the original audio setting before continuing.

For a matching browser check, open the page, enter **Workbench**, search for **CPU** and select **CPU AGB (ARM7TDMI)**. Watch the cycle count change. **Pull back** restores the previous camera. With normal motion, 280 ms into the 560 ms opening transition the reveal is 0.875 and separation is 613 out of 1000. The LCD reaches the same eased fraction 215 ms into its 430 ms zoom.

### Refresh the standalone page

From the repository root, build the [shared studio bundler](../common/studio_bundler/build.omg) and run it with the new Wasm file. It inserts the handheld bridge into the Gui host and embeds the Wasm module. The bridge draws [Omega diagram commands](diagram_canvas.omg) with Scribe outlines at display resolution. It requests physical PCB pixels on demand. The browser reserves 64 MiB on first PCB use and the renderer reuses the pixels until the board, dimensions, layer mask, signal state or probe changes.

The verified build used Gui `e35b122`, Fabrica `3011f1d`, Scribe `348285c`, Vector `0ff3b90` and Silicon `f831af6`. The bundler checks its integration points and fails if a different Gui template omits one.

```text
nostalgia_studio_bundler agb001 path/to/agb001.wasm site/agb001.html
```

Check the default page, `?gpu=webgl2` and `?gpu=cpu`. In front view, drag right and down and check the power light moves in the same direction. Change the shell and volume, open the workbench, return to the console, then enter and exit fullscreen. Verify the LCD keeps a 3:2 aspect ratio in portrait and landscape and the cartridge and volume survive the switch.

### Interface font

[ui_font.omg](ui_font.omg) embeds an ASCII subset of [Inter](https://github.com/google/fonts/tree/main/ofl/inter) by The Inter Project Authors. Both hosts render a single outline per glyph. The subset includes the [SIL Open Font License 1.1](../../../site/Inter-OFL.txt) in its TrueType name table. The font loads from the application image and needs no network access.

To reproduce the subset, start with `Inter[opsz,wght].ttf` (SHA-256 `29160a80ff49ddcab2c97711247e08b1fab27a484a329ce8b813d820dc559031`). Use FontTools to set the optical size and weight, then keep the printable ASCII characters.

```text
fonttools varLib.instancer "Inter[opsz,wght].ttf" wght=520 opsz=14 -o InterMedium.ttf
fonttools subset InterMedium.ttf --unicodes=U+0020-007E --no-hinting --layout-features= --drop-tables+=GSUB,GPOS,GDEF,STAT --output-file=ui.ttf
```

Store the copyright and license from `Inter-OFL.txt` as name ID 13 (platform 1, encoding 0, language 0). Encode the resulting TrueType bytes with `\xNN` escapes in the Omega literal. The shared font buffer holds 16 KiB.

## Targets

- **Standalone Wasm `.html` Workbench** (`wasm_build.omg` -> `wasm32_freestanding`): Live WebGPU PBR 3D AGB-001 console with built-in interactive ARM32 Pixel Painting Studio cartridge, drag-and-drop `.gba` ROM loading, 3D/PCB/Fit/Logic/Power views, exploded & translucent Indigo/Glacier/Spice shells, pivoting D-pad rocker kinematics, and one-click bare-board Gerber and 3MF export.
- **Native Metal/GPU Desktop App** (`desktop_build.omg`): Hardware-accelerated macOS desktop workbench supporting up to 32 MiB `.gba` ROMs (`--rom FILE.gba`).
- **Headless Visual Regression Check** (`view_check_build.omg`): Software-rasterized multi-angle PNG verification (`agb001_front_check.png`, `agb001_iso_check.png`, `agb001_rear_check.png`).
- **Manufacturing Exporter CLI** (`export_build.omg`): Emits complete bare-board and mechanical review packs (4-layer RS-274X Gerbers, separate Excellon drill classes, KiCad 8 `.kicad_pcb`, and watertight `.3mf`/`.stl`/`.obj` shells).
