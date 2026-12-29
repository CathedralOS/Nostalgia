# `gamecube/gx/memory` — Flipper GX Gather Pipe, BP Register Bank, EFB & XFB Flush

Statically crash-free (`reaches none`) GP FIFO ingestion, Blitting Processor register storage, Embedded Framebuffer (EFB) formats and CPU Peek/Poke cache, and XFB/`GXCopyTex` MEM1 flush paths.

| File | Responsibility |
| --- | --- |
| [`gather_pipe.omg`](gather_pipe.omg) | 32-byte Gekko Store Gather Pipe (`0xCC00_8000`) burst FIFO with exact partial-burst overflow retention. |
| [`bp.omg`](bp.omg) | Blitting Processor (`BP`) 256-register bank, `BP 0xFE` single-write mask, signed 11-bit `BP 0xE0..0xE7` TEV/KONST color regs, `CP`/`PE`/`PE_BBOX` state, and 16-stage TEV/INDTEX/Fog snapshots. |
| [`efb.omg`](efb.omg) | Flipper EFB pixel/depth formats (`RGB8_Z24`, `RGBA6_Z24`, `RGB565_Z16`, `3e21`/`3e13` Z), EFB clear/XFB ops, and live CPU EFB Peek/Poke (`0xC800_0000`/`0xC840_0000`) cache. |
| [`flush.omg`](flush.omg) | Queued GX raster op flush (`gx_flush_to_framebuffer`, `gx_flush_to_mem1_xfb`), CPU EFB poke drain, `GXCopyTex` (`BP 0x52` bit 14 == 0) EFB→MEM1 tiled encoder, and BT.601 YUYV 4:2:2 EFB→XFB encoder. |
