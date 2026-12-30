# Xenos command path

[Board presentation](../display.omg) supplies a physical command address,
dword count, dimensions and disposable pixel array to [submit](xenos.omg).
Each submission starts with cleared registers, opaque black color and maximum
24-bit depth. A completed surface resolves to guest RAM. On failure the report
identifies the offending physical packet address, raw header and work so far.
Discard scratch pixels on any failure.

`submit_ring` accepts the same packets between the consumer and producer
indices of a power-of-two ring. Wrap is allowed between packets. Use padding
to reach the end if a packet would straddle it. An indirect buffer is linear
and returns to the next ring packet. The [board](../README.md) handles
register stores, completion and writeback.

## Follow a draw

1. [Packets](pm4/packet.omg) decode big-endian PM4 type 0 writes, type 2 padding
   and selected type 3 packets. Type 3 supports NOP, SET_CONSTANT,
   SET_CONSTANT2, IM_LOAD, IM_LOAD_IMMEDIATE, DRAW_INDX, DRAW_INDX_2 and one level of INDIRECT_BUFFER
   or INDIRECT_BUFFER_PFD. Type 1, predication and unknown packets stop.
2. [Registers](pm4/registers.omg) accepts single-sample surface pitch (0x2000),
   nonnegative screen scissor TL/BR (0x200e and 0x200f, exclusive end),
   24-bit index offset (0x2102), depth control (0x2200) and the first vertex
   fetch descriptor (0x4800 and 0x4801). [Programmable draws](shader/README.md)
   also consume two float constant banks and texture descriptor 1.
   Set pitch equal to the target width.
   Enable depth test, writes and less-than comparison with 0x16.
3. [Assembly](draw/draw.omg) accepts triangle lists, strips and fans using
   auto-index or DMA. DRAW_INDX starts with a zero query word. DRAW_INDX_2
   starts directly with VGT_DRAW_INITIATOR. DMA follows with physical base
   and VGT_DMA_SIZE. Big-endian indices use mode 1 for 16-bit and 2 for 32-bit.
4. [Fetch](draw/fetch.omg) reads 16-byte vertices when no shaders are bound.
   With shaders bound the vertex program selects the stride and offsets.
   Set the first descriptor
   word to the aligned physical byte address OR 3, the second to aligned
   byte length OR endian mode (2 for big-endian words). The homebrew contract
   supplies binary32 screen X and Y, binary32 depth in [0,1] and ARGB8.
   Screen coordinates must be finite and within ±8192.
5. [Rasterization](raster/triangle.omg) rounds to sixteenths, clips bounds
   to the target and scissor, and tests pixel centers with a top-left rule.
   [Shading](raster/shade.omg) interpolates depth and direct color in screen
   space. For programmable draws it divides the weighted parameters by the
   interpolated reciprocal W and runs the pixel shader after the depth test.
   [Device limits](device.omg) bound dimensions, packet words, primitives and
   candidate samples, including those submitted through indirect buffers.

The fallback vertex layout, synchronous submission and linear resolve are
homebrew conventions. The implementation omits hardware eDRAM layout, asynchronous ring scheduling,
interrupts, blending and multisampling.

## Verification and references

Run `omega build --offline --compare-tests consoles/xbox360/xenos/build.omg`
from Nostalgia. [Tests](tests/pipeline.omg) cover edge ownership, depth,
clipping, endian modes, indexed and sequential draws and invalid buffers.
The [probe](../../../apps/xbox360_probe/README.md) checks complete images.

Field and opcode references include Xenia's [Xenos definitions](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/xenos.h),
[register numbers](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/register_table.inc),
[register fields](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/registers.h)
and [command processor](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/command_processor.cc).
