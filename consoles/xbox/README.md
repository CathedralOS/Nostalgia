# Original Xbox board

For a file-backed XISO, run the [Xbox preload probe](../../apps/xbox_probe/README.md).

Use `boot/loader.omg` to map a complete XBE into an independent RAM slice. XBE load addresses index low RAM directly up to 64 MiB. Pass `Policy::Preload` to install only sections with the preload flag or `Policy::All` to inspect all payloads. A successful load also copies the headers at the image base. Reported byte totals exclude the headers.

The board validates the entire image, including deferred records, before writing any bytes. It accepts shared source data and adjacent sections sharing virtual pages. It rejects intersecting virtual byte ranges, sections crossing the headers, raw data exceeding the virtual size, images outside RAM and tables larger than 256 entries. Section tails are zeroed exactly through the virtual end. Gaps and deferred bytes retain their previous contents.

For direct entry into synthetic x86 code, use `console.omg` to create a console and call `start` with a caller-supplied PC inside an executable preloaded payload. On success, call `run` with the same RAM and an instruction budget. This flat 32-bit setup starts with ESP just past the highest RAM byte. Reserve stack space when constructing fixtures. Silicon executes instructions and reports the stop reason. The board provides RAM, a reset-time ROM map, three NV2A display registers and a programmable NV2A timer. Complete firmware startup, kernel services, 3D rendering, input and audio are unimplemented.

## Physical reset and ROM reads

For a synthetic reset guest, start with `console::create()` and call `console::run_with_rom(xbox, ram, flash, boot, budget)`. Skip `start`, which configures direct XBE entry. Silicon supplies the reset state with hidden CS base `0xFFFF0000`, IP `0xFFF0` and 16-bit default decoding. The first instruction fetch is at physical `0xFFFFFFF0`. Execution uses the same display clock, timer and budget rules as `run`.

