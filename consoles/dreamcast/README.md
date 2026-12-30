# Dreamcast direct executable runner

Start at [console.omg](console.omg) for load, run and retry. The [board bus](core/bus/memory_map.omg) routes guest accesses and [Holly](core/bus/holly.omg) owns interrupt delivery.

- For sector requests follow [G1 registers and DMA](core/gdrom/gdrom.omg) or the [installed service](core/gdrom/gd_service.omg). The former uses [packet state](core/gdrom/gd_spi.omg). The latter uses [stream windows](core/gdrom/gd_stream.omg).
- Follow [PowerVR setup](core/graphics/pvr.omg) into [tile input](core/graphics/ta/ta.omg), [rendering](core/graphics/render.omg) and [scanout](core/graphics/display/scanout.omg).
- [Maple](core/maple/maple.omg) owns controllers. [G2](core/devices/g2.omg) connects sound memory. [Boot services](core/services/) use checked guest memory.

The `nostalgia_console_dreamcast` package executes a caller-provided little-endian SH-4 image from system RAM. It uses the [Silicon SH-4 interpreter](https://github.com/CathedralOS/Silicon/tree/main/processors/sh4) and the static Silicon hardware bus. All state and memory remain under caller control.

## Loading

1. Read the high-density boot sector at LBA 45000 and pass the user-data payload to [boot.parse](boot.omg). This checks the hardware identifier and reads the 16-byte filename at offset `0x60`. When `valid` is true, use the first `length` bytes of `filename` for lookup. Space or NUL padding is accepted. Unsupported paths, empty names and truncated fields are rejected. For a disc with a different session layout, locate the boot sector using its track metadata.
2. Obtain the complete named boot file from the disc filesystem. The caller is responsible for the optical container and filesystem.
3. Allocate and zero `RAM_BYTES` bytes (16 MiB). Pass this same slice to [console.load_gd and console.run](console.omg). The caller may use a shorter backing for tests. Unbacked RAM produces a fault. The optional bootstrap area starts at `0x8C008000` and stays untouched by the loader.

```omega
mutable dc: |console|::Console = |console|::create();
let loaded: bool8 = |console|::load_gd(@mutable dc, ram, file, header.windows_ce);
```

The GD-ROM loader checks the Windows CE flag in IP.BIN's peripheral field. When set, it places the first 2048 bytes at `0x8CE01000` and the remaining executable at `0x8C010000`. Both ranges must fit, be disjoint and include at least one full instruction at entry. The filename has no effect on this decision. Ordinary GD-ROM files and raw images passed to `console.load` start at `0x8C010000` with no separate data sector.

A successful load sets PC to `0x8C010000`, sets SR.MD for privileged access, initializes R15 to one past RAM at `0x8D000000` and clears the instruction counter. VBR and GBR start at `0x8C000000` so the guest can install exception handlers in low RAM. FPSCR starts at `0x00040001`, the SH-4 reset value. This selects round toward zero and treats subnormal operands as signed zero until the guest changes FPSCR. These are direct-entry settings. No BIOS vectors or handlers are installed by the loader. Failed loads leave the prior CPU and RAM unchanged. All bytes outside the loaded ranges retain their old contents, so clear RAM before a cold start.

### Optional system information

For direct-entry software that calls the system information vector, [sysinfo.install](core/services/sysinfo.omg) takes a writable RAM slice and a 13-byte factory profile. Supply the eight ID bytes followed by the five property bytes. Call it after loading the executable and before running. It requires a blank vector at `0x8C0000B0` and 68 blank bytes at `0x8C007F00`. A short profile, occupied range or short RAM fails without writing.

The vector points to a small guest routine. Calls use the SH-4 interpreter, including branch slots, ordinary RAM writes and instruction accounting. A snapshot in the middle of a call needs no extra state beyond the CPU, console and memory. Software can replace the vector.

| R7 | Result |
| --- | --- |
| 0 | Copy the profile into `0x8C000068–0x8C000074`, clear the remaining bytes through `0x8C00007F` and return zero in R0 |
| 3 | Return `0x8C000068` in R0. The caller must initialize the data first |
| Other | Stop on a reserved opcode at `0x8C007F2C`, with R7 unchanged |

The routine uses R0–R2 and the T bit. Its timing is that of the replacement instructions. No flash storage or BIOS image is loaded. Icon, font and flash calls remain unavailable.

### Optional flash service

The [flash service](core/services/flash.omg) implements the [four calls at 0x8C0000B8](https://mc.pp.se/dc/syscalls.html). After loading a title, call `flash::install` with console flash state, mutable RAM and either an exact 128 KiB snapshot or an empty slice for a synthetic device. The input is read only. Changes live in console state and a new load resets the service. Installation refuses occupied vector and marker locations.

R7 selects the operation. R4 is a partition number for INFO, a byte offset otherwise. R5 points to the guest buffer. R6 supplies a byte count for READ and WRITE. INFO returns offset and size in two words. DELETE requires a writable partition's exact start. Transfers return the length, other successful commands return zero and errors return minus one. Unsupported selectors, unprivileged calls, delay slots and missing tags remain unhandled. The marker costs one step. The return and delay slot execute as SH-4 instructions.

The model uses the [five conventional partition extents](https://mc.pp.se/dc/flashmem.html). Programming clears bits. Erase sets all bits. Factory and reserved regions reject changes. Synthetic flash has a zeroed reserved area and two [factory identification records](https://github.com/flyinghead/flycast/blob/master/core/hw/flashrom/flashrom.cpp#L274-L293). The remaining bytes are erased. There are no formatted settings or personal data. SYSINFO remains an independent synthetic profile. Physical chip commands, programming delays and wear are outside this model.

Guest buffers must translate to backed Area 3 RAM. The service checks every affected 1 KiB page before transferring any bytes. Invalid buffers return an error without dispatching a guest page fault. [Tests](tests/flash.omg) cover a guest call and delay slots, checkpoint replay, snapshots, partial pages and protection against partial writes.

### Optional GD-ROM services

After a successful load, [gd_service.install](core/gdrom/gd_service.omg) accepts `@mutable dc.services` and the RAM slice. It requires blank vector words at offsets `0xBC` and `0xC0` and eight blank bytes at `0x10F0`. The vectors point to `0x8C0010F0`. The board recognizes the complete installed marker on a privileged fetch from that entry or its P2 alias outside a delay slot. An accepted high-level service consumes one guest step. The SH-4 executes the subsequent RTS and delay slot normally. A fresh executable load disables services. Save both RAM and the console for replay.

R6 must be zero. The following R7 selectors operate on one outstanding request.

| Selector | Behavior |
| --- | --- |
| 3 | Initialize the request server, clearing the request ID, status and drive-ready flag. |
| 0 | Submit drive initialization (R4 = 24), GETTOC2 (19), PIOREAD (16), DMAREAD (17), GETSCD (34), REQ_STAT (36), DMAREAD_STREAM_EX (38), PIOREAD_STREAM_EX (39) or GET_VERS (40). Return a positive request ID in R0, or zero while busy. |
| 2 | Run the server. Disc commands need caller-supplied sectors and an idle packet interface. Initialization sets the drive-ready flag. GETTOC2, PIOREAD, DMAREAD, GETSCD, REQ_STAT and GET_VERS report completion only after writing guest RAM. |
| 1 | Check R4's request ID and write four status words at R5. R0 reports absent (0), processing (1), complete (2) or streaming (3). A matching completion is consumed once. |
| 4 | With a mounted table and data sector, write the modeled drive state (standby 2 or busy 0) and media type (GD-ROM 0x80 or CD-ROM XA 0x20) at R4. Return zero in R0. Available before server initialization. |
| 5 | Acknowledge the G1 DMA end interrupt. If R4 is nonzero, run that guest callback with R5 as its argument. |
| 6 | Transfer part of DMA stream R4 using R5's two-word descriptor (physical destination, byte count). |
| 7 | Query active DMA stream R4 and write its remaining byte count at R5. |
| 11 | Set the PIO callback address from R4 and its argument from R5. An address of zero disables it. |
| 12 | Queue a PIO transfer for request R4. R5 points to two words holding a virtual destination and byte count. |
| 13 | Query the active PIO stream in R4 and write its remaining byte count at R5. |

The four status words hold two error codes, transferred bytes and ATA wait. A matching PIOREAD or DMAREAD reports bytes at completion. Each matching stream reports its cumulative bytes. GETTOC2 and all read commands require a ready drive and a mounted [track table](core/gdrom/gd_toc.omg) in `dc.services.toc`. Keep the mounted disc fixed during execution.

Selector 5 clears only bit 14 of Holly ISTNRM, including when software already cleared that bit. Request status, transferred bytes, the PIO callback and interrupt masks survive. The initialized server accepts this acknowledgement without requiring disc data. A zero callback returns through the marker's RTS. For a nonzero even address, the next SH-4 fetch starts at the callback with the argument in R4 and the caller's PR preserved. The service has no defined return value and the model leaves R0 unchanged. Each invocation supplies its own callback. An odd callback stops before acknowledgement. A fetch fault at an aligned callback occurs after acknowledgement and can be retried at the callback PC. See the [DMA end tests](tests/gd_dma_end.omg).

For [GETSCD](core/gdrom/gd_subcode.omg), R5 points to the format, buffer capacity and CPU destination. This profile accepts format 1 with space for at least 14 bytes after a data read. It returns the Q-channel position with a no-audio status, control and ADR from the table, the physical track number, index 1, the frame offset within that track and the last FAD. Both frame addresses use three bytes in big-endian order. Completion reports 14 bytes. A missing output mapping leaves the entire reply pending. Raw subcode, catalog and recording codes remain unsupported.

For [REQ_STAT](core/gdrom/gd_stat.omg), R5 addresses four little-endian words. Each is a guest pointer to one aligned output word. The server captures all four addresses on submission and checks all four write translations before publishing any data. Rejected translations leave the command pending, RAM intact and the MMU replacement counter unchanged. A matching completion reports ten status bytes in the third command-check word, without a user-sector transfer or DMA interrupt.

| Output pointer | Data after a service read |
| --- | --- |
| 0 | Status 1 (paused), zero CDDA repeats in bits 8–11 |
| 1 | One-based physical track number including earlier audio tracks |
| 2 | ADR 1 in bits 31–28, control 4 in bits 27–24, absolute FAD in bits 23–0 |
| 3 | Subcode Q index 1 for data inside the mounted track |

The position records the last byte delivered by PIOREAD, DMAREAD or either extended stream. A sector-aligned end reports the final sector read. A PIO exception advances only over bytes published before the fault. A mere refill or initial stream check leaves the position unchanged. Initializing the server or drive clears the position. The command requires a known position, a ready drive and a data track. No CDDA, pregap, lead-out or index changes are inferred. The service tracks data transfers separately from packet I/O.

[KallistiOS](https://kos-docs.dreamcast.wiki/syscalls_8h_source.html) gives the command and status constants. This profile follows [Flycast](https://github.com/flyinghead/flycast/blob/master/core/reios/gdrom_hle.cpp#L530-L578) and [redream](https://github.com/inolen/redream/blob/master/src/guest/bios/syscalls.c#L382-L432) for the four words, nibble order and transfer count. [DreamShell](https://github.com/DC-SWAT/DreamShell/blob/master/firmware/isoldr/loader/syscalls.c#L351-L371) instead uses the TOC byte order for data. The paused status and last-sector policy follow the Flycast [command](https://github.com/flyinghead/flycast/blob/master/core/reios/gdrom_hle.cpp#L547) and [packet](https://github.com/flyinghead/flycast/blob/master/core/hw/gdrom/gdromv3.cpp#L868-L895) models. Selector 4 still reports standby while idle. [Guest checks](tests/gd_stat.omg) exercise output ordering, retries and replay. Actual drive read-ahead and firmware variants need hardware traces.

For [GET_VERS](core/gdrom/gd_version.omg), R5 points to a word holding a byte buffer address. The initialized server captures that address at submission. Selector 2 writes the 27 ASCII bytes of `GDC Version 1.10 1999-03-31` followed by byte `0x02`, without a NUL terminator. This fixed driver profile is independent of mounted media. It reports zero user-sector bytes and issues no DMA interrupt. The destination may be unaligned. A missing, protected or unbacked page leaves the buffer and queued request intact for retry. The [guest tests](tests/gd_service.omg) poll the request before and after completion and place the final byte on a separate page.

For CD-ROM XA set `Table.cd_xa` before appending the tracks. [KallistiOS media types](https://github.com/KallistiOS/KallistiOS/blob/master/kernel/arch/dreamcast/include/dc/syscalls.h#L204-L213) distinguish XA from GD-ROM. All tracks of a [regular CD](https://github.com/KallistiOS/KallistiOS/blob/master/kernel/arch/dreamcast/include/dc/cdrom.h#L253-L264) appear in the low-density area. A request for area 1 fails before acceptance. Sector reads cannot span the gap between sessions.

For GETTOC2, R5 points to two little-endian words holding the area (0 low density or 1 high density) and output pointer. The server writes 408 bytes. The first 99 words retain the original track numbers, with unused slots filled with ones. Data and audio tracks use control 4 and 0 respectively, ADR 1 and a 24-bit absolute frame address. The final three words describe the first track, last track and exclusive lead-out of that area.

For [PIOREAD](core/gdrom/gd_stream.omg), R5 points to the same four words as DMAREAD below, with a guest CPU destination. This profile accepts 1–512 whole 2048-byte sectors within one data track. Selector 2 requests the missing sector window and copies through the SH-4 page mappings. After a guest page exception, retry resumes at the first unwritten byte. Completion reports status 2 and the byte count, without a stream callback or G1 DMA interrupt.

For [DMAREAD](core/gdrom/gd_read.omg), R5 points to four little-endian words holding the starting FAD, sector count, physical destination and test flag (must be zero). Submission reads the block through the SH-4 MMU and retains a copy. This profile accepts 1–8192 whole 2048-byte sectors within one data track, excluding padding and pregaps. The 32-byte-aligned Area 3 destination must fit in backed RAM without crossing a mirror. The server rechecks both ranges and copies the full payload without translating the physical destination. A short or absent window returns `Stop::NeedSectors`. Supply the range from `requested_sectors` and retry at the same PC. Until the copy succeeds the server leaves RAM, request, DMA byte count and Holly status unchanged.

Both extended streams use a [sector cursor](core/gdrom/gd_stream.omg). R5 points to the starting FAD, number of sectors and seek-ahead field (zero only). The entire range must fit in one data track. The first server call requires the initial sector and sets streaming status.

For [DMAREAD_STREAM_EX](core/gdrom/gd_multi.omg), selector 6 reads both descriptor words through the SH-4 MMU. The physical destination must be 32-byte aligned and fit in backed Area 3 RAM without crossing a mirror. The byte count may end inside a sector. The service requires an idle packet interface and a complete window of all touched sectors. On a missing window, use `requested_sectors` with the returned report. Retrying at the same PC rereads the descriptor. No guest clock, MMU replacement counter, byte count, RAM or interrupt state changes while waiting.

Each successful selector 6 copy advances the cursor and posts Holly normal bit 14 synchronously. Selector 5 handles acknowledgement and callback delivery. The PIO callback is separate. A partial copy leaves the request streaming with ATA wait 1. The last copy sets complete with ATA wait 0, so selector 1 returns complete once and then absent. Selectors 6 and 7 return zero on success and -1 for an inactive handle. Zero or excessive byte counts also return -1. Invalid addresses and unsupported modes stop at the service marker. The [guest tests](tests/gd_multi.omg) cover descriptor translation, cross-sector transfers, interrupt acknowledgement, invalid requests and replay after a refill.

For PIOREAD_STREAM_EX, selector 12 accepts a nonempty byte range up to 1 MiB and within the remaining data. The server then needs every sector touched by the range. A missing window requests a refill before copying. Selectors 12 and 13 return zero on success or -1 for an inactive handle. The server reports processing during a queued copy. The final status check returns streaming once with the full count, followed by complete and then absent.

PIO uses CPU addressing, including byte offsets inside a sector. A deliverable SH-4 write exception preserves the already written prefix and vectors into the guest with the service entry in SPC. RTE resumes at the first unprocessed byte. Once a transfer finishes, an installed callback runs as guest code with its argument in R4 and the caller's PR untouched. This tail call replaces the marker's ordinary return path. PIO does not post a DMA interrupt. [Stream tests](tests/gd_stream.omg) exercise short buffers, rejected requests, cross-sector copies, TLB refill by a guest handler, a guest callback and replay.

Missing media, unimplemented calls or a modified marker leave the service unexecuted. A successful high-level DMAREAD sets Holly normal bit 14 synchronously. This models a completed transfer without synthesizing packet-register programming, an ATA interrupt, firmware timing or optical spin-up. Other streaming commands, test reads, aborts and alternate sector sizes remain unsupported. [Service tests](tests/gd_service.omg) cover the installer, aliases, request replay, cross-page transfers, window refill, track boundaries and rejected calls.

## Running and replay

Call `|console|::run(@mutable dc, ram, limit)` with a `u64` instruction budget. A zero budget on a loaded console performs no fetch. The report records the instructions retired by that call and the current PC. The console also maintains the total retired count. Save both the console value and RAM to resume, including midway through a branch and delay-slot pair.

| Stop | Meaning |
| --- | --- |
| `Budget` | The requested instruction count retired. |
| `NoImage` | No executable has been loaded. |
| `Unsupported` | Silicon did not implement the opcode at PC. |
| `SlotIllegal` | A forbidden instruction occupied a delay slot. |
| `AccessFault` | Inspect `fault` and `address` for the failed bus operation. |
| `NeedSectors` | Refill the GD-ROM service sector window and retry. |
| `MapleDmaFault` | A scheduled controller transfer could not run. The report gives the list address and the next CPU PC. |

The [memory map](core/bus/memory_map.omg) treats Area 3 as four mirrors of the same 16 MiB system memory. It models the MMU-disabled external address lines, privilege checks for high addresses and little-endian byte, word and longword accesses. [Silicon](https://github.com/CathedralOS/Silicon/pull/39) handles the SH7750 interrupt controller and three internal-clock TMU channels. The board rejects unclaimed P4 addresses. Failed accesses do not retire. Repeating a run at a fault reattempts the same instruction.

The runner uses [Silicon's paired FMOV port](https://github.com/CathedralOS/Silicon/pull/59) for aligned eight-byte transfers to main RAM and VRAM. The even floating-point register goes at the lower address. Both longwords are checked against the caller's backing before either is written. The [texture window](core/graphics/vram.omg) maps consecutive words to different banks, while the framebuffer view maps them contiguously. See the [Dreamcast memory map](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=19) and [VRAM interleaving](https://www.dreamcast.wiki/VRAM). Wave RAM, device registers and the TA FIFO do not accept paired accesses here. Silicon handles paired stores into the SH-4 queues before dispatching to the memory bus. [Board tests](tests/board.omg) cover the `0xF40A` store, mirrored RAM, short backing, retry and device rejection.

The [Dreamcast hardware specification](https://segaretro.org/images/8/8b/Dreamcast_Hardware_Specification_Outline.pdf#page=8) gives a nominal 200 MHz CPU and 50 MHz peripheral clock. In the direct-entry model, one instruction equals one core tick, so each fourth retirement advances the TMU one peripheral tick. The retirement counter preserves this ratio across run boundaries. The current runner measures instructions and uses the retirement counter as a deterministic bus timestamp. Cycle-accurate scheduling, firmware execution and final audio mixing remain outside this model. The [textured path](#textured-meshes-and-translucent-overlay) covers a limited set of PowerVR commands. Reaching a budget only confirms that instructions executed.

The [SH7750 serial port](https://github.com/CathedralOS/Silicon/pull/49) advances alongside the TMU every fourth retirement. The peripheral clock phase and FIFOs survive split runs. Completed transmissions update `cpu.scif.sent` and `cpu.scif.last`. The default link has no connected peer.

## Holly system bus

[Holly](core/bus/holly.omg) accepts aligned longword accesses to the modeled registers in the physical range `0x005F6800–0x005F6954`. The direct-entry state includes channel 2 and sort DMA configuration, bus arbitration fields, idle FIFO status and interrupt masks. Channel 2 can deliver a [polygon list](#channel-2-polygon-dma) or [upload directly to VRAM](#channel-2-direct-dma). Unsupported launches including sort DMA fault before any data moves or completion signal is set. The PVR and G2 startup masks retain the low 22 normal and four external source bits. No automatic transfer is scheduled. Two write-only ports at `0x005F68A4` and `0x005F68AC` accept aligned longword zero initialization without a latch. Other values, reads and unimplemented offsets fault.

The normal interrupt status includes external and error summaries. Writing ones clears the selected normal and error sources. Each external device must clear its own requests. Maple and AICA DMA completion raise normal bits 12 and 15 respectively.

Before each instruction the board drives the SH-4 active-low IRL inputs from `priority(@dc.system)`. The highest enabled pending level wins. Levels 6, 4 and 2 drive pin patterns 9, 11 and 13, giving INTEVT `0x320`, `0x360` and `0x3A0` in encoded mode. Idle releases all four pins. Silicon arbitrates against internal sources, masks requests according to CPU state and defers acceptance through delay slots. Acceptance leaves the source pending for guest acknowledgement. The diagnostic `cpu.irl_entries` counts accepted external requests, including unsuccessful handler fetches. See the [guest tests](tests/board.omg) for mask changes, arbitration, handler acknowledgement and checkpoint replay. This requires [Silicon #70](https://github.com/CathedralOS/Silicon/pull/70).

## GD-ROM and G1 transfers

[GD DMA](core/gdrom/gdrom.omg) accepts aligned 32-bit register accesses through the physical, P1 and P2 mappings. `GDSTAR`, `GDLEN`, `GDDIR`, `GDEN` and `GDST` are at offsets 0x04, 0x08, 0x0C, 0x14 and 0x18 from `0x005F7400`. The idle start/status port at `0xA05F7418` accepts byte polling and starts as well. Setting start while disabled has no effect. A write to `0x005F74B8` with upper half 0x8843 programs the allowed system memory range. The initial range excludes all RAM. An illegal Area 3 start address clears enable and sets Holly error bit 12. Timing ports retain their settings without simulating bus delays.

The [packet interface](core/gdrom/gd_spi.omg) uses byte task registers and a 16-bit data port. Write PACKET (0xA0) at `0x005F709C` followed by six little-endian words at `0x005F7080`. CD_READ (0x30, 0x20) addresses whole 2048-byte user sectors by frame address (FAD). The start and sector count are 24-bit big-endian fields inside the packet. Set Features bit zero for DMA or clear it for single-sector PIO. TEST_UNIT_READY accepts a supplied sector window. SET FEATURES can record multiword DMA mode 2. No backing data is inferred from a successful executable load.

```omega
let report: |console|::Report = |console|::run_with_sectors(@mutable dc, ram, pixels, sound, first_fad, sectors, limit);
```

Supply a read-only slice of whole contiguous user sectors starting at `first_fad`. For example, a window starting at LBA 45000 has first FAD 45150. Keep the same data available on replay. The ordinary run functions supply no sectors. A DMA packet records `dc.gd.drive.fad` and `dc.gd.drive.sectors`. If the start instruction faults due to missing data, provide a covering window and retry from that PC. For PIO, missing data faults the last packet word or the data read. The host owns file handles, sector decoding and caching.

An enabled direction-one DMA requires a matching complete packet and length, and a single backed, permitted Area 3 destination. An accepted transfer copies the data at the start instruction, advances the address and byte counters at 0xF4 and 0xF8, leaves enable set and raises Holly normal bit 14. GDST reads idle at instruction boundaries. Transfer latency, concurrent DMA, partial copies on overruns, texture and wave targets are unimplemented. The drive raises external bit zero for PIO data readiness and command completion. Status acknowledges the drive request, alternate status at `0x005F7018` leaves it pending, and Holly normal completion is acknowledged separately.

Unsupported packets, missing sector data and mismatched lengths fault without a completion signal. The direct-entry profile uses a ready idle drive, a standby GD data medium when backed, immediate command transitions and no mechanical timing. TOC, audio, sense responses, device reset, raw-sector formats and BIOS calls remain unimplemented.

## Maple controllers

[Maple](core/maple/maple.omg) exposes four ports in `dc.maple.ports`. Port A starts with a neutral [controller](core/maple/controller.omg). Set another port to `|controller|::neutral()` to connect it. A load retains the pad values and resets the DMA registers. Before an instruction slice, update `pressed` (1 = held), `left` and `right` (trigger levels), and `x` and `y` (128 = center). Use bits 1, 2, 3, 4–7, 9 and 10 for B, A, Start, Up/Down/Left/Right, Y and X respectively. Reapply input at the same retirement boundaries on replay.

The [DMA engine](core/maple/maple_dma.omg) handles manual and hardware starts with normal word order. It stages up to 32 descriptors before publishing responses. Table and response addresses must be in backed Area 3 memory within the programmed range. A malformed list stops without writing replies or posting completion. The model accepts start and NOP patterns. The pad reports its identity and current condition, including active-low buttons, and absent devices return no response. Identification fields describe a virtual pad. Successful manual transfers complete during the starting instruction.

With MDEN and MDTSEL both set, the next programmed SPG V-out edge starts a transfer. The scheduler uses the guest pixel clock and recalculates its deadline after changes to timing or trigger settings. It samples the current controllers and descriptor list at the edge, even at the end of a run. A successful transfer sets Holly normal bit 12 and increments `dc.maple.automatic_transfers`. With MSYS bit 12 clear, each V-out edge can start another transfer. With that bit set, software must write bit 0 to the write-only MSHTCL port at `0x005F6C88` to rearm the trigger. Clearing the latch does not launch a transfer or acknowledge a Holly interrupt.

Nonzero hardware delay, reversed word order or a rejected descriptor list returns `MapleDmaFault` at the trigger boundary. A positive-budget retry reattempts the pending transfer before another instruction. The current model omits wire latency, subdevices, light guns and motor feedback.

## Optional revision byte reads

By default, reads of the PowerVR and system bus revision registers require aligned longwords. [Sega's hardware outline, table 2-6](https://www.scribd.com/document/626429325/Dreamcast-Hardware-Specification-Outline) lists four-byte accesses for system control registers and four-byte or 32-byte accesses for TA/PVR registers. It gives no result for narrower reads. The [SH7750 MPX interface](https://www.renesas.com/en/document/mah/sh7750-sh7750s-sh7750r-group-users-manual-hardware#page=563) transmits the access size separately from the address.

Set `board.revision_bytes = true` or use [chd_probe](../../apps/chd_probe/README.md) with `--gdrom-revisions` to try two additional data reads. This option follows [Flycast's separate narrow-read policies](https://github.com/flyinghead/flycast/blob/master/core/hw/holly/sb_mem.cpp#L83-L92) and its [system bus revision value](https://github.com/flyinghead/flycast/blob/master/core/hw/holly/sb.cpp#L622). These are emulator assumptions without a hardware trace.

| Physical address | Register | Optional byte | Ordinary longword |
|---|---|---|---|
| `0x005F8004` | PVR REVISION | `0x00` | `0x11` |
| `0x005F689C` | SB_SBREV | `0x0B` | `0x0B` |

The option survives reload and restore. It leaves privilege and MMU checks intact. No other byte lanes, halfwords, stores or instruction fetches are enabled. The [video tests](tests/video.omg) exercise user mappings, retry and replay.

## G2 and wave memory

Provide 2 MiB of caller-owned wave memory alongside RAM and VRAM by calling `run_with_memory(@mutable dc, ram, vram, wave, limit)`. Include all three slices in a checkpoint. The two earlier entry points leave wave memory unbacked. The SH-4 can access the linear wave memory window at physical addresses `0x00800000–0x009FFFFF`.

The [G2 controller](core/devices/g2.omg) retains four channels of 32-byte aligned address and length settings. Channel zero supports transfers between backed Area 3 RAM and wave memory within the configured address range. With [ADTSEL](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=38) zero, writing one to ADST while enabled starts a manual transfer. ADDIR zero writes to wave RAM and ADDIR one reads it back to system RAM. Both directions advance in 32-byte bursts without FIFO request gating. The last burst sets Holly normal bit 15 and clears enable for a one-shot transfer. Unsupported endpoints, enabled expansion channel starts, automatic triggers, zero lengths and invalid ranges stop before transferring data.

The [transfer clock](core/devices/wave_dma.omg) derives its earliest completion from the [25 MHz, 16-bit G2 bus](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=14). Each 32-byte burst costs 16 G2 cycles or 128 nominal 200 MHz SH-4 ticks. A 4 KiB transfer therefore takes 16,384 ticks in this model. [Flycast](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica_if.cpp) independently schedules the interrupt for large transfers at the same rate, but copies at launch. This board reads and writes each burst on its scheduled edge, including short transfers. Arbitration, turnaround and physical timing remain unverified. [Guest tests](tests/g2.omg) check ADST polling, both directions, a short backing buffer on the due edge and split replay.

### Optional G2 protection register reads

Sega lists [SB_G2APRO at 0x005F78BC](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=39) as write-only. The default rejects reads. Set `board.g2.apro_reads_zero = true` to assume zero on an aligned 32-bit data read at this register or its Area 0 image. This follows [Flycast's write-only registration](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica_if.cpp#L463) and [invalid read response](https://github.com/flyinghead/flycast/blob/master/core/hw/hwreg.h#L98-L102). The physical read value is unverified.

The setting survives a reload or snapshot restore. It leaves the [protected DMA range](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=73), interrupt status and transfer state unchanged. [Guest tests](tests/g2.omg) exercise a translated read after a keyed write, invalid writes, unsupported widths, privilege and replay. The [probe](../../apps/chd_probe/README.md) combines this setting with the two assumed revision bytes under `--gdrom-g2apro-zero`.

### FIFO-controlled AICA uploads

ADTSEL 5 enables FIFO-controlled wave DMA from system RAM to wave memory. Set SB_G2APRO and the channel zero addresses, length, direction and trigger while disabled, enable with SB_ADEN and write one to SB_ADST. It shares the manual transfer clock while the receiver is ready. When retiring an instruction reaches the last edge, the data and interrupt are already visible at that budget boundary.

SB_ADST reads one while a transfer is pending. Read the current device address, root address and remaining length at `0xA05F78C0`, `0xA05F78C4` and `0xA05F78C8`. These return the programmed values when idle. Write one to SB_ADSUSP to suspend or zero to resume. Read bit 4 for stopped status and bit 5 for the transfer request. Clearing SB_ADEN cancels the pending upload without posting completion. The model rejects changes to active channel registers other than suspend and disable.

The AICA FIFO starts empty. To model an unavailable receiver, set `board.system.aica_fifo_busy` at a guest clock boundary. This raises SB_FFST bit zero and prevents transfer. Returning to empty or releasing suspension restarts a full burst interval. Save the console, RAM and wave contents together. Missing backing at a due edge returns `WaveDmaFault`. Retry with the restored backing to finish that burst before the next instruction. [Guest tests](tests/wave.omg) cover status polling, partial progress, pin changes, suspension, cancellation, retry and replay.

This timing model excludes G2 arbitration, wait states and sound synthesis. The receiver stays ready unless the caller drives the pin. Illegal DMA programming stops explicitly without modeling all hardware error interrupts.

### AICA sound CPU

A direct executable starts with ARM reset deasserted and no resident sound program. The [sound processor](core/devices/aica.omg) starts only after the guest asserts reset and then releases it through bit 0 of `0x00702C00`. The first assertion resets the CPU state and clears its step counter, fractional clock and cycle debt. Repeated writes of the same level do not restart execution. A reset preserves wave memory. Set `dc.aica.disabled = true` before loading to retain the latch-only behavior. Loading preserves this flag while starting a new machine.

The Silicon ARM7DI starts at ARM address zero. Its 24-bit [bus](https://github.com/flyinghead/flycast/blob/master/core/hw/arm7/arm_mem.h#L10-L42) maps the low 8 MiB to four mirrors of the same caller-owned 2 MiB sound RAM that the SH-4 sees at `0x00800000`. The ARM accepts little-endian byte and word data, with word fetches only. [KallistiOS](https://github.com/KallistiOS/KallistiOS/blob/master/kernel/arch/dreamcast/sound/arm/aica.h) addresses registers at ARM `0x00800000`. This profile reads the existing reset and mode lanes at offset `0x2C00`. Unsupported MMIO and missing backing stop the console as `SoundCpuFault`. The report retains the SH-4 resume PC, faulting ARM opcode and failed address. Inspect `dc.aica.fault` for the CPU-specific record. The stop persists until reload. A transfer earlier in the same ARM instruction can already have reached the bus.

The [nominal audio clock](https://segaretro.org/images/8/8b/Dreamcast_Hardware_Specification_Outline.pdf#page=32) is modeled as 22,579,200 Hz. From the release boundary the phase increases by 1,764 per subsequent SH-4 tick, consuming 15,625 for one ARM cycle. The first instruction issues nine ticks after release. A step makes its bus effects visible on issue and consumes its remaining CPU-reported cycles before another issue. Maple and G2 transfers due on a boundary precede the ARM, including on the last tick of a slice. A failed transfer defers that boundary until retry. The cycle ratio is deterministic. [Actual throughput](https://iamsh4.github.io/dc-manatee/hardware.html) depends on arbitration, synthesis and DSP activity. IRQ remains inactive. The [sound interrupt controller](#aica-timers-and-interrupt-delivery) drives FIQ.

Save the entire console, including `dc.control` and `dc.aica`, together with RAM, VRAM and wave memory. [Guest tests](tests/aica.omg) exercise ARM code uploaded by the SH-4, a two-way word and byte exchange, reset, instruction debt, split execution, disabled execution and precise stops. Sound CPU progress alone does not establish audio or gameplay.

### Idle AICA mixer and channel setup

`dc.output` keeps the master controls and the 64 idle channel blocks with the console. Both CPUs access this state, using SH-4 base `0x00700000` and ARM base `0x00800000`. Low byte, high byte and aligned word transfers operate on the low 16 bits of each four-byte slot, following [Flycast's ARM register handling](https://github.com/flyinghead/flycast/blob/master/core/hw/arm7/arm_mem.cpp#L42-L76). The SH-4 also supports halfwords. [Master volume, DAC18B and mono](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica.h#L24-L34) are latched at offset `0x2800`. Memory-size changes, reserved bits and reads of the low byte containing the unverified chip revision are refused.

[Channel setup](core/devices/voices.omg) supports the [KallistiOS idle sequence](https://github.com/KallistiOS/KallistiOS/blob/master/kernel/arch/dreamcast/sound/arm/aica.c#L28-L41), including clearing slots at four-byte strides, a release rate of 31 at channel offset `0x14`, and setting KYONEX in the first word. Both processors can read and program the low halfwords through channel offset `0x44`. The [channel layout](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/sgc_if.cpp#L221-L357) defines the sample and loop addresses, envelopes, pitch, LFO, sends, pan, total level and filter parameters. Parameter writes with reserved bits set fault before changing the register. The reserved tail accepts only the zero clear sweep and rejects reads. These settings remain latched while the channels are idle. Each channel contributes its KYONB bit to a 64-bit pending set. As in the [Flycast sound generator](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/sgc_if.cpp#L886-L904), each KYONEX strobe samples the whole set including the triggering write and clears the strobe. The model accepts all-off strobes on the idle channels. A strobe requesting any active voice faults before the triggering write commits. KallistiOS provides an example of guest programming and Flycast provides an independent implementation reference. The initially idle voices and zeroed register state are deterministic direct-entry assumptions without console measurements. Voice playback, envelope clocks and final mixing are pending.

The four [internal DMA registers](https://manuals.plus/m/d260f79355dbff7664bdab58c9b8c9bc4b04fa272fdfc7c933ea28a47a167836.pdf#page=8) at offsets `0x2880` through `0x288C` share the same low-halfword access rules. The board retains DMEA, DGATE, DRGA, DDIR and DLG for setup and readback. Writes to test or reserved bits fault. Setting [DEXE](https://manuals.plus/m/d260f79355dbff7664bdab58c9b8c9bc4b04fa272fdfc7c933ea28a47a167836.pdf#page=16) faults before changing the control word. Internal transfer execution and completion interrupts remain unimplemented. Holly G2 wave transfers use a separate engine.

The [idle channel monitor](core/devices/voices.omg) is shared by SH4 and ARM. Select a slot with byte `0x280D` or bits 13–8 at `0x280C`. Wider writes also send the low byte to MIDI output. The filter selector must be clear. Reads at `0x2814` return sample position zero. At `0x2810` a released, silent slot reports stage 3 and attenuation `0x1FF8`. The loop flag starts set independently for all 64 slots. Reading the high byte or the whole register acknowledges only the selected slot. No active channel can start or generate a later loop yet.

The [AICA manual](https://manuals.plus/m/d260f79355dbff7664bdab58c9b8c9bc4b04fa272fdfc7c933ea28a47a167836.pdf#page=15) specifies monitor fields and read-to-clear behavior. Initial release and loop flags follow [MAME initialization](https://github.com/mamedev/mame/blob/master/src/devices/sound/aica.cpp#L491-L501) and [silent attenuation](https://github.com/mamedev/mame/blob/master/src/devices/sound/aica.cpp#L766-L795). [Flycast](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/sgc_if.cpp#L1424-L1447) clears the flag only for reads including bit 15. The power-on values are modeling assumptions pending hardware measurements.

With no MIDI cable attached the input stays empty. Writes to the low byte of `0x280C` queue a byte without changing the selected monitor slot. Only occupancy and phase are observable. Offset `0x2808` reports [MIEMP, MOEMP and MOFUL](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica.h#L43-L49). The output [empty transition](https://manuals.plus/m/d260f79355dbff7664bdab58c9b8c9bc4b04fa272fdfc7c933ea28a47a167836.pdf#page=17) sets pending bit 9 for both processors. The next accepted byte cancels both requests while a captured FIQ still needs acknowledgement.

The [sample clock](core/devices/aica_irq.omg) advances transmission by 125/1764 of a byte per edge, modeling 31,250 bits per second with ten bits per byte. The four-byte output capacity and sample-edge timing are unverified hardware assumptions. A full buffer rejects the entire write before either lane changes. No MIDI data reaches the host.

### AICA return routing

The SH-4 and ARM share 18 output routing registers at AICA offsets `0x2000–0x2044` with a four-byte stride. The first 16 slots correspond to the DSP returns. The last two correspond to external left and right. Bits 0–4 retain EFPAN and bits 8–11 retain EFSDL. A byte access selects its own lane. Aligned halfword and word accesses use the same low 16 bits, subject to the CPU's available widths. Writes setting reserved bits in those 16 bits fault before mutation. Offset `0x2048`, upper lanes and instruction fetches remain unsupported.

`dc.output.routes` is saved with the console. A fresh direct load starts all routes at zero. Asserting ARM reset does not erase prior mixer setup. The [register base](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica_mem.cpp#L8-L21), [field positions](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica.h#L293-L304) and [route assignments](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/sgc_if.cpp#L1487-L1499) follow Flycast, an independent emulator. The zeroed direct-entry profile follows [Flycast initialization](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica_mem.cpp#L198-L201). This models writable state without a physical reset measurement or evidence of the values a console BIOS would leave. [Tests](tests/aica.omg) verify nonzero cross-CPU readback and updates, lane isolation, bounds and replay. The routes have no audio source or generated output yet.

### AICA DSP execution

The SH-4 and ARM share [DSP state](core/devices/aica_dsp.omg) in `dc.output.dsp`. New direct loads zero these registers. ARM reset preserves them. The [register layout](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica.h#L214-L258) uses four-byte slots with the same low-halfword lane rules as the mixer. COEF has 128 slots from `0x3000`, MADRS 64 from `0x3200`, and MPRO 512 from `0x3400`. Four MPRO slots hold a single instruction. The processor register file is `dc.output.dsp.data_file`. The board tracks writes and nonzero program slots separately.

The [split register interface](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica_mem.cpp#L38-L72) uses two slots per element. TEMP has 128 elements from `0x4000` and MEMS has 32 from `0x4400`. For each 24-bit value, bits 7–0 occupy the first slot and bits 23–8 the second. MIXS has 16 elements from `0x4500` with a four-bit low part and a 16-bit high part. [Writes](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica_mem.cpp#L123-L186) preserve the other part. Unused high bits of a split part read zero. The separate EFREG return registers follow MIXS.

The [nominal 44.1 kHz](https://iamsh4.github.io/dc-manatee/hardware.html) sample clock derives from absolute SH-4 ticks, starting at tick zero. The first edge occurs at tick 4,536. Each edge follows ARM issue and precedes returning a completed budget. An [empty program](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/dsp.cpp#L113-L142) leaves the DSP idle. On each active edge the [Silicon interpreter](https://github.com/CathedralOS/Silicon/tree/14b77c20dd0226dc2f3e804f09e63cb65aa738e4/processors/aica_dsp) runs 128 slots using the board's wave RAM with a 21-bit byte address. A completed edge clears accumulated MIXS inputs, records its absolute tick and only then advances the audio timers. Revisiting that tick from another budget never reissues the program. Keep the pipeline, last report, completed tick, register file and shared wave RAM together for replay.

The effect registers retain their previous values until the DSP or a bus write replaces them. No active voice synthesis, final mixer or speaker playback is provided. This functional ordering, the initial zero rotation and the absence of interleaving inside the 128-slot sample are model assumptions. The [AICA hardware manual, pages 33–39](https://manuals.plus/m/d260f79355dbff7664bdab58c9b8c9bc4b04fa272fdfc7c933ea28a47a167836.pdf#page=33) describes parallel operations and the register file. The model leaves external inputs silent.

`SoundDspFault` preserves the first unexecuted slot. If the wave slice lacks either lane, supply the backing and resume the same tick. Earlier slots remain committed. An invalid input or transfer timing still stops explicitly. [Synthetic tests](tests/aica_dsp.omg) cover signed coefficients, a guest-controlled effect written to wave RAM, SH-4 readback, retry with a longer slice and split replay. A successful effect calculation alone supplies no evidence of audible game sound.

### AICA timers and interrupt delivery

The [AICA interrupt controller](core/devices/aica_irq.omg) keeps separate SCI and MCI request banks. The [common registers](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica.h#L7-L22) at offsets `0x289C–0x28A4` route sound CPU interrupts. The corresponding main CPU registers are at `0x28B4–0x28BC`. In each bank the first register holds the 11 enable bits, the second reports pending sources and the last accepts write-one clears. Only pending bit 5 is software-settable. Writing a one requests that bank's interrupt independently of its enable. The [enable and clear rules](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica.cpp#L157-L199) permit masking a pending source without losing it. Writes accept aligned low halfwords or words using the available CPU widths. The [three 8-bit level registers](https://github.com/mamedev/mame/blob/master/src/devices/sound/aica.cpp#L120-L147) at `0x28A8–0x28B0` also accept low-byte writes. Clear-register reads, other byte writes and unmapped neighbors fault.

The ARM receives FIQ through the Silicon interrupt pins. When the latch is free, the [lowest enabled pending bit](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica.cpp#L16-L59) selects the bit from each level register, using index 7 for sources 7 and up. Those three bits form the latched level L. [ARM register L](https://github.com/flyinghead/flycast/blob/master/core/hw/arm7/arm_mem.cpp#L16-L70) reads at offset `0x2D00`. Writing bit 0 at `0x2D04` (M) releases FIQ and immediately resamples active sources. Clearing a source leaves the latched FIQ asserted until M acknowledges it. The last level remains readable. These two registers are ARM-only. The [MCI output](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica.cpp#L61-L76) drives [Holly external bit 1](https://github.com/flyinghead/flycast/blob/master/core/hw/holly/holly_intc.h#L36-L39) on changes without disturbing other external sources.

[Timers A, B and C](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica.h#L320-L388) use four-byte slots at `0x2890–0x2898`. Each counter increments after `2^n` sample edges, where bits 10–8 hold n. Changing n restarts that divider. Writing the counter alone preserves its phase. The 8-bit counters wrap independently and set pending bits 6, 7 and 8 respectively in both banks. Each [sample interval](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica.cpp#L90-L104) also sets bit 10. The current profile produces no other hardware requests. It models no internal sound DMA, external input or MIDI events.

Direct entry assumes zeroed timers and enables. Each successful nominal sample edge follows ARM issue, advances timers once, then updates Holly before the next SH-4 instruction, including across split budgets. A blocked DSP sample stops before that edge commits. Save `dc.output.irq` with the rest of the console. The event ordering, prescaler behavior and simultaneous-source priority follow the stated model and independent emulator references without physical measurements. [Tests](tests/aica_irq.omg) cover a guest FIQ handler and exception return, split replay, acknowledgement with a second pending source, independent request clearing, prescaling and Holly routing.

### AICA ring setup and diagnostic writes

Both CPUs see the DSP ring control at offset `0x2804`. [RBP and RBL](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica.h#L35-L41) use bits 11–0 and 14–13 respectively. The board rejects bit 12 and the TESTB0 bit before any change, preserving the other byte on a partial write. The [ring address helper](core/devices/aica_dsp.omg) wraps the word index within [8, 16, 32 or 64 Kwords](https://github.com/mamedev/mame/blob/master/src/devices/sound/aica.cpp#L577-L578), converts it to bytes, adds RBP in [2 KiB pages](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica_mem.cpp#L79-L88) and wraps the result within 2 MiB of wave RAM. See also the [MAME word-address calculation](https://github.com/mamedev/mame/blob/master/src/devices/sound/aicadsp.cpp#L265-L279). Setting the ring leaves the RAM itself untouched. Ring register readback and page alignment follow emulator behavior and lack a hardware capture. [EFREG slots 0–15](https://github.com/mamedev/mame/blob/master/src/devices/sound/aica.cpp#L905-L908) store low halfwords from `0x4580` to `0x45BC` with [readback](https://github.com/mamedev/mame/blob/master/src/devices/sound/aica.cpp#L984-L987). The mixer still produces no audio.

By default the two reserved ranges and both external input slots reject reads and writes. For diagnostics only, set `dc.output.padding.enabled` before loading. This option records writes in [separate storage](core/devices/aica_padding.omg) for slots `0x3300–0x33FC`, `0x3C00–0x3FFC` and `0x45C0–0x45C4`. Slot spacing is four bytes. Aligned 16- and 32-bit stores record the low halfword. Byte stores merge only at offsets 0 and 1 in each slot. The records cannot feed the guest, DSP or mixer. Reads still fault.

Setting `dc.output.padding.extended` **in addition** captures one more slot at `0x45C8` under the same lane rules. A guest trace showed a single write there. Its effect on hardware remains unknown. The default and basic capture profiles still fault at `0x45C8`, and every profile rejects `0x45CC`. Loading preserves both options and clears all records. Checkpoint the complete console to retain slot contents, total and nonzero writes, last offset and the count of writes to the trailing slot.

[MAME](https://github.com/mamedev/mame/blob/master/src/devices/sound/aica.cpp#L861-L884) describes a software clear through the first gap and flags the second as undocumented. [Flycast](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica.h#L214-L258) defines both as padding and maps EXTS immediately after EFREG. Its [general register storage](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica_mem.cpp#L182-L191) accepts writes where [MAME describes EXTS as read-only](https://github.com/mamedev/mame/blob/master/src/devices/sound/aica.cpp#L905-L909). These independent emulators establish useful diagnostic boundaries. Physical write effects, aliasing and readback for the captured ranges remain unverified. [Tests](tests/aica_dsp.omg) cover geometry, faults, cross-CPU ring access and split replay with capture enabled.

### AICA real-time clock

The [RTC](core/devices/rtc.omg) counts whole seconds in a wrapping 32-bit register. Each console starts at 2000-01-01 00:00 local time. To choose a different value, assign `dc.rtc = |rtc|::create(seconds)` before loading, using seconds since 1950-01-01 00:00 local time. Loading preserves the seconds and fractional phase and restores write protection. The console snapshot also preserves the enable bit and last sample tick.

The clock advances once per 200 million guest ticks. It samples the retirement counter at each access and at the end of a run. Host time, pauses and time spent running another console have no effect. The two halves can straddle a second boundary. The model omits electrical uncertainty during rollover and battery discharge.

Use aligned 32-bit data accesses at `0x00710000` (high half), `0x00710004` (low half) and `0x00710008` (write enable), or their Area 0 images. Only the lower 16 bits carry data. Set enable bit 0, write the low half to reset the subsecond phase, then write the high half to restore protection. The model ignores locked counter writes and returns zero on reads of the write-only enable port. [Guest tests](tests/rtc.omg) cover this sequence, split reads, replay, wraparound and invalid accesses.

### Empty expansion bus

The default `board.g2.expansion` is `Expansion::Empty` from [core/devices/g2.omg](core/devices/g2.omg). The selection survives loading a new executable. With no expansion target attached, aligned CPU byte, word and longword data accesses at physical `0x01000000–0x01FFFFFF` and its image `0x03000000–0x03FFFFFF` time out. Each timeout sets G2TOCINT in Holly ISTERR bit 27. Guest software can mask the interrupt, observe the error summary in ISTNRM and clear the source by writing a one to that ISTERR bit. The timeout latch coalesces repeated requests. The board records the number of CPU timeouts, the write count, the first and last bus addresses and the final transfer width.

The functional model reports a timeout at the access instruction boundary. A store retires with no device to retain its payload. The returned read data is **assumed zero** as in Flycast with no broadband adapter. Sega documents the error signal and leaves these data bits unspecified. Set `board.g2.expansion` to `Expansion::Strict` to stop on the first such access with the previous unmapped fault. Neither policy supplies DMA, instruction fetches, paired transfers or an Area 5 device. The G2 timeout registers at `0x005F7890–0x005F789C` retain 12, 12, 8 and 8 bits. DS and TR reset to `0x3FF`. The model omits FIFO timing, elapsed bus wait cycles and validation of prohibited debug settings. The [guest tests](tests/g2.omg) check level 4 interrupt delivery, acknowledgement, unsupported access faults and split-run replay.

### Modem identification

The [modem slot](core/devices/modem.omg) exposes an identification window at physical `0x00600000–0x006003FF` and its image at `0x02600000` through the SH-4 address aliases. Byte reads select one of two fields by address bit 2. At offset 0 the region is 2 for the default `Rockwell336Us` profile and 1 for `Rockwell336Japan`. At offset 4 the high nibble identifies Rockwell and the low nibble selects 33.6 kbps, giving `0x10`. This pair repeats every eight bytes. The board never selects a profile based on the disc.

Set `board.modem` using `Profile` from `core/devices/modem.omg`. The selection survives loading a new executable and is part of each snapshot. `Profile::Unmapped` retains strict bus faults for the entire slot. Wider accesses, fetches, writes and controller accesses from offset `0x400` remain unsupported. The [G2 tests](tests/g2.omg) check guest reads through aliases, profile changes, replay, privilege and bus faults. There is no modem protocol, line state, expansion device or networking.

## Video connector

The [connector](core/graphics/display/cable.omg) defaults to VGA. Call `connect(@mutable dc, |cable|::Cable::Rgb)` or select `Composite` to change it. Pins 8 and 9 on SH-4 port A report VGA (0), RGB (2) or composite (3) when read as inputs. A successful direct load preserves the connector, sets the display mode latch to the cable code and clears the ARM reset request. The initial scan geometry remains VGA until guest software programs it.

A later connector change affects the pins only. Guest software can copy the sensed code into bits 8 and 9 of `0xA0702C00`. A byte write at offset one updates the full mode byte. Bit zero of the low byte latches the ARM reset request. Aligned 16- and 32-bit accesses combine the two lanes. Upper bits read as zero. The model records these outputs for replay. The [sound processor](#aica-sound-cpu) observes this latch. Audio synthesis and an analog encoder remain outside this model.

## Supplying missing sectors

On an access fault, `requested_sectors(@dc, report)` may identify a candidate data window at a pending DMA start or final PIO packet word. A zero count means the host should stop. Supply the complete range to `run_with_sectors` and retry only if the range was missing. Keep the window alive for subsequent PIO reads. The retry checks the packet, target range and actual store again. Host reads never advance the guest clock.

## PowerVR display registers

Start at [display.omg](core/graphics/display/display.omg) for status reads and interrupt deadlines. Follow [scan_clock.omg](core/graphics/display/scan_clock.omg) for scan geometry, half-dot timing and comparator crossings, or [scanout.omg](core/graphics/display/scanout.omg) for framebuffer pixels.

The [display bus](core/graphics/display/display_bus.omg) and [palette controller](core/graphics/pvr.omg) accept aligned SH-4 longword data accesses at the following physical offsets from `0x005F8000`, including their P1 and P2 aliases. Unmapped offsets, unsupported widths, instruction fetches, writes to SPG_STATUS, strip buffer mode and external sync requests fault before mutation.

| Offsets | Model |
| --- | --- |
| `0x000–0x004` | ID and revision are read-only and return `0x17FD11DB` and `0x11`. Aligned longword stores complete without affecting either register. |
| `0x008` | SOFTRESET retains the low three pins until released. Direct entry starts with the pins released. |
| `0x014` | STARTRENDER writes execute the supported [display list](#drawing-from-a-core-display-list) in VRAM. Reads fault. |
| `0x020`, `0x02C–0x030` | PARAM_BASE and REGION_BASE retain 24-bit byte addresses aligned to 1 MiB and 4 bytes respectively. SPAN_SORT_CFG retains bits 0, 8 and 16. |
| `0x040` | VO_BORDER_COL retains the 24-bit color and chroma bit. |
| `0x044–0x054`, `0x05C–0x064` | Framebuffer read and write formats, field offsets, write stride and read dimensions. |
| `0x068–0x06C` | Write clip limits are inclusive, with 11-bit X and 10-bit Y coordinates. `inside_clip` rejects inverted ranges. |
| `0x074–0x08C` | Shadow scale, culling, parameter configuration, pixel sample offset, perpendicular comparison value, background depth and background tag. Floating-point values retain the submitted bits. |
| `0x098` | ISP_FEED_CFG retains the two cache fields, discard control and screen-wide pre-sort bit. |
| `0x0A0–0x0A8` | SDRAM refresh, arbitration and configuration retain written words. Memory timing is unchanged. |
| `0x0B0–0x0C0` | Two 24-bit fog colors, a 16-bit density and two 32-bit clamp colors. |
| `0x0C4` | SPG_TRIGGER_POS retains two 10-bit counts. No external trigger is generated. |
| `0x0C8` | SPG_HBLANK_INT selects the horizontal count in bits 16–25. Mode 0 matches the vertical count in bits 0–9. Mode 2 matches each horizontal line. Modes 1 and 3 fault. |
| `0x0CC` | SPG_VBLANK_INT compares the vertical count with bits 0–9 for V-in and 16–25 for V-out. |
| `0x0D0–0x0E0` | SPG control, horizontal and vertical blank windows, counter limits and sync widths. |
| `0x0E4` | TEXT_CONTROL retains the written word. For a linear texture with stride selection, `texture_pitch` returns bits 4–0 times 32 in texels. |
| `0x0E8–0x0F0` | Video output control and start offsets. |
| `0x0F4` | SCALER_CTL retains the vertical factor, horizontal scale and interlace bits. |
| `0x108` | PAL_RAM_CTRL selects the palette format with bits 0–1. |
| `0x10C` | SPG_STATUS reports the vertical count in bits 0–9, field in bit 10, blank in bit 11 and horizontal and vertical sync in bits 12–13. |
| `0x110` | FB_BURSTCTRL retains the written configuration word. |
| `0x118` | Y_COEFF retains the written filter coefficient word. Renderer downsampling is unimplemented. |
| `0x11C` | PT_ALPHA_REF retains an 8-bit punch-through threshold. |
| `0x124–0x130` | TA object-list and ISP/TSP parameter bases and limits. |
| `0x134–0x138` | Read-only TA_NEXT_OPB and TA_ITP_CURRENT after initialization or complete DMA output. |
| `0x13C–0x144` | Global tile clip, object block allocation and list initialization. |
| `0x164` | TA_NEXT_OPB_INIT sets the start of the extra object blocks. |
| `0x200–0x3FC` | The fog table has 128 longword slots, each holding two 8-bit endpoint coefficients. |

[Sega's register descriptions](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=340) mark ID and REVISION read-only and leave the bus response to a store unspecified. The board follows Flycast's [four-byte dispatch](https://github.com/flyinghead/flycast/blob/master/core/hw/holly/sb_mem.cpp#L196-L201) and [discard of stores to these two registers](https://github.com/flyinghead/flycast/blob/master/core/hw/pvr/pvr_regs.cpp#L121-L124). This behavior is an emulator assumption without a hardware capture. Byte and halfword stores still fault even with optional revision reads enabled. The [video tests](tests/video.omg) cover translated stores, SH-4 protection, reset, readback and retry.

Clip and scaler setup affect the renderer's destination. Direct CPU writes to VRAM and framebuffer reads bypass them. No scaling or burst timing is simulated. Direct entry uses scaler `0x400` and burst control `0x90639`.

A successful load selects the VGA timings in Sega's display table, 858 dots by 525 lines at 27 MHz. Framebuffer reads start disabled. The [display state](core/graphics/display/display.omg) belongs to `Console` and is included when copying it. Call `framebuffer(@dc.display)` to inspect the configured field addresses, pixel format, active row bytes, row count and byte pitch.

The scan generator starts with horizontal and vertical interrupt controls `0x031D0000` and `0x00150104`. The comparators run independently of blank windows and framebuffer enable. A V-in, V-out or horizontal match sets Holly normal bit 3, 4 or 5 respectively. The board accounts for elapsed matches before changing timing, accessing Holly or returning a run. Repeated events coalesce until the guest writes ones to ISTNRM. Enabled scan sources also schedule a guest-clock deadline before instruction fetch. Display programming, interrupt masks and acknowledgement refresh the deadline. The [display tests](tests/display.omg) cover the edge timestamps, interlaced field parity, acknowledgement and split runs. The [Maple tests](tests/maple.omg) cover trigger timing, guest clock changes, rearming through an SH-4 page mapping and split-run replay.

## Tile accelerator input

Writing `0x80000000` to TA_LIST_INIT snapshots the [TA registers](core/graphics/ta/ta.omg) and clears the input stream. The object and parameter areas must be disjoint and fit in 8 MiB VRAM. An initial setup with all five lists disabled establishes the current pointers but accepts no polygons.

Fixed blocks for enabled lists advance from TA_OL_BASE. TA_ALLOC_CTRL bit 20 selects the [direction for additional blocks](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=170). In ascending mode, a nonzero TA_NEXT_OPB_INIT must be between the fixed end and TA_OL_LIMIT. In descending mode, TA_OL_LIMIT is the lower bound. A nonzero cursor can lie between that bound and TA_OL_BASE or at or above the end of the fixed blocks. Both the fixed area and the reservation up to the cursor must fit in VRAM without overlapping parameters. The writer still uses only fixed blocks. It preserves zero on cursor readback. These bounds and disabled-list initialization are model assumptions based on guest register sequences. A failed initialization preserves the previous frame. `block_address(@dc.pvr.ta, list, x, y)` locates the first object pointer block for a tile or returns `EMPTY` for a missing block.

`burst(@mutable dc.pvr.ta, physical, bytes)` accepts a complete aligned 32-byte transfer at `0x10000000–0x107FFFFF` or `0x12000000–0x127FFFFF`. The [decoder](core/graphics/ta/ta_packets.omg) handles single-volume packed polygons in opaque, translucent and punch-through lists. It accepts vertex types 0, 3 and 4 and preserves floating-point bit patterns. Each triangle result carries three vertices in arrival order, winding parity, a strip-end flag and the polygon state. Unsupported formats and invalid sequences leave the stream unchanged. A caller must consume each result before advancing.

A later global parameter can replace an unused polygon header before the first vertex. The first header selects the list. The replacement supplies the polygon state without allocating any geometry for its predecessor. This agrees with the [Flycast polygon parser](https://github.com/flyinghead/flycast/blob/master/core/hw/pvr/ta_vtx.cpp#L527-L548) and a guest command sequence observed in a diagnostic run. No hardware capture was available. Changing headers partway through a strip remains unsupported.

The standalone decoder returns packets without writing VRAM. [TA tests](tests/ta_input.omg) cover the register path from SH-4 instructions, Sega's block address example, invalid input, reset and replay from mid-strip. Scalar writes to the FIFO fault. The board routes complete packets from channel 2 DMA and the SH-4 store queues through the same polygon decoder and tile writer.

### Empty polygon lists

[KallistiOS](https://github.com/KallistiOS/KallistiOS/blob/master/kernel/arch/dreamcast/hardware/pvr/pvr_scene.c#L274-L339) submits a blank global parameter for unused lists. The writer accepts a supported packed header followed by end-of-list without vertices. The first header selects the enabled list. End-of-list requires an active list and no partial strip. Each enabled list may finish once per initialization. Opaque lists accept geometry. Channel 2 can also send up to two translucent strips. Punch-through and both modifier lists must be empty. Modifier lists accept a blank global parameter followed by EOL. Group enable, [strip length](https://github.com/KallistiOS/KallistiOS/blob/master/kernel/arch/dreamcast/include/dc/pvr/pvr_header.h#L165-L178) and Gouraud flags may be present. Modifier vertices remain unsupported.

An empty list writes an end link to its own first block in every tile. It preserves previously written lists, strip records and the parameter cursor. Both store queues and channel 2 latch the corresponding [Holly event](https://github.com/KallistiOS/KallistiOS/blob/master/kernel/arch/dreamcast/include/dc/asic.h#L54-L61) at normal bit 7 for opaque, 8 for opaque modifiers, 9 for translucent, 10 for translucent modifiers or 21 for punch-through. Channel 2 also sets DMA completion bit 19. [List tests](tests/ta_lists.omg) cover distinct strides, changing the list order, reserved space, repeated packets, failed transfers and retry. A [guest DMA test](tests/ta_guest.omg) follows a stored strip with a blank translucent list and then renders the opaque pixels.

### Channel 2 direct DMA

[Direct uploads](core/bus/direct_dma.omg) use the SH-4 channel 2 source and the Holly start register. Set SB_C2DSTAT to a 32-byte boundary in `0x11000000–0x117FFFFF` or `0x13000000–0x137FFFFF`. SB_LMMODE0 or SB_LMMODE1 selects the texture or framebuffer view as for [store queues](#sh-4-store-queues). The source must fit in the first 16 MiB of Area 3. The entire transfer must fit one 8 MiB destination window and all referenced RAM and VRAM spans must be backed.

On success SAR2 and SB_C2DSTAT advance by the byte count, DMATCR2 and SB_C2DLEN become zero, CHCR2.TE is set and Holly normal bit 19 latches. This path needs no polygon list. It leaves TA state and list interrupts unchanged. An unsupported span or mismatched transfer count leaves the start instruction available for retry.

### Channel 2 polygon DMA

The [TA writer](core/graphics/ta/ta_output.omg) accepts one complete supported list per transfer. Use an aligned source in the first physical 16 MiB of Area 3. Program SH7750 DMAOR with DDT and DME set, SAR2, DMATCR2 in 32-byte units and CHCR2 `0x12C1` or `0x12C5`. Set SB_C2DSTAT to either polygon aperture and SB_C2DLEN to the matching byte count. Write one to SB_C2DST at `0xA05F6808`. Supply VRAM through the same runner used for rendering.

Channel 2 can begin an opaque list with packed textured Gouraud strips. Each triangle expands to the same 21-word record as a store-queue submission, including reversed edge order for odd triangles. Adjacent records share a Skip 3 array pointer when contiguous in a tile. The DMA path stages the entire list before writing VRAM and supports at most 64 records and 16 triangles per tile.

The writer truncates nonnegative finite screen coordinates for tile selection, uses the inclusive bounding rectangle and discards triangles outside the global tile clip. Each addressed list receives an end link in every tile. Use PARAM_BASE zero for the flat opaque path. The CPU supplies the region array and background separately.

The [group control field](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=180) selects the [strip partition size](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=164). For packed opaque polygons the writer supports the following [object pointers](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=199) with Skip set to 1.

- A single triangle ending on its third vertex occupies 15 words. Contiguous independent triangles share an array pointer.
- With Strip_Len code 1, a piece containing triangles ABC and CBD occupies 19 words. The ISP, TSP and TCW words precede A, B, C and D in arrival order. Each vertex contributes X, Y, Z and packed color. A tile gets one strip pointer with the start address in words and bits 30 and 29 selecting the first and second triangle independently. If D continues the strip, the next piece starts with C and D. A final singleton uses the single-triangle layout above.

Success advances SAR2, clears DMATCR2 and SB_C2DLEN, sets CHCR2.TE and preserves SB_C2DSTAT. TA_ITP_CURRENT advances by 60 bytes per stored singleton and 76 per stored pair. TA_NEXT_OPB stays at its initial value. For opaque DMA, Holly normal bits 7 and 19 latch together. The [guest tests](tests/ta_guest.omg) submit 14 bursts, inspect tile bins and pointers, check the overlapping red and green triangles against all 16 expected RGB565 samples and verify split-run replay and retry.

The translucent list can hold a flat four-vertex strip with Strip_Len code 3 and a textured four-vertex strip with code 1. These occupy 19 and 27 words respectively. The textured pointer uses Skip 3 and the vertices include 32-bit U and V before the packed color. The renderer accepts either strip alone or the flat strip followed by the textured strip.

This synchronous DMA model caps input at 257 bursts, 64 stored pieces and 40×15 tiles. The [tile lists](core/graphics/ta/ta_objects.omg) hold up to 16 triangles per tile within the first allocated block, reserving its last slot for an end link. The parameter limit is exclusive. Split transfers, additional blocks, textured opaque DMA, shadowed objects, other nonterminal third vertices outside code 1, discontiguous singleton arrays without an intervening strip pointer, negative coordinates and incomplete lists stop before publishing any output. The model omits bus latency, hardware overflow interrupts and partial DMA on error. Rendering has further restrictions below.

## PowerVR tile and fog setup

The [ISP setup](core/graphics/isp.omg) starts with FPU_PARAM_CFG `0x0007DF77`, HALF_OFFSET 7, ISP_FEED_CFG `0x00402000` and PT_ALPHA_REF 255. Pass a region control word to `tile(@dc.pvr.isp, control)` to decode pixel coordinates, depth clear, last-region flag and sort mode. Type 1 uses five words per region and the screen-wide sort bit. Setting FPU_PARAM_CFG bit 21 selects a six-word type 2 region with a punch-through list and a per-region sort bit. `punch_through(@dc.pvr.isp, alpha)` accepts alpha at or above the reference.

For a nonnegative finite binary32 reciprocal depth, [fog](core/graphics/fog.omg) exposes `coefficient(@dc.pvr.fog, z_bits)`. It scales depth with the programmed mantissa and signed exponent, clamps the lookup, and interpolates the two coefficients from a single table entry. The functional model uses all remaining fractional bits and rounds to the nearest integer with ties upward. Hardware interpolation precision is unverified.

The settings are preserved in console snapshots. [Synthetic tests](tests/geometry.omg) cover aliased SH-4 accesses, split execution, register masks, sort selection, punch-through boundaries and fog interpolation.

### Drawing from a CORE display list

An SH-4 longword write to `0xA05F8014` starts the [renderer](core/graphics/render.omg). Supply VRAM through `run_with_vram` or `run_with_sectors`. The CPU can populate the list through the linear 32-bit video memory aperture. The renderer reads the region array from REGION_BASE, absolute object list pointers and parameter addresses. The flat path adds PARAM_BASE to the parameter offset. Mesh pointers combine the parameter bank and address with a bitwise OR. The list and framebuffer must have disjoint backing. Validation walks all regions before any writes. A failure leaves VRAM and completion bits unchanged so the caller can retry the same guest instruction.

- A region covers a 32×32 tile. Both header formats are supported, up to 2,048 records ending with the last-region bit. A type 2 array may begin with the [initialization tile](https://github.com/KallistiOS/KallistiOS/blob/master/kernel/arch/dreamcast/hardware/pvr/pvr_buffers.c#L60-L69) with all five lists disabled. It writes no pixels and counts toward the record limit. Each subsequent tile must clear depth and flush the result. Modifier and punch-through list pointers must have their empty bit set or point directly to a checked terminal link. Translucent pointers may use either empty form as well.
- ISP_BACKGND_T selects a solid background at strip offset zero with skip one. An opaque pointer may be empty, point directly to an end link or select a sequence of triangle arrays and masked strip pointers followed by an end link. The flat path draws at most 16 selected triangles per tile. A strip pointer accepts only T0 and T1, with flat color taken from C and D respectively. Culling must be disabled. The profile accepts untextured flat color or identical Gouraud colors with source replacement, no fog and no color clamp.
- Each sample starts at ISP_BACKGND_D. The [depth test](core/graphics/depth.omg) applies all eight [comparison modes](https://kos-docs.dreamcast.wiki/pvr__header_8h_source.html) in submission order. A passing fragment replaces color and updates depth unless [ZWriteDis](https://github.com/flyinghead/flycast/blob/master/core/hw/pvr/ta_structs.h#L37-L52) is set. Compared depths must be constant across each triangle and either positive normal binary32 values or zero. NEVER and ALWAYS can ignore vertex depth. A later comparison in the same tile rejects a potentially unknown depth write during validation. This profile uses exact ties without a background bias. Physical depth precision and interpolation remain unverified.
- The [rasterizer](core/graphics/raster.omg) accepts vertex coordinates from 0 through 2048 in exact half-pixel increments. It tests signed edges at the FPU sampling position selected by HALF_OFFSET. Ties use a top-left rule. FB_X_CLIP and FB_Y_CLIP are inclusive. Linear field one writes use FB_W_LINESTRIDE in eight-byte units and pack modes 0, 1, 3, 4, 5 and 6.
- Flat and mixed tiles retain eight-bit channels until [framebuffer conversion](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=134). KRGB0555 and ARGB1555 use the high K bit or an alpha threshold respectively. When FB_W_CTRL bit 3 is set, those two formats use an approximate [4×4 ordered dither](https://github.com/flyinghead/flycast/blob/master/core/rend/vulkan/shaders.cpp#L272-L282) at the destination coordinates. It saturates each RGB channel independently and leaves alpha alone. The hardware pattern is unverified.
- The supported draw completes synchronously. Holly normal bits 0–2 latch together. Pipeline or SDRAM reset, modifier volumes, multipass, scaled or interlaced writeback, RGB565 dithering and render-to-texture remain unsupported. SPG interlace selects the displayed field independently of linear writeback. Following [Flycast’s framebuffer sizing](https://github.com/flyinghead/flycast/blob/master/core/rend/transform_matrix.cpp#L279-L284), vertical scale factors 1024 and 1025 are treated as unity. The approximation has not been checked on hardware. This model does not simulate pipeline latency.

The [guest tests](tests/render.omg) issue 49 SH-4 writes to build and launch a scene, read the completion flags, check all 16 raw RGB565 pixels and sample scanout. They also test a two-tile RGB888 surface, replay, clipping, malformed lists and short backing. These tests use synthetic display lists. Retail gameplay remains unverified.

With Silicon `971e2d8`, four local CHDs previously stopped at `0xA05F8098` were checked using `chd_probe <path> 10000000 --sysinfo`. 102 Dalmatians (UK), 4 Wheel Thunder (USA) and Dead or Alive 2 (USA) reached the instruction limit. Quake III Arena (USA) stopped at PC `0x8C024608` on unsupported opcode `0xF40A`. These checks establish progress beyond register setup. They do not establish drawing or gameplay.

### Textured meshes and translucent overlay

The [mesh writer](core/graphics/ta/ta_mesh.omg) accepts opaque packed Gouraud strips with 32-bit UVs through the store queues. It preserves winding when expanding each triangle into 21 words with Skip 3. Up to 16 contiguous records share an array pointer. Each tile must fit its first block including an end link. The writer checks affected blocks before each triangle and all links again at end of list. Flat opaque arrays and strips can follow the textured records. The board saves the parameter boundary and validates both portions of each block on resume. It rejects a switch back to textured geometry after a flat record is committed.

The [mesh renderer](core/graphics/mesh/mesh_render.omg) handles up to 32 pointers and 64 triangles per tile with ISP depth comparisons and depth writes. Textured triangles support signed-area culling or either winding with culling disabled. It uses four fractional bits for screen coordinates from 0 to 1024, Q16 for positive reciprocal depths below 256 and UVs from 0 to 1, and 20 fractional bits for barycentric weights. It perspective-corrects UVs and vertex colors, modulates [twiddled ARGB1555 and RGB565 texels](core/graphics/mesh/texture.omg) and optionally applies table fog. Direct and vector-quantized textures use [point or bilinear filtering](https://github.com/KallistiOS/KallistiOS/blob/master/kernel/arch/dreamcast/include/dc/pvr/pvr_header.h#L120-L126) with repeat addressing. Bilinear weights use Q16 texel-center distances and a single round to eight-bit channels. Hardware filter precision is unverified. The output is linear KRGB0555, RGB565 or ARGB1555. RGB565 still accepts the dither bit without applying it.

Flat geometry in mixed tiles keeps its constant binary32 depth, including planes nearer than the interpolated depth range. [Translucent layers](core/graphics/mesh/layers.omg) support a uniform source-alpha rectangle and a nearer, stride-selected ARGB1555 rectangle. Both must cover the target. The latter uses white modulation, one texel per pixel, binary texture alpha, and the TEXT_CONTROL pitch. The image's GREATER test is used for pre-sorted regions. [Auto-sort](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=103) uses GEQUAL, so an image at the background depth can pass. [Mesh tests](tests/mesh.omg) check depth ties in both modes, texture banks and pitch, corrupt links, short storage, retry and complete versus opaque renders.

### Retail field observation

A [local CHD probe](../../apps/chd_probe/README.md#dreamcast-field-capture) of *Sekai Fushigi Hakken! Troia (Japan)* showed a character in opaque replay at 165,000,000 steps. A black translucent rectangle covered that scene. The game subsequently submitted a flat strip after 278 textured triangles, then supplied a linear image through channel 2. The 640×480 display showed the Japanese memory-card warning at 676,341,599 and 700,000,000 steps. The game draws the prompt at the same depth as the background in auto-sort mode.

The normal scanout matched all 307,200 pixels in a separate comparison against the disc's `BMP/SYS_NOVM.BMP` after accounting for bottom-up rows, palette lookup, ARGB1555 quantization, RGB565 packing and display expansion. Only the emulator's framebuffer was used for capture. The test suite uses synthetic packets and requires no disc. This is direct entry with diagnostic services. The board has no VMU storage and gameplay remains unverified.

The same direct-entry probe with `--gdrom-g2apro-zero-pad-extended --with-flash --dump-field` showed game logos and licensing text for *ECW Anarchy Rulz*, *ECW Hardcore Revolution* and *WWF Attitude*. At 135,000,000 steps, two fresh runs per disc produced identical 640 by 239 scanout fields across eight regional releases. These startup screens required no input. Menus and gameplay remain unverified.

## Palette and PowerVR transfer setup

The [PowerVR register model](core/graphics/pvr.omg) initializes the three SDRAM words to `0x20`, `0x1F` and `0x15F28997`. These defaults and full-word readback are model choices. Reset bit 0 cancels TA input and prevents initialization while asserted. It leaves the setup registers, VRAM, palette and display timing intact.

The console stores 1,024 raw palette entries at `0x005F9000–0x005F9FFC`. Use aligned 32-bit accesses. Changing PAL_RAM_CTRL reinterprets the words in place. `argb(@dc.pvr, index)` decodes ARGB1555, RGB565, ARGB4444 or ARGB8888 to a 32-bit color with alpha. Paletted texture sampling remains unimplemented.

The transfer registers at `0x005F7C00–0x005F7C18` retain aligned addresses, length, direction, trigger and enable state. The write-only range port at `0x005F7C80` records the raw value. Range checks, automatic triggers and SH-4 channel 0 DMA are pending. An enabled start request faults before moving data or posting any completion.

## Video RAM and scanout

Pass a separate zeroed `VRAM_BYTES` (8 MiB) slice to `run_with_vram(@mutable dc, ram, vram, limit)`. Save that slice alongside RAM and the console between runs. The original `run` is a RAM-only entry point and faults on video memory transactions. Loading an executable does not clear either backing store.

### SH-4 store queues

The [SH7750 store queues](https://www.renesas.com/en/document/mah/sh7750-sh7750s-sh7750r-group-users-manual-hardware#page=195) hold two independent 32-byte lines in the CPU snapshot. Guest stores fill the selected line. A direct launch normally leaves initial contents unknown. RAM, VRAM and direct uploads require eight initialized words. A polygon burst must supply every [word its format consumes](core/graphics/ta/ta_packets.omg). To model a bootstrap that cleared both queues, call `console.seed_zero_queues` after loading the executable and before running it. It refuses to overwrite an initialized word or change a running system. This optional starting state leaves QACR, translation and the burst receiver unchanged. A `PREF` delivers all eight initialized words together at the physical address selected by Silicon through QACR or the UTLB. A successful transfer retains the line for reuse.

The [burst writer](core/bus/store_burst.omg) supports mirrored main RAM, the Area 1 VRAM views and two [Area 4 direct windows](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=19). The physical addresses `0x11000000–0x117FFFFF` select SB_LMMODE0 and `0x13000000–0x137FFFFF` select SB_LMMODE1. Mode zero uses [64-bit texture order](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=48), alternating banks every word. Mode one uses [32-bit display list order](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=58), with contiguous words.

Both [Area 4 polygon windows](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=19) accept a 32-byte queue burst after a successful TA_LIST_INIT. [Submission](core/graphics/ta/ta_output.omg) stages each packet independently. The first two vertices stay in the board snapshot. A supported third vertex with End Of Strip writes triangle parameters and bins to caller-owned VRAM. For a two-triangle piece the third vertex without End Of Strip is staged in the snapshot. Only the fourth vertex publishes the pair. Save VRAM with the board when resuming a partial list. An accepted opaque End Of List publishes the final pointers and latches Holly normal bit 7. Channel 2 and its interrupt remain untouched.

The packed header needs PCW, ISP and TSP, plus TCW for a textured polygon. [Sega's packet layout](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=185) ignores TCW for untextured polygons. The emulator uses zero for an unwritten ignored word in the bus copy, including the reserved TCW slot in parameter memory. It preserves initialized values and leaves the CPU queue unchanged. A vertex needs its control, XYZ and packed color plus any selected UV and offset color words. End of list needs only the first word. The TA still validates the packet sequence and rejects unsupported geometry.

The queue path supports [textured meshes](#textured-meshes-and-translucent-overlay) and the same packed, untextured opaque profile as DMA. Snapshots keep up to 64 strip start offsets for validating mixed record sizes. The writer keeps a provisional end link in each block between packets and checks the object encoding, link and parameter boundaries before resuming. Channel 2 may close a queued list with a single 32-byte EOL transfer. The same end-link validation runs before either interrupt is raised. This synchronous model omits FIFO timing, arbitration, overflow blocks and other mid-list changes between DMA and queues. A completed list may be followed by another list using the other path. Starting a queue list hides the cursor registers until its EOL. A failed packet leaves earlier packets intact. Short backing, TA and SDRAM reset on the direct paths, YUV inputs and unsupported packets fault before retiring PREF. [Queue tests](tests/queues.omg) check a user-mode translated upload, RGB565 scanout, bank order and replay. [Polygon tests](tests/ta_guest.omg) exercise both FIFO windows, exact VRAM bytes, retries and interrupt ordering.

### VRAM layout and field output

The [VRAM decoder](core/graphics/vram.omg) stores the two 4 MiB banks in sequence. The physical windows at `0x05000000` and `0x07000000` use this order. Accesses at `0x04000000` and `0x06000000` alternate banks every four bytes. Only the low 8 MiB of each window are mapped. Byte access follows the same lane mapping. The model omits bus contention.

Use [scanout](core/graphics/display/scanout.omg) to query `field(@dc.display, dc.retired)` and pass a buffer of at least `width * height` u32 pixels to `render(@dc.display, dc.retired, vram, out)`. This samples one field without advancing guest time. It selects the current field address, respects row pitch and line doubling and returns opaque `0xFFRRGGBB` pixels. Supported inputs are RGB0555, RGB565, packed RGB888 and C888. FB_R_CTRL supplies the low color bits for 16-bit pixels. Disabled output, overlapping rows, short buffers and rectangles that would wrap past VRAM fail without changing output. The snapshot excludes border, host scaling and interlace weaving.

SPG_STATUS samples the transaction timestamp. The model keeps the fractional pixel phase when switching between 27 and 13.5 MHz. Interlace counts two vertical steps per horizontal line and alternates the field after each vertical wrap. Timing writes take effect immediately, interpreting elapsed pixel time against the new geometry. Sync pulses begin at counter zero and blank windows include their start and exclude their end. These are functional assumptions. Edge polarity at the pins, analog equalization, hardware latch timing during live mode changes and physical interrupt latency remain unverified.

## Verification

```sh
omega build --offline --compare-tests --build-dir build/dreamcast consoles/dreamcast/build.omg
```

[Hand-encoded board tests](tests/board.omg) check metadata, loader atomicity, aliasing and byte order, split execution through a delay slot, retry, stop diagnostics timer reads across a divided clock boundary, DMA programming and rejection, interrupt priority and acknowledgement, cable sensing and independent control byte writes. [Display tests](tests/display.omg) check a guest polling loop, border readback, rejected transactions, field layout, clock changes, fractional scanline boundaries and replay. [Video tests](tests/video.omg) execute an SH-4 framebuffer store and display setup, check the resulting pixels, and exercise both memory layouts, rejected transactions, row padding, line doubling and field selection. [Maple tests](tests/maple.omg) check a guest-issued list, input changes, active-low encoding, disconnected ports, split execution and retry after a rejected list. [G2 tests](tests/g2.omg) check guest-programmed wave transfers, control bits, readback, split execution, invalid ranges and retry. [GD-ROM tests](tests/gdrom.omg) execute a guest DMA setup, retry with supplied data, replay a split packet, sample interrupt lines and check PIO word boundaries with a synthetic final-word checkpoint. They also cover missing bytes, invalid setup, opaque packets and protected destinations. These tests do not establish a retail boot or playable game.
