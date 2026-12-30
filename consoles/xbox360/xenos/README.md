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
   also consume two float constant banks, 256 booleans and texture descriptor 1.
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

## Resolve a color target

Without color or copy registers, the board keeps its original linear
presentation path. For an explicit [eDRAM submission](edram/edram.omg)
use the following sequence.

1. Set RB_COLOR_INFO (0x2001) to the base tile and RB_MODECONTROL (0x2208)
   to 4 before drawing. The [layout](edram/layout.omg) uses up to 2048
   tiles of 80×16 single-sample RGBA8 colors. Supply 1280 scratch words
   per tile including base and edge padding. Each word also carries the
   software depth value. That depth is separate from the color budget.
2. Set vertex fetch 0 to three float2 corners in pixels (top left, top
   right, bottom left) covering the target. Select mode 6 and write
   RB_COPY_CONTROL through RB_COPY_DEST_INFO (0x2318–0x231B). Use raw
   target zero, a page-aligned physical address, pitch and height in
   pixels, and format 6 at bit 7. Endian modes 0 and 2 and red/blue
   exchange at bit 24 are supported.
3. Issue an auto-indexed three-vertex rectangle list (0x30088). After
   the submission succeeds, [publication](edram/resolve.omg) writes
   the guest texture using the sampler's 32×32 tiling, then reads it
   back for the linear RGBA primary. The two surfaces and the ring
   writeback must be disjoint. Padding bytes remain unchanged.

This models one frame-local target and one final full-surface resolve.
It omits persistent eDRAM, partial rectangles, clears on copy, blending,
multisampling, asynchronous ring scheduling and interrupts. See the
[Apogee workload](../../../tools/xbox360/apogee/README.md) for a guest
that allocates and checks the resolved texture.

## Verification and references

Run `omega build --offline --compare-tests consoles/xbox360/xenos/build.omg`
from Nostalgia. [Tests](tests/pipeline.omg) cover edge ownership, depth,
clipping, endian modes, indexed and sequential draws and invalid buffers.
The [probe](../../../apps/xbox360_probe/README.md) checks complete images.

Field and opcode references include Xenia's [Xenos definitions](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/xenos.h),
[register numbers](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/register_table.inc),
[register fields](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/registers.h),
[resolve geometry](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/draw_util.cc)
and [command processor](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/command_processor.cc).
