# Xbox 360 freestanding board

Start at [console.omg](console.omg). [The probe](../../apps/xbox360_probe/README.md)
runs a small guest from a file or a built-in RAM test. Use the
[disc inspector](../../media/xbox/README.md) separately for XGD2 and XGD3.

## Run a guest

1. Create a console and supply a mutable byte slice of 4 bytes through
   512 MiB. Keep the same backing over successive runs. Small slices expose
   only that much physical memory.
2. Call `load` with raw big-endian PowerPC instructions, a physical base and
   a four-byte-aligned entry inside the image. It validates all extents
   before copying, resets the CPU state, then starts thread 0. Other RAM
   bytes remain intact. For an existing memory image use `start_thread`.
3. Call `run` with an instruction budget. Check the returned status, number
   retired, thread slot and step details. System calls, unsupported words and
   access faults leave the PC on the instruction. A retry runs the same
   thread first. `fault` translates access and opcode stops for the runtime.
4. Use `reset` to stop all threads while preserving RAM. `power_cycle`
   clears the caller's RAM as well.

## Launch a plaintext XEX

Call `load_xex` with the full file and separate disposable scratch space
for the expanded image. [Launch inspection](../../media/xbox/xex/launch.omg)
reports its size without expanding the payload. The board accepts a base
of `0x82000000` and maps that address to byte zero of the supplied RAM.
The image window covers the RAM slice except pages owned by the low
virtual allocator. Low addresses require a live mapping. An
unmapped vector access fails before either half of the transfer.

On success thread 0 starts at the declared entry. The stack is cleared at
the top of RAM and r1 is 16-byte aligned with 128 bytes of caller space.
Other RAM outside the image and stack is preserved. On failure guest RAM
and all threads are preserved. See the [probe](../../apps/xbox360_probe/README.md)
for a runnable example.

The [kernel linker](core/kernel/README.md) accepts up to 384 paired function imports
across xboxkrnl.exe and xam.xex, including memory services and the video port.

When `run` returns FileRequest, leave the current thread at its thunk.
Use [file services](core/kernel/files/files.omg) to prepare and complete
the request, then call `finish_file` to charge the tick and return to LR.
The [probe](../../apps/xbox360_probe/disc.omg) shows the complete loop.

## Present a frame

The [Copperwing guest](../../tools/xbox360/copperwing/README.md) uses the
[video port](core/video.omg). The board links paired slot and thunk records
from one xboxkrnl.exe library. Entering a linked thunk consumes one tick
and returns to LR. The following steps describe the supported guest contract.

1. Call VdInitializeRingBuffer (0x1C3) with the physical ring address in r3
   and log2 of its size in eight-byte units in r4. For example, 4 selects
   a 32-dword ring. Optionally call VdEnableRingBufferRPtrWriteBack (0x1B6)
   with a physical readback address and interval exponent. This synchronous
   model writes back at completion and ignores the requested cadence.
2. Store the physical RGBA surface address to 0x7FC86110 and the viewport
   (width << 16 | height) to 0x7FC86584. Use 32-bit big-endian stores.
3. Fill the ring, then store the next free dword index to CP_RB_WPTR
   (0x7FC80714). A change of index ends a homebrew frame. Keep at least
   one slot free so the new index differs from the read index.
4. `console.run` stops at Submission with the store retired. [display.run](display.omg)
   handles the pending draw, resolves the linear surface and publishes the
   read index in big-endian order. A failed draw leaves the work queued.
   This convention skips the retail swap and interrupt protocol.

### Direct submission

[display.run](display.omg) recognizes a homebrew service at `sc`. Standard
`console.run` still returns every system call to its caller.

| Register | Value |
| --- | --- |
| r0 | 0x360 |
| r3 | Guest pointer to PM4 commands |
| r4 | Command dword count |
| r5 | Guest pointer to the 4-byte-aligned output surface |
| r6, r7 | Width and height, each 1 through 2048 |

Pointers in r3 and r5 use the current CPU address window. The command buffer
itself uses physical RAM byte offsets. [Xenos](xenos/README.md) renders into
caller-owned scratch (one u64 per pixel). A successful call resolves row-major
RGBA bytes to r5, retires the service, and returns the pixel hash. A failed
submission leaves the service PC and output untouched. Retry with corrected
input. The board can be saved at each presentation boundary.

## Follow execution

- [Xenon scheduling](core/xenon.omg) owns six thread contexts.
  Slot order is core 0 threads 0 and 1, core 1 threads 0 and 1, then core 2
  threads 0 and 1. Each enabled slot retires one instruction per turn.
  The cursor survives budget boundaries. Silicon's
  [PPC64 interpreter](https://github.com/CathedralOS/Silicon/tree/main/processors/ppc64)
  owns the instruction semantics. The board selects its Xenon profile
  for floating point, shared VMX and VMX128, with the full RAM slice
  available for aligned 16-byte transfers.
- [Memory](core/memory.omg) exposes flat shared RAM with big-endian numeric
  loads and stores. Scalar accesses may be unaligned. Full vector transfers
  round down to a 16-byte boundary. All bytes
  must be mapped before a store starts. High addresses never wrap onto RAM.
- [Snapshots](state/savestate.omg) write NX360S07 for flat guests
  and NX360V07 for the XEX window. After the scalar header
  and six CPU contexts, [extensions](state/extensions.omg) stores each
  thread's 32 raw FPRs, FPSCR and 128 vectors in guest lane order.
  [Nine graphics words](state/graphics.omg) preserve the linked calls,
  ring and scanout, including pending work. [Kernel state](state/services.omg) stores
  service bindings, heap bounds and 16 allocation slots. [Process](state/process.omg)
  and [disc](state/disc.omg) state preserve page ownership, workers, waits,
  mounted image size, partition, handles and cursors. RAM follows, then an FNV-1a
  checksum. Allocate `state_size(ram.length)` bytes (19,228 plus RAM).
  Restore checks size, version, checksum, scheduler and video port before
  replacing live state. Version 6 restores without a mounted disc.
  Version 5 restores without worker or virtual mappings.
  Version 4 restores the first 16 bindings without a title ID.
  Versions 1 through 3 load without memory services.
  Versions 1 and 2 also load with an empty port.
  NX360S01 also clears the floating and vector registers.
- [Board tests](tests/board.omg) cover a counted loop, subroutine, store,
  load, comparison and sc, six-thread replay, failed loads and tampering.
  [Extended tests](tests/extended.omg) resume a mixed guest between
  vmulfp128 and vaddfp128 and check migration and short stores.
  Run `omega build --offline --compare-tests consoles/xbox360/build.omg`.

The nominal clock is 3.2 GHz. The initial timing model charges one tick
per retired instruction and zero RAM wait ticks. This is deterministic
instruction interleaving. It does not model simultaneous execution, caches,
MMU, a general kernel, retail boot, audio or frame timing.
The image and user windows model a subset of the retail address space.
