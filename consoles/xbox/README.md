# Original Xbox direct-entry board

For a file-backed XISO, run the [Xbox preload probe](../../apps/xbox_probe/README.md).

Use `boot/loader.omg` to map a complete XBE into an independent RAM slice. Guest addresses index RAM directly up to 64 MiB. Pass `Policy::Preload` to install only sections with the preload flag or `Policy::All` to inspect all payloads. A successful load also copies the headers at the image base. Reported byte totals exclude the headers.

The board validates the entire image, including deferred records, before writing any bytes. It accepts shared source data and adjacent sections sharing virtual pages. It rejects intersecting virtual byte ranges, sections crossing the headers, raw data exceeding the virtual size, images outside RAM and tables larger than 256 entries. Section tails are zeroed exactly through the virtual end. Gaps and deferred bytes retain their previous contents.

For synthetic x86 code, use `console.omg` to create a console and call `start` with a caller-supplied PC inside an executable preloaded payload. On success, call `run` with the same RAM and an instruction budget. This flat 32-bit setup starts with ESP just past the highest RAM byte. Reserve stack space when constructing fixtures. Silicon executes instructions and reports the stop reason. The board provides RAM plus three NV2A display registers. Firmware startup, kernel services, 3D rendering, input and audio are unimplemented.

## Linear display reads

Use [scanout](core/scanout.omg) with `xbox.display`, the same RAM, an explicit mode and an output slice of u32 pixels. The mode supplies width and height in pixels, pitch in bytes and one of A1R5G5B5, R5G6B5 or A8R8G8B8. The guest supplies the byte offset by writing PCRTC_START at `0xFD600800`. A successful `render` produces opaque 0xFFRRGGBB pixels in row order, skipping row padding. Invalid dimensions, pitch, backing memory and output bounds leave the output untouched. The mode substitutes for missing firmware display programming. Tiling and video scaling are unimplemented.

The board accepts 32-bit data accesses to START, INTR and INTR_EN. Supply vertical blank events using `vblank` independently of reads or presentation. A pending request remains latched until acknowledged by writing bit zero to INTR with value one. `irq` reports the enabled pending line. The model has no automatic scan timing or CPU interrupt routing yet. Preserve the display registers with the CPU and RAM when resuming.

See [nxdk's video HAL](https://github.com/XboxDev/nxdk/blob/master/lib/hal/video.c) for register offsets and formats and [xemu's PCRTC](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pcrtc.c) for address masking and interrupt acknowledgement.

## Verification

Run `omega build --compare-tests consoles/xbox/build.omg` from the repository root with sibling Silicon available. The tests cover synthetic XBE mapping, bounds and failure handling, split versus uninterrupted x86 execution, and an out-of-range store that must leave RAM unchanged.

A synthetic x86 program writes two RGB565 pixels to RAM, changes the display start register, reads it back and halts. The test checks black before the flip and red and green afterward. Separate tests cover padded rows, failed reads, color expansion and vertical blank acknowledgement.

A local read-only check of the 3,268,608-byte default.xbe in 007 – Everything or Nothing mapped 10 preload sections and deferred four. The loader reported 3,214,224 copied bytes and 3,474,436 zero-filled bytes, matching independent totals from the section table. This check stopped at mapping. Game execution remains unverified.