The [physical bus](core/memory_map.omg) follows the [XboxDevWiki memory map](https://xboxdevwiki.net/Memory#Memory_map). Flash mirroring also follows the [xemu board mapping](https://github.com/xemu-project/xemu/blob/master/hw/xbox/xbox.c#L101-L115).

| Physical range | Backing |
| --- | --- |
| `0x00000000–0x03FFFFFF` | Caller-owned RAM, limited by the supplied slice |
| `0xF0000000–0xF3FFFFFF` | Same RAM at the same byte offsets, with identical bounds |
| `0xFF000000–0xFFFFFFFF` | Read-only flash repeated every image length |
| `0xFFFFFE00–0xFFFFFFFF` | Separate 512-byte boot ROM, taking priority only in the final 512 bytes |

The [ROM decoder](core/rom.omg) accepts a 256, 512 or 1024 KiB flash slice paired with exactly 512 bytes of boot ROM. These are the supported sizes for this profile. Missing or malformed backing leaves the entire ROM range unmapped. `run` supplies no ROM. Reads of 1, 2, 4 and 8 bytes are little-endian and may cross an internal mirror or overlay boundary. Access beyond the 32-bit address space and writes to ROM fault.

The caller owns both immutable byte slices and must supply the same contents on every call, including after restoring a checkpoint. No file handles or ROM bytes are stored in the console. This is a fixed reset-time view. Flash programming, cache behavior and changes to the map during startup are outside the model.

## PCI configuration and x86 I/O

Both execution entry points handle [PCI configuration mechanism 1](https://wiki.osdev.org/PCI#Configuration_Space_Access_Mechanism_#1). The [configuration ports](core/pci.omg) retain a per-console address latch and BAR probe bits in `xbox.config`. Creation and successful direct entry clear both. Include this state when replaying a guest.

* Port `0xCF8` accepts aligned 32-bit reads and writes. The latch keeps enable, bus, device, function and dword offset bits with mask `0x80FFFFFC`.
* Ports `0xCFC–0xCFF` accept naturally aligned 8-, 16- and 32-bit accesses. Reads select little-endian byte lanes. Disabled cycles and absent functions return all ones for the selected width and ignore writes.
* The [enumeration table](core/pci_devices.omg) follows the [XboxDevWiki DVT4 PCI dump](https://xboxdevwiki.net/PCI#Devices). This fixed profile uses observations from an already configured debug machine. Retail reset register values are unverified. It exposes the first four header dwords for 13 functions and the bridge bus numbers. Bus 1, device 0, function 0 identifies the NV2A. The two broken functions at `00:00.1` and `00:00.2` are treated as absent. The reported system freeze is unmodeled.
* Non-bridge BAR reads expose fixed assignments. Writing all address bits high selects the observed size mask for that BAR. Restoring the assigned address ends the probe. An unused BAR reads zero. Probe state never changes physical decoding.
* Writes targeting only the read-only ID, class/revision or header type are ignored. Relocation, command/status changes, device-specific registers, invalid widths and other unsupported operations return the original Silicon `In` or `Out` exit. Inspect `xbox.config.address` along with the exit. A scalar port instruction has already retired at that point. Continuing an unsupported scalar input requires supplying a value before the next instruction.

The board consumes one budget unit per Silicon step. A supported scalar input updates the accumulator before returning, even on the last step of a call. String input completes its memory store through Silicon. A faulting store preserves the sampled value for retry. Repeated I/O consumes one step per element while only the completed instruction advances retirement-based clocks. Peripheral operation, bridge routing changes and writable chipset configuration remain unimplemented.

## Linear display reads

Use [scanout](core/scanout.omg) with `xbox.display`, the same RAM, an explicit mode and an output slice of u32 pixels. The mode supplies width and height in pixels, pitch in bytes and one of A1R5G5B5, R5G6B5 or A8R8G8B8. The guest supplies the byte offset by writing PCRTC_START at `0xFD600800`. A successful `render` produces opaque 0xFFRRGGBB pixels in row order, skipping row padding. Invalid dimensions, pitch, backing memory and output bounds leave the output untouched. The mode substitutes for missing firmware display programming. Tiling and video scaling are unimplemented.

The board accepts 32-bit data accesses to START, INTR and INTR_EN. Each leading edge of vertical blank sets bit zero of INTR even if interrupts are disabled. Writing a one to that bit acknowledges the request. Further edges coalesce while it remains pending. `irq` reports the enabled pending line. The board supports polling. Interrupt controller delivery to the CPU remains unimplemented.

See [nxdk's video HAL](https://github.com/XboxDev/nxdk/blob/master/lib/hal/video.c) for register offsets and formats and [xemu's PCRTC](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pcrtc.c) for address masking and interrupt acknowledgement.

## Display timing and replay

A successful `start` resets the [raster clock](core/timing.omg) to the first active line of P480. For a 720p guest assign `xbox.raster = |timing|::create(|timing|::Mode::P720)` immediately after startup. These fixed progressive profiles use [standard video timings](https://github.com/torvalds/linux/blob/master/drivers/gpu/drm/drm_edid.c#L791-L805). The display cadence is independent of the dimensions passed to `render`. There is no encoder emulation, register-derived mode selection, interlaced scanning or automatic scaling.

| Profile | Pixel rate | Total pixels per line | Lines per frame | First blank line, zero-based | Frames per second |
| --- | ---: | ---: | ---: | ---: | ---: |
| P480 | 27 MHz | 858 | 525 | 480 | 60000 / 1001 |
| P720 | 74.25 MHz | 1650 | 750 | 720 | 60 |

The board uses the [nominal 733 MHz CPU frequency](https://xboxdevwiki.net/CPU) as a synthetic clock. Each retired instruction costs one tick. This is an approximation for direct-entry tests. Silicon counts a restartable REP as one retirement even when it spans multiple steps. A fault before retirement costs zero ticks. This model cannot predict real Pentium III instruction latency or game speed.

`run` limits each CPU batch to the next leading edge. A register access in the boundary instruction sees the old state. The next instruction sees the new event. Fractional pixels carry across calls in units of 1/2932 pixel. `scanline`, `blanking` and `until_vblank` inspect the beam. Clearing INTR during blanking leaves it clear until the next edge. Reading registers or rendering never advances time.

Use `elapse` in [console.omg](console.omg) to advance the display, timer and board timestamp by an explicit number of idle ticks, for example during HLT. It returns the number of new blanking edges and leaves the CPU halted. Even the maximum u64 interval is processed in constant time. Save a copy of the complete `Console` and the matching RAM contents between calls for in-memory replay. The state includes the beam phase, cumulative edge count, latched status and enable bits. A portable snapshot format is outside this implementation.

## NV2A timer and alarm

[PTIMER](core/ptimer.omg) uses the same synthetic board ticks as the display. Each timer access observes the retirements before the current instruction. Both `run` and `elapse` carry the fractional core clock and divider remainders forward. Idle time never adds retirements. Include `xbox.timer` in replay checkpoints.

The direct-entry profile uses [xemu’s fixed 233,333,324 Hz NVCLK](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a.c#L292-L293) and [initial 1:1 timer ratio](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/ptimer.c). A successful start clears time, alarm, pending and enable. The board supports these 32-bit data accesses following [Envytools’ PTIMER register description](https://envytools.readthedocs.io/en/latest/hw/bus/ptimer.html).

| Address | Register | Behavior |
| --- | --- | --- |
| `0xFD009100` | INTR | Bit 0 records alarm matches even when masked. Write one to clear. |
| `0xFD009140` | INTR_ENABLE | Bit 0 gates the pending line returned by `irq`. |
| `0xFD009200`, `0xFD009210` | CLOCK_DIV, CLOCK_MUL | Low 16 bits scale NVCLK by MUL / DIV. Zero MUL stops counting. |
| `0xFD009400`, `0xFD009410` | TIME_LOW, TIME_HIGH | The 56-bit count occupies bits 5–31 of LOW and 0–28 of HIGH. Each half is independently writable. |
| `0xFD009420` | ALARM | Compare bits 5–31 against TIME_LOW. Repeated events coalesce. |

This profile latches a match on a counter increment. Setting the target to the current value waits for a full low-word wrap. A ratio change restarts the divider and preserves the core clock phase. DIV zero or MUL above DIV raises a bus fault without changing the ratio. These programming edge cases are emulator choices pending hardware verification. PLL changes, interrupt routing through PMC and CPU delivery are unimplemented.

## Verification

Run `omega build --compare-tests consoles/xbox/build.omg` from the repository root with sibling Silicon available. The tests cover synthetic XBE mapping, bounds and failure handling, split versus uninterrupted x86 execution, and an out-of-range store that must leave RAM unchanged.

[ROM checks](tests/rom.omg) use only generated arrays. A synthetic reset vector jumps from the overlay into flash. Code there reads a word straddling the two regions, writes `0x5577` to low RAM and halts after four retirements. Restoring after the jump and splitting the remaining budget gives the same result and display phase. Another guest reads through a flash mirror boundary, writes through the RAM alias and exercises a faulting ROM write. These tests do not establish firmware or retail boot compatibility.

[PCI checks](tests/pci.omg) include a synthetic reset vector using 32-bit port operations with 16-bit defaults. It selects the host bridge and reads `0x02A510DE`. A direct-entry program reads the NV2A ID `0x02A010DE` with matching split, uninterrupted and replayed execution. Other checks cover absent functions, lane selection, independent BAR probes, unsupported writes, REP INSD and a faulting INS retry after the address latch changes.

A synthetic x86 program writes two RGB565 pixels to RAM, changes the display start register, reads it back and halts. The test checks black before the flip and red and green afterward. Separate tests cover padded rows, failed reads, color expansion and vertical blank acknowledgement.

[Timing tests](tests/clock.omg) check fractional deadlines, 60,000 frames over 1,001 simulated seconds, a full-width idle interval and a restartable copy at the 720p boundary. The synthetic 480p guest enables INTR, samples status across the first edge, acknowledges it and stores the sequence 0, 1, 0. A checkpoint taken one tick before the edge reproduces the same observations, CPU position, retirement count, timestamp and display phase in a single run.

[Timer tests](tests/ptimer.omg) verify clock conversion, maximum idle duration, counter rollover and masked alarm acknowledgement. An x86 guest polls at ticks 4, 7 and 10. It sees the alarm on the third read, clears it, records a zero status and samples TIME_LOW = 160 at tick 17. The guest halts after 20 retirements in split, replayed and uninterrupted runs. Retrying an invalid divider store costs no additional ticks.

A local read-only check of the 3,268,608-byte default.xbe in 007 – Everything or Nothing mapped 10 preload sections and deferred four. The loader reported 3,214,224 copied bytes and 3,474,436 zero-filled bytes, matching independent totals from the section table. This check stopped at mapping. Game execution remains unverified.
