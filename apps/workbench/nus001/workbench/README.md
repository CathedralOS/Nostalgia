# NUS-001 workbench modules

Start in [workbench.omg](../workbench.omg) for the host session, media loading, ticks, input entry points and painting. [workbench_rig.omg](../workbench_rig.omg) controls cold boot, frame sequencing, profiling and studio actions. Both retain their public entry points. The frame loop calls the implementation modules directly.

| Task | Implementation |
| --- | --- |
| Dispatch pointer, keyboard, route and gamepad events | [events.omg](events.omg) maps host input to studio actions and camera motion. |
| Update hardware inputs and attachments | [peripherals.omg](peripherals.omg) combines button and stick inputs, applies AV faults and services the Transfer Pak. |
| Exchange emulator state with the host | [buffers.omg](buffers.omg) packs video state and synchronizes battery saves and quick states. |
| Publish GPU command ranges | [framebuffer.omg](framebuffer.omg) finds complete commands, splits at framebuffer readbacks and publishes pending tails. |
| Update the physical scene | [scene.omg](scene.omg) handles visibility, camera presets and browser exports. |
| Exercise rendering with a known image | [canary.omg](canary.omg) generates the visual test and advances its rendering stages. |
| Replay a frame-locked input script | [audit.omg](audit.omg) parses events, applies input and reports completion after outstanding framebuffer copies. |

[workbench_state.omg](../workbench_state.omg) owns session records and buffer sizes. [studio_adapter.omg](../studio_adapter.omg) and [workbench_views.omg](../workbench_views.omg) connect those records to the studio and its views.
