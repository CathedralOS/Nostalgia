# Host services

Follow the call from the app that owns the operating system resources.
Keep device timing and replay state inside the [machine](../consoles/README.md).
See the [dependency rules](../docs/dependency-rules.md) before adding a package edge.

- **Loading and saving**. Start at [library scanning](library/scanner.omg), [disc access](discs/discs.omg), [CHD reading](chd/reader.omg) or [probe streams](probe_io/streams.omg). Use the [save store](saves/media_store.omg) for persistence.
- **Presentation**. Follow [graphics](graphics/graphics.omg) into [GPU presentation](graphics/gpu_present.omg), or [audio](audio/audio.omg) into [resampling](audio/resampler.omg). Check [input remapping](input/remap.omg) before changing a controller.
- **Platform integration**. Check the [SDL](sdl/sdl.omg) and [web](web/web.omg) entry points for backend differences.
- **Execution services**. See the [worker pool](threading/worker_pool.omg) for host concurrency and [Tier 2](tier2/README.md) for compiled code. The [multigrid runner](../apps/multigrid/README.md) documents its own worker lifetime.
