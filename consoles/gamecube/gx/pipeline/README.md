# `gamecube/gx/pipeline` — Flipper 3D Geometry, Shading & Rasterization Pipeline

Statically crash-free (`reaches none`) 3D vertex transform, hardware lighting, triangle rasterization, 16-stage integer TEV pixel shading, and block-tiled TMEM texture sampling rooms for Flipper GX.

| File | Responsibility |
| --- | --- |
| [`xf.omg`](xf.omg) | Transform Unit (`XF`) Modelview + Normal + Perspective/Orthographic Projection + Viewport pipeline and CP VCD/VAT direct & `GX_INDEX8`/`GX_INDEX16` MEM1 vertex decoder. |
| [`xf_light.omg`](xf_light.omg) | Transform Unit (`XF`) 8-light hardware lighting engine (`XF 0x0600..0x067F`, 2 color/alpha channels) and Dual Texcoord post-transform matrices. |
| [`rasterizer.omg`](rasterizer.omg) | Edge-function triangle rasterizer with UV/color interpolation, 24-bit Z-buffer, EFB format quantization, `PE_BBOX` tracking, and legacy direct vertex decoders. |
| [`tev.omg`](tev.omg) | Exact 10/11-bit signed integer 16-stage TEV combiner, Indirect Textures (`INDTEX`), Hardware Fog, Z-compare, Alpha Test, and PE Alpha Blender. |
| [`textures.omg`](textures.omg) | Flipper Block-Tiled Texture Unit (`TX_SETMODE0/IMAGE0..3/TLUT`, `LOADBLOCK0..3`, `LOADTLUT0/1`), 1 MiB TMEM byte-range aliasing, and `I4`/`I8`/`IA4`/`IA8`/`RGB565`/`RGB5A3`/`RGBA8`/`CMPR`/`C4`/`C8` sampling. |
