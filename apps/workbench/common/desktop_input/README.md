# `nostalgia_desktop_input`

Shared pure-Omega desktop input package for native Nostalgia hardware workbench hosts (`nes001`, `sns001`, `nus001`, and sibling desktop hosts).

## Responsibilities
- **`usb_hid_to_nostalgia_key(usage: u32, shift_held: bool8) -> u32`**: Canonical USB-HID Usage Page `0x07` scancode to Nostalgia virtual keycode translation covering letters (`A`–`Z`), digits (`0`–`9`), arrows, `Enter`, `Esc`, `Backspace`, `Tab`, `Space`, punctuation, `F1`–`F12` (including `F5`/`F9`), `Pause`, and modifier keys (`Shift`/`Ctrl`/`Alt`).
- **`init_desktop_gamepads` / `poll_desktop_gamepads`**: Thin wrapper over `{nostalgia_host_input_macos}` (`host/input/macos/`) so desktop hosts inherit Mach-O `GameController.framework` Objective-C bindings without repeating `Build::bind_native` declarations.
