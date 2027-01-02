# NUS-001 workbench modules

Start in [workbench.omg](../workbench.omg) for the host session, media loading, ticks, input entry points and painting. [workbench_rig.omg](../workbench_rig.omg) controls cold boot, frame sequencing, profiling and studio actions. Both retain their public entry points. The frame loop calls the implementation modules directly.

| Task | Implementation |
| --- | --- |
| Dispatch pointer, keyboard, route and gamepad events | [events.omg](events.omg) maps host input to studio actions and camera motion. |
| Update hardware inputs and attachments | [peripherals.omg](peripherals.omg) combines button and stick inputs, applies AV faults and services the Transfer Pak. |
| Exchange emulator state with the host | [buffers.omg](buffers.omg) packs video state and synchronizes battery saves and quick states. |
| Publish GPU command ranges | [framebuffer.omg](framebuffer.omg) finds complete commands, splits at framebuffer readbacks and publishes pending tails. |
| Update the physical scene | [scene.omg](scene.omg) resolves rigid kinematics, refreshes loaded contacts and handles visibility, camera presets and browser exports. |
| Verify connector motion | [contact_test.omg](contact_test.omg) clips indexed leaf edges against the moving tongue in the native [view check](../view_check.omg). |
| Exercise rendering with a known image | [canary.omg](canary.omg) generates the visual test and advances its rendering stages. |
| Replay a frame-locked input script | [audit.omg](audit.omg) parses events, applies input and reports completion after outstanding framebuffer copies. |

[workbench_state.omg](../workbench_state.omg) owns session records and buffer sizes. [studio_adapter.omg](../studio_adapter.omg) and [workbench_views.omg](../workbench_views.omg) connect those records to the studio and its views.

## Qualify the closed view

The [controller board](../../../../consoles/n64/hardware/enclosure/controller/controller_pcba.omg) records a contiguous opaque index span from the first [J6 wire](../../../../tools/n64_mechanics/j6/README.md) triangle through the last [J1 spring](../../../../consoles/n64/hardware/enclosure/controller/socket/assembly.omg). Vertex compaction preserves index order. The [boot partition](../workbench.omg) places this span at the end of the internal opaque range. Part IDs and transforms stay intact. The substrate, switch electrodes and J1 guides stay in view. Small key openings and near-grazing surfaces can expose samples even with the shell assembled.

[closed_hero](scene.omg) shortens only the colour draw in WebGPU and WebGL 2. A control input, camera change, workbench, X-ray, cutaway or opened assembly restores the full count. The shadow pass always draws both ranges in full. Use the matching Fabrica host when bundling. The desktop, picking, inspections and exports retain the complete geometry.

Run [view_check](../view_check.omg) after a package, aperture or camera change. [check_closed_draw](../view_review.omg) checks eligibility, removes precisely the recorded suffix from a scratch copy of the raw opaque indices and compares both complete RGBA images at the default resolution. The `CLOSED_DRAW` line reports the full internal and omitted index counts. This is a sampled raster check. Also compare full and shortened browser frames with multisampling, including high resolution and control motion. Mesh generation and the index upload should remain constant as the workbench opens and closes.

## Inspect one assembly

[Studio assembly](../../../../consoles/n64/hardware/enclosure/n64_mesh.omg) records compacted boundaries around each independent group. [Visibility](../../../../consoles/n64/hardware/enclosure/visibility.omg) maps console, controller and cartridge isolation to those spans. The console keeps the fitted cartridge, power supply and mains lead. The controller keeps its complete captive lead and plug.

Only [select_unit](scene.omg) changes the resident packet. It restores the previous spans, exchanges the requested spans in place, repartitions the active indices and advances the mesh generation once. Camera motion, animation, export and ordinary workbench opening keep the generation. Joints, board textures, connector datums and state remain live. The controller package range is relative to the full studio, so rebase it before partitioning a controller-only packet.

The portions beyond the active counts contain displaced studio geometry. Preserve them until restoration. [view_review](../view_review.omg) compares retained part counts with the kinematic visibility filter, repeats selections and checks all packed studio indices after returning.
