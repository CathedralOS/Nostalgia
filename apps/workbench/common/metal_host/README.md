# `nostalgia_metal_host`

Shared Pure-Omega Apple Metal + GUI2 Dual-Kawase desktop host layer for Nostalgia hardware workbenches (`agb001`, `ags101`, `cgb001`).

## Modules

- [`metal_host.omg`](metal_host.omg): `MetalHostState`, Metal device/surface/offscreen lifecycle (`init_metal_host`, `init_offscreen_metal_host`, `close_metal_host`, `resize_metal_surface`), 3D/2D backdrop & Dual-Kawase frosted-glass blur passes (`render_metal_3d_backdrop`, `render_metal_2d_backdrop`), swapchain/offscreen UI presentation (`present_metal_ui_frame`, `render_offscreen_metal_ui_and_readback`), and window dimension / overlay helpers.
- [`screenshot.omg`](screenshot.omg): Canonical PPM P6 screenshot export built on `{nostalgia_host_graphics}/ppm.omg` (`write_ppm_from_bgra8`, `write_ppm_from_rgba8`), file read/write helpers (`read_file_into_slice`, `write_file_bytes`, `write_export_buffer`), and pure BGRA8/RGBA8/RGB32 conversion helpers (`convert_bgra8_to_rgba8`, `convert_rgba8_to_bgra8`, `pack_rgba8_to_rgb32`).
- [`cli_args.omg`](cli_args.omg): Shared desktop CLI argument parser supporting `--rom`, `--snapshot-metal`, `--snapshot-input-hud`, `--screenshot`, `--frames`, `--workbench`, `--explode`, and `--view`.

## Authority Isolation

All native presentation, Metal FFI (`ForeignCodeExecution`), filesystem, and CLI argument authorities are explicitly declared in `build.omg` and scoped cleanly inside this package so console cores and shared runtime packages remain `reaches none`.
