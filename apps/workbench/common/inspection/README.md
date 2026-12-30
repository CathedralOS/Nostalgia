# Shared Hardware Inspection Primitives (`nostalgia_workbench_inspection`)

Console-agnostic, pure-Omega (`reaches none`, zero `unsafe`, zero `crashes?`) drawing and plotting primitives for Nostalgia hardware workbenches (`agb001`, `ags101`, `cgb001`, and home consoles).

## Package Entry Points

- [inspection.omg](inspection.omg): Room facade re-exporting the core canvas types (`Mark`, `Hit`, `Canvas`) and shared inspector palette constants.
- [diagram_canvas.omg](diagram_canvas.omg): Host-independent 80-byte command buffer (`Canvas`), hit-testing (`target`, `hit`), inspector cards/panels/badges, orthogonal bus wires (`bus_wire`), decimal/hex/millimeter formatters (`append_str`, `append_u64`, `number`, `hex`, `millimeters`, `measurement_row`), native Scribe replay (`draw_native`), and vector glyph edge extraction (`text_edges`) for Web/Wasm hosts.
- [signal_scope.omg](signal_scope.omg): Logic-analyzer and oscilloscope plotting primitives (`channel_color`, `draw_grid`, `plot_trace_samples`, `draw_trace_channels`, `draw_trigger_cursor`, `timing_panel`, `timing`), adaptive 1- or 2-column register/telemetry tables (`draw_register_row`, `draw_register_table`), and interactive edge-connector contact pin rendering (`draw_connector_pin`).

## Record Contract

`Mark` preserves an exact 80-byte record layout shared between native Scribe replay and browser Wasm hosts:

- `kind == 0`: Filled rounded rectangle (`size` is corner radius).
- `kind == 1..4`: Text label (`size` is font pixel size; `width > 0` centers inside the rectangle, `width == 0` aligns at baseline `(x, y)`).
- `kind == 5`: Physical-pixel PCB surface reservation (`board_pixels`).

## Adopting in a Console Workbench

1. Add `../common/inspection` to your console workbench build manifest (`wasm_build.omg`, `desktop_build.omg`, `view_check_build.omg`).
2. Import `{nostalgia_workbench_inspection}/diagram_canvas.omg` for diagram layout, measurements, and hit targets.
3. Import `{nostalgia_workbench_inspection}/signal_scope.omg` for multi-channel timing plots, register tables, and cartridge/bus connector pins, keeping only console-specific pinouts, power trees, and signal bindings inside the console directory.
