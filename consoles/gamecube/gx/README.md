# `gamecube/gx` — Flipper Graphics Processor (GX) Rooms

Pure-Omega, statically crash-free (`reaches none`) implementation of the ArtX/ATI Flipper 3D Graphics Processor organized into focused sub-rooms:

| Entry / Room | Responsibility |
| --- | --- |
| [`gx.omg`](gx.omg) | Top-level `FlipperGx` facade: GP FIFO parser, `GX 0x40` MEM1 Display Lists, `LOAD_INDX`, 16-slot TEV pipeline pool, primitive assembly, CPU EFB Peek/Poke queueing, and `PE_TOKEN`/`PE_FINISH` IRQs. |
| [`rasterizer.omg`](rasterizer.omg) | Stable public GX contract types (`GxVertexFormat`, `GxVertex`, `GxRasterOp`, `GxRasterStats`), BP/TEV/Z constants, and deterministic FNV-1a framebuffer hashing (`hash_gc_framebuffer`) preserved for external workspace consumers. |
| [`pipeline/`](pipeline/README.md) | 3D Geometry, Lighting, Rasterization & Pixel Shading: [`xf.omg`](pipeline/xf.omg), [`xf_light.omg`](pipeline/xf_light.omg), [`rasterizer.omg`](pipeline/rasterizer.omg), [`tev.omg`](pipeline/tev.omg), [`textures.omg`](pipeline/textures.omg). |
| [`memory/`](memory/README.md) | Command Ingestion, Registers, EFB & XFB Flush: [`gather_pipe.omg`](memory/gather_pipe.omg), [`bp.omg`](memory/bp.omg), [`efb.omg`](memory/efb.omg), [`flush.omg`](memory/flush.omg). |

GameCube and Wii hosts with a live EFB can enable `stream_display_lists`. When `pending_dl_valid` is set, call the board's GX flush before submitting another FIFO burst. [flush_board_gx](memory/flush.omg) drains the raster queue, resumes the MEM1 list and then replays the rest of the 32-byte gather burst in order. The [GX codec](../state/codec/gx_state.omg) saves the continuation and trailing bytes. CPU-only callers keep the default synchronous mode.

[XF projection](pipeline/xf.omg) marks perspective vertices behind the eye or in front of the near plane with a reserved value outside the 24-bit depth range. The [triangle culler](pipeline/rasterizer.omg) discards primitives containing these vertices before queueing. This preserves strip parity and prevents invalid Z writes. Triangles crossing the near plane can leave gaps until the assembler supports clipping them to the plane.
