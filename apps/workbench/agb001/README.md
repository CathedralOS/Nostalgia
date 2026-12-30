# `apps/workbench/agb001` — Nintendo Game Boy Advance (`AGB-001`) Hardware & Emulation Workbench

Interactive pure-Omega Fabrica workbench composing `consoles/gba/core` (`nostalgia_gba_core`), `consoles/gba/hardware` (`nostalgia_console_gba_hardware`), `CathedralOS/Silicon`, and `CathedralOS/Fabrica`.

## Browser controls

Open [the standalone page](../../../site/agb001.html) to start the built-in drawing cartridge. Drag the handheld to rotate it, right-drag to pan and scroll to zoom. Click **Reset view** or press **Shift + R** to restore the original angle. Use the fullscreen button in the top right to zoom into the LCD. Press **Esc** to return. The fullscreen controls reappear on pointer movement or a tap.

**Load ROM** and drag-and-drop both accept local `.gba` and `.zip` files. **Settings** holds volume, battery saves, controller mapping, keyboard shortcuts and shell selection.

### Map a controller on the web or macOS

1. In Chrome or Edge, open **Settings → Controller → Connect Steam Controller**, select the Steam Controller and approve the browser prompt. Wake the controller if the receiver is idle. **Settings → Controller → Disconnect** stops the direct connection.
2. If your controller already appears as a gamepad, select **Steam Controller** under **Settings → Controller**. **Auto** selects that profile when the host identifies the device. Steam Input can also present a generic gamepad.
3. Select a handheld control, then press a button or move a stick. Reusing a primary input swaps the two bindings. **Esc** cancels capture. Press buttons to see the mapped actions light up without sending them to the game. Increase **Dead zone** if the stick drifts.
4. Close settings to play. Release held controls before using them in the game. **Reset profile** restores only the selected layout.

The Steam profile follows the positions on the handheld. Press the controller’s **B** for handheld **A**, and **A** for handheld **B**. **X** and **Y** are free for remapping. The left stick mirrors the directional pad and the triggers mirror the bumpers until those bindings are reassigned. The default dead zone is 20% for Steam Controller and 35% for Standard. Each host saves its own profiles.

[controller.omg](controller.omg) owns capture, profiles, dead zones and mapping. [steam_controller.omg](steam_controller.omg) decodes Valve’s 2026 controller reports, including grip and trackpad clicks. The browser reads the vendor gamepad collection through WebHID with user permission and sends no commands to the device. It also supports standard gamepads through the Gamepad API. [controller_macos.omg](controller_macos.omg) supplies standard inputs from GCExtendedGamepad on macOS.

Open **Settings → Saves and devices** for battery save import and export, quick save (**F5**), quick load (**F9**) and rewind (hold **R**). **Link tabs** connects up to four players on the same browser origin. Each linked tab shows its player number and the number of connected players. The same panel provides solar and gyro sliders, device orientation input, rumble status and local BIOS controls. Drop a 16 KiB BIOS file or use **Load BIOS**. **Reset BIOS** restores the clean-room implementation.

**Workbench** opens an angled view of the running handheld. Search the component list (under **Parts** on small screens), fold a group with its arrow, or select a part to fly in and inspect its live readings. The activity graph shows cartridge ROM reads normalized to 100 ms. **Pull back** returns to the overview. The screen stays aligned through 75% on **Explode**. Slide farther to separate the lens and LCD, or choose **Assemble** and **Bottom** to inspect the power switch, headphone jack and volume wheel.

**Pause** or the keyboard’s **Pause/Break** key toggles emulation. **Step** advances a single frame. Space works in search and on keyboard-focused controls. It has no global shortcut.

PCB, Fit, Logic and Power share the emulator session. Power shows the live cartridge bus, waveforms and supply readings. **Console** reassembles the handheld and restores the original camera. The transition respects the system’s reduced motion setting.

