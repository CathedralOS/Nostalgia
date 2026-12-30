# Programmable draws

[PM4](../pm4/packet.omg) accepts IM_LOAD (0x27, physical byte address OR
stage) and IM_LOAD_IMMEDIATE (0x2B, stage followed by size and inline code).
Both use a zero start offset and a dword count in the second payload word.
Stage 0 selects vertices, stage 1 pixels. Bind both before drawing. With no
uploads the [direct vertex path](../draw/fetch.omg) remains active. Programs,
constants and fetch descriptors live for one submission. Pending submissions
are saved as guest memory and ring indices.

## Follow a program

1. [Upload](program.omg) unpacks two 48-bit control-flow instructions per
   three big-endian words. It checks clause boundaries before any jump.
   [Draw](../draw/draw.omg) then specializes both programs for the 256
   boolean constants at 0x4900 through 0x4907 (SET_CONSTANT bank 2).
   Supported instructions include NOP, ALLOC, EXEC, COND_EXEC, their END
   forms, boolean and unconditional jumps and calls, and RETURN. A skipped
   conditional END falls through. A return outside a call does nothing.
   Each EXEC selects one to six slots. Synchronization and allocation are
   implicit. Limits per stage are 72 uploaded dwords, 64 control steps,
   four return addresses and 16 executed slots. Unsupported predication,
   bad targets and incomplete exports fail before rasterization.
2. [Slot checks](isa.omg) select the supported encodings. Each
   [invocation](execute.omg) starts with eight zeroed temporaries and
   eight float4 constants per stage (0x4000 for VS, 0x4400 for PS).
   The vertex index starts in r0.x. Vertex fetch reads descriptor 0 as
   float4 or float2 (expanded with zero and one), with stride and unsigned
   offset in dwords. Only full xyzw fetch writes are supported.
3. [Vector arithmetic](alu.omg) handles ADD, MUL, MAX, MIN, MAD, DP3 and
   DP4 with direct operands, relative lane swizzles, negation, saturation
   and masked writes. Use RETAIN_PREV with no scalar outputs. The model
   uses binary32 operations with separate multiply and add. It omits
   intermediate precision and denormal behavior specific to the hardware.
4. Export clip position 62 and parameter 0, optionally parameter 1. The
   [viewport](../draw/fetch.omg) maps to the full target with Y down.
   W must be between 0.00001 and 100000, depth between zero and W and
   projected coordinates within ±8192. Unsupported vertices stop the draw.
   View-volume clipping across the near and far planes is unimplemented.
   [Shading](../raster/shade.omg) supplies perspective-correct parameters
   in r0 and r1. Pixel export 0 supplies RGBA for the existing depth and
   scanout path.
5. [Texture sampling](texture.omg) reads fetch group 1 (0x4806–0x480B).
   Supply a 4 KiB-aligned base, pitch in 32-texel units, RGBA or BGRA
   swizzle, normalized xy and a 2D base level. Linear
   and tiled storage, repeat or edge clamp and matching point or bilinear
   min/mag filters are supported. The fetch inherits filter settings.
   The implementation omits mip selection and derivatives.

## Texture storage

The sampler accepts unsigned 8_8_8_8 (6), BC1 (18), BC2 (19) and BC3 (20).
The [block decoder](blocks.omg) selects the requested texel within a
4×4 block. BC1 uses 8 bytes per block and supports transparent black.
BC2 uses explicit alpha and BC3 interpolates it. Both use 16 bytes per
block. Filtering samples across blocks after decompression. Palette
interpolation uses binary32 and does not reproduce hardware rounding.

The pitch counts pixels even for compressed textures. For tiled surfaces
use multiples of 32 blocks (128 pixels for compressed formats). The
sampler checks the entire padded extent before drawing. For linear
surfaces the homebrew profile accepts pitches smaller than hardware's
usual 256-byte row alignment.

Run `python -B -m tools.xbox360.xenos.blocks build/xbox360/omega-program.exe`
from Nostalgia. The [test guest](../../../../tools/xbox360/xenos/blocks.py)
uses a 135×133 image to cross macro tiles and end on partial blocks.
It exports alpha through blue so P6 capture checks all selector modes.
See Microsoft's [block compression guide](https://learn.microsoft.com/en-us/windows/win32/direct3d10/d3d10-graphics-programming-guide-resources-block-compression)
for palette layouts.

## Verification

Run the [probe checks](../../../../apps/xbox360_probe/README.md) for a
projective quad with analytically computed sample positions. See the
[assembler](../../../../tools/xbox360/xenos/assemble.py) for original
instruction fixtures. [Native and Psi tests](../tests/shaders.omg) cover
program rejection, color order, sampling and a complete textured draw.

Field references include Xenia's [instruction encodings](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/ucode.h),
[fetch descriptors](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/xenos.h),
[texture addressing](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/texture_address.h)
and [command packet layouts](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/command_processor.cc).