Use [#workbench](../../../site/agb001.html#workbench) to open directly in inspection mode or [#bottom](../../../site/agb001.html#bottom) to see the assembled underside. The layout follows the [hardware manual](https://www.nintendo.com/eu/media/downloads/support_1/game_boy_advance_4/GBA_Manual_UK_DE_FR.pdf#page=3). Component positions are approximate.

### Shared interaction and rendering

[workbench.omg](workbench.omg) runs the emulator and compact workbench. Both hosts share [session state](workbench_state.omg), the [studio commands](studio_input.omg), [live inspector](studio_inspector.omg) and [viewport renderer](studio_views.omg). [motion.omg](motion.omg) drives assembly, part focus, pull-back and LCD zoom from elapsed milliseconds. [layout.omg](layout.omg) fits the handheld and positions the camera as the inspector opens. [scenery.omg](scenery.omg) renders the landscape, wordmark and full-screen LCD. The display clock advances these transitions independently of the emulated frame rate, including while paused.

[studio.omg](studio.omg) lays out the console, workbench, component list, live probe, Settings, shortcuts, and Export. Each control emits artwork and a matching input target. Both hosts use the same target list and activation handler. [diagrams.omg](diagrams.omg), [signal_scope.omg](signal_scope.omg), and [bus_detail.omg](bus_detail.omg) use the same [drawing commands](diagram_canvas.omg) for the PCB, Fit, Logic and Power screens. **Bus & RTL** opens the connector and cartridge detail view. **Export** groups the four printable parts and the two Gerber downloads separately.

The macOS host [desktop.omg](desktop.omg) submits the background, opaque and translucent meshes and UI overlay through CathedralOS/Gpu to Metal. Software rendering uses the same camera and component identifiers. Desktop fullscreen fills the client area. Load a cartridge at launch with `--rom FILE.gba` or `--rom FILE.zip`. The browser supplies a file picker, audio, gamepad input, local saves, downloads and share links. Omega chooses the corresponding settings for each host.

### How Omega reaches the GPU

[wasm.omg](wasm.omg) exports the session, input, `tick`, `paint` and pointers into WebAssembly linear memory. The page calls these exports and reads the mesh, part transforms, camera uniforms and 240 × 160 BGR555 framebuffer through typed arrays. Its JavaScript host uploads the buffers to the browser's WebGPU API and runs WGSL shaders. WebGL2 and software rendering are fallbacks. Fullscreen reads the LCD buffer directly and skips rendering the shell. Keyboard, controller, audio and saves all use the same session across views.

The browser replays `studio_overlay` and `studio_diagram` on device-resolution canvases. `studio_outline` returns Scribe glyph outlines and [console icon paths](console_icons.omg) in 26.6 fixed-point coordinates. The browser caches them as local `Path2D` objects. `studio_targets` supplies rectangles, names, roles and values for transparent HTML controls so keyboard focus, screen readers, ranges and text entry work with the browser. `studio_activate` handles the selected target in Omega and returns any required browser operation for the same user gesture.

The browser sizes the overlay and workbench diagrams from the physical content box. Where the browser only reports CSS pixels, it scales the fractional bounds before rounding each edge. Positions stay in logical pixels for input. The renderer aligns text runs to physical pixels and keeps the spacing within each run at Scribe’s full precision. The emulator LCD and pixel-art backdrop have separate resolutions.

PCB and Fit use the same drawing commands in Overview and Detail. [Board information](board_information.omg) supplies the live probe, layer legend and design-rule count. Only the copper, substrate and components use a software surface. The browser reserves a reusable 64 MiB surface on first PCB use and copies its rendered region directly to the canvas at display resolution, up to 16 megapixels and 8192 pixels per side. Changing a layer, board, probe, signal or viewport invalidates the cached pixels. The frame counter can update independently.

### Interface font

[ui_font.omg](ui_font.omg) embeds an ASCII subset of [Inter](https://github.com/google/fonts/tree/main/ofl/inter) by The Inter Project Authors. Both hosts render a single outline per glyph. The subset includes the [SIL Open Font License 1.1](../../../site/Inter-OFL.txt) in its TrueType name table. The font loads from the application image and needs no network access.

To reproduce the subset, start with `Inter[opsz,wght].ttf` (SHA-256 `29160a80ff49ddcab2c97711247e08b1fab27a484a329ce8b813d820dc559031`). Use FontTools to set the optical size and weight, then keep the printable ASCII characters.

```text
fonttools varLib.instancer "Inter[opsz,wght].ttf" wght=520 opsz=14 -o InterMedium.ttf
fonttools subset InterMedium.ttf --unicodes=U+0020-007E --no-hinting --layout-features= --drop-tables+=GSUB,GPOS,GDEF,STAT --output-file=ui.ttf
```

Store the copyright and license from `Inter-OFL.txt` as name ID 13 (platform 1, encoding 0, language 0). Encode the resulting TrueType bytes with `\xNN` escapes in the Omega literal. The shared font buffer holds 16 KiB.

### Check shared behavior

Build [view_check_build.omg](view_check_build.omg) for the host, then run the resulting `agb001_view_check` from the repository root. The headless checks cover the workbench button, search, camera focus, all five studio views, the live CPU and VRAM readings and fullscreen. They save `build/agb001_console_check.png` and `build/agb001_studio_check.png` alongside the model snapshots.

The same check swaps two small synthetic cartridges with different instructions at the same address. Each boot advances the console cache epoch so the next cached frame discards decoded instructions from the previous cartridge. The workbench also discards pending PCM on load and suppresses new audio on a CPU fault. Its stereo limiter reduces blocks above a peak of 6,144 or a mean absolute sample value of 1,536 in signed 16-bit PCM. The checks exercise normal samples, sustained noise, recovery and a full-scale transient without opening an audio device.

To check hover feedback in the browser, sweep across **Workbench**, **Load ROM**, **Settings** and **Fullscreen display**, then move onto the console. Each button should light up in turn and fade out on exit. Repeat on **Reset view** and **Controls**. In Settings, press and release **Mute** without moving the pointer. The button should return to its hover color. Restore the original audio setting before continuing.

For a matching browser check, open the page, enter **Workbench**, search for **CPU** and select **CPU AGB (ARM7TDMI)**. Watch the cycle count change. **Pull back** restores the previous camera. With normal motion, 280 ms into the 560 ms opening transition the reveal is 0.875 and separation is 613 out of 1000. The LCD reaches the same eased fraction 215 ms into its 430 ms zoom.

### Refresh the standalone page

From the repository root, run the [handheld bundler](../handheld_bundler/bundle_html.omg) with the new Wasm file. The default AGB-001 template is the checked-in page. The bundler replaces only its embedded module, so the result still works offline. An explicit fourth argument selects the generic Fabrica template instead.

```text
nostalgia_handheld_bundler agb001 path/to/agb001.wasm site/agb001.html
```

Check the default page, `?gpu=webgl2` and `?gpu=cpu`. In front view, drag right and down and check the power light moves in the same direction. Change the shell and volume, open the workbench, return to the console, then enter and exit fullscreen. Verify the LCD keeps a 3:2 aspect ratio in portrait and landscape and the cartridge and volume survive the switch.

## Targets

- **Standalone Wasm `.html` Workbench** (`wasm_build.omg` -> `wasm32_freestanding`): Live WebGPU PBR 3D AGB-001 console with built-in interactive ARM32 Pixel Painting Studio cartridge, drag-and-drop `.gba` ROM loading, 3D/PCB/Fit/Logic/Power views, exploded & translucent Indigo/Glacier/Spice shells, pivoting D-pad rocker kinematics, and one-click JLCPCB/3MF export.
- **Native Metal/GPU Desktop App** (`desktop_build.omg`): Hardware-accelerated macOS desktop workbench supporting up to 32 MiB `.gba` ROMs (`--rom FILE.gba`).
- **Headless Visual Regression Check** (`view_check_build.omg`): Software-rasterized multi-angle PNG verification (`agb001_front_check.png`, `agb001_iso_check.png`, `agb001_rear_check.png`).
- **Manufacturing Exporter CLI** (`export_build.omg`): Emits complete JLCPCB manufacturing packs (4-layer RS-274X Gerbers, Excellon drill, BOM, CPL, KiCad 8 `.kicad_pcb`, and watertight `.3mf`/`.stl`/`.obj` shells).
