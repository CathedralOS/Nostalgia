# Original Xbox board

Start at [console.omg](console.omg). Follow the [memory map](core/memory_map.omg) to [PCI configuration](core/chipset/pci.omg) and [legacy ports](core/chipset/legacy_io.omg). The [NV2A](core/nv2a/nv2a.omg) routes graphics commands to [PGRAPH](core/nv2a/pgraph.omg) and [rasterization](core/nv2a/raster/triangle.omg). [Scanout](core/nv2a/display/scanout.omg) reads the resulting pixels from unified RAM.

For a file-backed XISO, run the [Xbox preload probe](../../apps/xbox_probe/README.md).

Use `boot/loader.omg` to map a complete XBE into an independent RAM slice. XBE load addresses index low RAM directly up to 64 MiB. Pass `Policy::Preload` to install only sections with the preload flag or `Policy::All` to inspect all payloads. A successful load also copies the headers at the image base. Reported byte totals exclude the headers.

The board validates the entire image, including deferred records, before writing any bytes. It accepts shared source data and adjacent sections sharing virtual pages. It rejects intersecting virtual byte ranges, sections crossing the headers, raw data exceeding the virtual size, images outside RAM and tables larger than 256 entries. Section tails are zeroed exactly through the virtual end. Gaps and deferred bytes retain their previous contents.

For direct entry into synthetic x86 code, use `console.omg` to create a console and call `start` with a caller-supplied PC inside an executable preloaded payload. On success, call `run` with the same RAM and an instruction budget. This flat 32-bit setup starts with ESP just past the highest RAM byte. Reserve stack space when constructing fixtures. Silicon executes instructions and reports the stop reason. The board provides RAM, a reset-time ROM map, guest-programmed linear scanout, a programmable NV2A timer, AC'97 stereo DMA and USB control and interrupt IN transfers for a Controller S. The GPU supports a subset of screen-space rasterization. Complete firmware startup, kernel services, programmable geometry, host input capture and host sound playback remain unimplemented.

## Standalone application entry

Use `console::start_guest` with the explicit virtual entry from the application's own build. The [homebrew probe](../../apps/xbox_probe/README.md#standalone-homebrew) demonstrates a complete invocation. Supply a 16-byte-aligned RAM length above 64 KiB and at most 64 MiB. The top 64 KiB is reserved for a downward-growing stack. Header and section validation, entry selection and the image reservation check all precede any mutation. On success the board zeroes the stack, preloads the image and resets the CPU and peripherals. ESP points just above RAM. Unrelated RAM is preserved, so use fresh RAM for a clean run.

Use `run` to execute or resume under a step budget. The setup models freestanding 32-bit x86 execution with the existing device map. No operating system services, page guards, thread-local storage, kernel imports or automatic return target are supplied. Neither startup path derives an entry from protected metadata.

## Physical reset and ROM reads

For a synthetic reset guest, start with `console::create()` and call `console::run_with_rom(xbox, ram, flash, boot, budget)`. Skip `start`, which configures direct XBE entry. Silicon supplies the reset state with hidden CS base `0xFFFF0000`, IP `0xFFF0` and 16-bit default decoding. The first instruction fetch is at physical `0xFFFFFFF0`. Execution uses the same display clock, timer and budget rules as `run`.

The [physical bus](core/memory_map.omg) follows the [XboxDevWiki memory map](https://xboxdevwiki.net/Memory#Memory_map). Flash mirroring also follows the [xemu board mapping](https://github.com/xemu-project/xemu/blob/master/hw/xbox/xbox.c#L101-L115).

| Physical range | Backing |
| --- | --- |
| `0x00000000–0x03FFFFFF` | Caller-owned RAM, limited by the supplied slice |
| `0xF0000000–0xF3FFFFFF` | Initial NV2A BAR1 alias of the same RAM, with identical bounds and live PCI and AGP gates |
| `0xFF000000–0xFFFFFFFF` | Read-only flash repeated every image length |
| `0xFFFFFE00–0xFFFFFFFF` | Separate 512-byte boot ROM, taking priority only in the final 512 bytes |

The [ROM decoder](core/rom.omg) accepts a 256, 512 or 1024 KiB flash slice paired with exactly 512 bytes of boot ROM. These are the supported sizes for this profile. Missing or malformed backing leaves the entire ROM range unmapped. `run` supplies no ROM. Reads of 1, 2, 4 and 8 bytes are little-endian and may cross an internal mirror or overlay boundary. Access beyond the 32-bit address space and writes to ROM fault.

The caller owns both immutable byte slices and must supply the same contents on every call, including after restoring a checkpoint. No file handles or ROM bytes are stored in the console. Writing 2 to LPC configuration register `00:01.0` offset `0x80` at its low lane [disables the MCPX overlay](https://github.com/xemu-project/xemu/blob/master/hw/xbox/xbox_pci.c#L309-L341). Subsequent fetches and data reads see the underlying flash, including in the same execution window. The latch survives console copies. Creating a console or starting a fresh guest clears it. Strict vendor mode rejects the write. Both ROM images remain required. Flash programming is unsupported. The adjacent [DVT4 byte](https://xboxdevwiki.net/PCI#Devices) at `0x81` reads as `0x18` and accepts a matching byte write. It cannot change the overlay.

The Xbox enables Silicon’s 36-bit legacy memory type register profile for reset and direct entry. It retains the programmed ranges and default type for readback. No data cache or timing effects are simulated.

## PCI configuration and x86 I/O

Both execution entry points handle [PCI configuration mechanism 1](https://wiki.osdev.org/PCI#Configuration_Space_Access_Mechanism_#1). The [configuration ports](core/chipset/pci.omg) retain a per-console address latch, BAR probe bits and per-function command/status changes in `xbox.config`. Creation and successful direct entry restore the initial profile. Include this state when replaying a guest.

* Port `0xCF8` accepts aligned 32-bit reads and writes. The latch keeps enable, bus, device, function and dword offset bits with mask `0x80FFFFFC`.
* Ports `0xCFC–0xCFF` accept naturally aligned 8-, 16- and 32-bit accesses. Reads select little-endian byte lanes. Disabled cycles and absent functions return all ones for the selected width and ignore writes.
* The [enumeration table](core/chipset/pci_devices.omg) follows the [XboxDevWiki DVT4 PCI dump](https://xboxdevwiki.net/PCI#Devices). This fixed profile uses observations from an already configured debug machine. Retail reset register values are unverified. It exposes the first four header dwords for 13 functions and the bridge bus numbers. The NV2A starts at bus 1, device 0, function 0. The two broken functions at `00:00.1` and `00:00.2` are treated as absent. The reported system freeze is unmodeled.
* Type 0 offsets `0x28–0x38` expose the configured capability pointer, empty CIS and subsystem fields, and absent expansion ROM. The SMBus, USB, Ethernet, APU, AC'97 and IDE functions also expose their DVT4 configuration words from `0x40` through `0xFC`. The kernel can read and write back the same values. A write that changes these fields exits. Strict vendor mode stops at the first peripheral access beyond the standard header.
* Non-bridge BAR reads start with the observed assignments. Writing all address bits high selects the observed size mask for that BAR. Restoring the assigned address ends the probe. An unused BAR reads zero. NV2A BAR0 and BAR1 support relocation. A sizing probe suspends decoding of the selected aperture until an accepted address write. The other BAR retains its independent mapping.
* [Type 0 offset `0x3C`](https://wiki.osdev.org/PCI#Header_Type_0x0) uses the DVT4 line, pin, minimum grant and maximum latency bytes. The [line byte](https://github.com/xemu-project/xemu/blob/master/hw/pci/pci.c#L982) is writable per function when an interrupt pin is present. Other bytes retain the observed values. This is configuration metadata. It does not route interrupts. The Type 1 bridge exposes its own fixed configuration bytes here.
* Function-local command and status share the dword at byte offset 4. The [xemu PCI masks](https://github.com/xemu-project/xemu/blob/master/hw/pci/pci.c#L977-L1000) allow command writes to I/O, memory, bus master, SERR and INTx disable (`0x0507`). Other command bits retain their observed values. Status error bits (`0xF900`) clear on writing ones. Each write affects only the selected byte lanes. USB0 checks the bus master bit before DMA. PCI error generation remains unimplemented. These masks are an emulator profile pending physical device validation.
* Memory decoding must be enabled on both the AGP bridge and NV2A to access NV2A register blocks or the high RAM alias. A disabled access faults. Low RAM and reset ROM remain available.
* Writes targeting only the read-only ID, class/revision or header type are ignored. Other relocations, unknown device-specific registers, invalid widths and unsupported operations return the original Silicon `In` or `Out` exit. Inspect `xbox.config.address` along with the exit. A scalar port instruction has already retired at that point. Continuing an unsupported scalar input requires supplying a value before the next instruction.

The board consumes one budget unit per Silicon step. A supported scalar input updates the accumulator before returning, even on the last step of a call. String input completes its memory store through Silicon. A faulting store preserves the sampled value for retry. Repeated I/O consumes one step per element while only the completed instruction advances retirement-based clocks. The board does not model PCI arbitration or bridge resets.

## AGP bridge and NV2A registers

The [PMC boot ID](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pmc.c#L29-L32) at BAR0 offset zero exposes the same `0x02A000A3` value to byte, aligned halfword and dword reads. The kernel reads the low revision byte. PCI and AGP decoding still apply.

The [PBUS configuration window](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pbus.c#L23-L60) mirrors NV2A identity, command/status and class/revision at BAR0 offsets [`0x1800`, `0x1804` and `0x1808`](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a_regs.h#L73-L79). Use aligned dword accesses. The mirror acts directly on the GPU and leaves the PCI address latch intact. Only command/status accepts stores. This model applies the same writable-bit masks and write-one-to-clear rules as the PCI port path. Disabling GPU memory access through PBUS also disables subsequent PBUS transactions until PCI restores decoding. The bridge and BAR gates still apply. Other PBUS offsets including `0x10B0` relative to BAR0 fault by default.

### NV2A startup diagnostic

Before `run_with_rom`, enable `xbox.master.startup.enabled` to investigate firmware beyond the first undocumented PBUS store. The [startup recorder](core/nv2a/startup.omg) captures early aligned dword stores at the eleven PBUS and six PFB offsets in the [Cromwell startup sequence](https://github.com/XboxDev/cromwell/blob/86f547387184d1001d377cce97d3756c8acf91cc/boot_rom/Xcodes.h#L39-L86). Each slot's bit in `present` distinguishes a write of zero from an untouched location. `values` holds the last data at each offset and `writes` counts accepted stores. These records have no guest read path or electrical effect. Holes, wrong widths and disabled bridge or PCI accesses still fault.

The later [Cromwell memory setup sequence](https://github.com/XboxDev/cromwell/blob/86f547387184d1001d377cce97d3756c8acf91cc/boot_rom/Xcodes.h#L188-L226) writes 16 PBUS and eight PFB offsets. The recorder keeps their order and values separately in `startup.memory.events`. Repeated writes to one location can carry distinct commands. Its `seen` bits follow `memory_index` in the recorder. The diagnostic stops on a 129th memory event to keep the trace intact. These stores have no readback. No memory timing, training success or new RAM capacity is inferred.

The loader also reads an aligned dword at BAR0 + `0x121C`. Only the diagnostic returns `startup.pbus_121c` here. It defaults to zero following [xemu's PBUS fallback](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pbus.c#L22-L43). Hardware behavior is unknown. Writes still fault.

The diagnostic accepts a [PFB CFG1](https://github.com/envytools/envytools/blob/master/rnndb/memory/nv10_pfb.xml#L172-L194) word at BAR0 + `0x100204` for the NV20-style four-bank layout. This profile requires matching rank row fields (1–5 encoding 9–13 bits), 8–10 column bits and zero in unmodeled fields. [Cromwell](https://github.com/XboxDev/cromwell/blob/86f547387184d1001d377cce97d3756c8acf91cc/boot_rom/Xcodes.h#L244-L245) writes `0x11448000` here. The guest can read the last accepted value only after a write. This readback is a modeling assumption. The setting never enlarges physical RAM or changes CSTATUS. The default mode rejects the register.

In that profile the [primary strap register](https://envytools.readthedocs.io/en/latest/hw/io/pstraps.html) at BAR0 + `0x101000` exposes the low 31 bits of the caller's `startup.pins`. A write setting bit 31 overrides the pins with the written dword. A write clearing it restores pin readback. This follows the NV20 family model at the [NV2A PSTRAPS aperture](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a.c#L126). The default zero pins are an experiment. Strap wiring, hardware defaults, external timing and effects on other subsystems are unverified. Console copies preserve the profile, pins, override and capture state.

Each execution call replaces `xbox.mmio_fault` with the [unmapped NV2A data access](core/memory_map.omg) that stopped that call, or `None`. The entire transfer must fit inside the live BAR0 aperture and pass the AGP bridge and PCI memory gates. Both `Load` and `Store` carry a BAR-relative offset and byte count. Only `Store` carries the active operand bytes. This observation has no effect on the bus response or instruction retirement.

The [AGP bridge](core/chipset/agp.omg) at bus 0 device 30 exposes the configured Type 1 header and device words. Matching writes leave the observed fields intact. Only three registers change bus routing or window bounds. The initial values come from the [DVT4 profile](https://xboxdevwiki.net/PCI#Devices). Routing follows [xemu PCI bus selection](https://github.com/xemu-project/xemu/blob/master/hw/pci/pci.c#L1986-L2045) and [bridge memory decoding](https://github.com/xemu-project/xemu/blob/master/hw/pci/pci_bridge.c#L82-L149).

* `0x18` holds primary, secondary and subordinate bus numbers and the secondary latency byte. Only the configured secondary bus can address the NV2A, provided it is nonzero and within the subordinate limit. There are no additional downstream bridges. Bus 0 remains local. Latency is stored without timing effects.
* `0x20` and `0x24` define the ordinary and prefetchable 32-bit memory windows. Each selects inclusive 1 MiB units. A base above the limit closes that window. Both endpoints of a transfer must be forwarded. The shared RAM alias and GPU registers also require the memory command bit on the bridge and endpoint.
* [NV2A BAR1](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a.c#L205-L210) exposes a prefetchable alias of unified memory. The [DVT4 PCI profile](https://xboxdevwiki.net/PCI#Devices) reports `0xF0000008` and a 128 MiB sizing mask of `0xF8000008`. The [64 MiB board](https://xboxdevwiki.net/Memory) backs only the lower half. For a [128 MiB debug Xbox](https://xboxdevwiki.net/Memory) firmware experiment, set `xbox.config.debug_ram` before the first bus transaction and supply a 128 MiB slice. CPU loads, stores, fetches and the high alias use the selected capacity. The default AGP prefetch window still ends at `0xF3FFFFFF`. Access through the upper half of BAR1 also requires guest bridge configuration. This setting does not expand XBE placement, GPU DMA or scanout beyond their existing 64 MiB limits. The installed byte count is readable as a dword at BAR0 + `0x10020C` ([PFB_CSTATUS](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a_regs.h#L708-L711)), following [xemu’s size read](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pfb.c#L22-L35). A shorter test RAM slice still faults outside its backing.
* The board accepts BAR1 at its original base or a 128 MiB boundary from `0x08000000` through `0x38000000`. Only bits 31–27 select the address. The model reserves the entire last assignment of each BAR, even while sizing. Relocations that overlap the other BAR’s reservation or leave the supported ranges stop at the port transaction. The bridge must separately forward the new address. This policy limits the emulated memory map. Retail BAR sizing and collisions await hardware testing.
* [NV2A BAR0](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a.c#L335) selects a 16 MiB MMIO aperture. This profile accepts the original base `0xFD000000` or a base from `0x04000000` (`0x08000000` for debug RAM) through `0x3F000000` between RAM and the host aperture. The lower 24 bits are ignored. Other relocations return the original exit. NV2A register addresses below are for the initial base. Offset zero provides the 32-bit [xemu PMC_BOOT_0 value](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pmc.c#L29-L33) `0x02A000A3`. This A03 profile and the DVT4 PCI snapshot have not been validated together on a retail machine.

The host AGP command at `00:00.0` offset `0x48` starts at `0x14`. The guest can toggle [AGP enable](https://github.com/torvalds/linux/blob/master/include/uapi/linux/pci_regs.h#L268-L276) at bit 8. Changes survive console copies and do not remap the GPU windows. The configured host status and NV2A device words accept matching writes. The NV2A AGP command at `01:00.0` offset `0x4C` additionally permits changes to bits 28–24, the request queue field up to the advertised maximum of `0x1F`. Writes changing other bits fail without partial updates. This models register readback. AGP transfer timings remain unverified.

The following configuration dwords have observed values but unverified hardware effects. The bridge at offset `0x4C` reads `1` and the host at offset `0x84` reads `0x07FFFFFF`. [xemu delegates bridge writes](https://github.com/xemu-project/xemu/blob/master/hw/xbox/xbox_pci.c#L436-L456) to [standard PCI storage](https://github.com/xemu-project/xemu/blob/master/hw/pci/pci.c#L977-L989). The configured profile accepts writes that leave those values unchanged. It counts them in `xbox.config.vendor_reassertions` and records the selected bus, device, function and register bits in `last_vendor_key`. Both NV2A firmware diagnostics additionally accept changes to host bit 26 alone. This covers the value `0x07FFFFFF` in the [public boot sequence](https://github.com/XboxDev/cromwell/blob/86f547387184d1001d377cce97d3756c8acf91cc/boot_rom/Xcodes.h#L32) and `0x03FFFFFF` in a local reset trace. Reads return the programmed value across lane writes and checkpoints. This models configuration storage only. The effect on address routing is unverified. Other changes exit without updating the stored value. Set `xbox.config.strict_vendor = true` before running to stop on all of these vendor accesses.

The configured [DVT4 profile](https://xboxdevwiki.net/PCI#Devices) also exposes five LPC bridge words at offsets `0x4C`, `0x60`, `0x64`, `0x9C`, `0xB4` and four memory controller words at `0x40`, `0x44`, `0x5C`, `0x6C`. All accept reassertions on naturally aligned lanes. Only bit 24 of the memory controller's `0x6C` may change, matching both values in [Cromwell's initialization sequence](https://github.com/XboxDev/cromwell/blob/86f547387184d1001d377cce97d3756c8acf91cc/boot_rom/Xcodes.h#L229-L241). Reads reflect the current bit across checkpoints. A write changing another bit fails before changing any state. `memory_transitions` counts actual bit flips separately from reassertions. No DRAM capacity, addressing or timing change is inferred.

The loader uses additional [DVT4 configuration words](https://xboxdevwiki.net/PCI#Devices) at host offsets `0x64`, `0x6C`, `0x80` and LPC offsets `0x54`, `0x8C`. Both startup diagnostics allow the observed changes to host `0x6C` bit 0 and LPC `0x8C` bit 27. This is read/write storage only. The other bits accept matching writes. Strict vendor handling disables all five words.

### Probing the upper memory bank

The 64 MiB firmware diagnostic sets `config.probe_upper_bank`. While the host window is wide and the MCPX overlay remains enabled, aligned dword data accesses at `0x04000000–0x07FFFFFF` model an unpopulated bank. Writes are counted and discarded. Reads are counted and return zero. This follows the [unassigned memory convention](https://github.com/xemu-project/xemu/blob/master/system/memory.c#L1243-L1264) as a diagnostic assumption. Physical readback is unverified. The current BAR0 reservation, instruction fetches, other widths, misaligned transfers and short backing within installed RAM retain their usual decoding and faults. This option has no effect with 128 MiB installed.

## IDE storage

[Primary IDE](core/ide/ide.omg) connects an ATA disk and a DVD device. Initialize `xbox.ide` with `ide::create(qcow2::capacity(disk))` and call `run_with_disk` with the same immutable image and mutable journal throughout a boot. Zero capacity leaves the ports unhandled. [The probe](../../apps/xbox_probe/README.md#firmware-reset) supplies both buffers.

* The [legacy task file](https://wiki.osdev.org/ATA_PIO_Mode) uses ports `0x1F0–0x1F7` and `0x3F6`. Device control handles soft reset and IRQ masking. Status acknowledges IRQ14 while alternate status preserves it. [Identification](core/ide/identify.omg) reports synthetic identities, disk capacity and selected transfer modes. The disk supports 28-bit LBA PIO reads.
* [Bus master IDE](core/ide/dma.omg) uses PCI 00:09.0 BAR4 at `0xFF60`. [Physical region descriptors](https://wiki.osdev.org/ATA/ATAPI_using_DMA) must describe the exact transfer, stay within installed RAM and respect 64 KiB boundaries. The controller rejects buffers that overlap the table. It checks all descriptors and sector mappings before committing a DMA read or write. Completion is synchronous. There is no seek or rotational timing model.
* Each DMA write appends an LBA and 512 data bytes to the caller's [journal](core/ide/journal.omg). Both PIO and DMA reads prefer the newest committed record. A full journal fails the next write. Copy the journal along with console state and RAM for independent replays.
* Pass the same immutable XISO to `run_with_media` on every window. An empty slice models a closed tray without media. [DVD packets](core/ide/atapi.omg) use the [12-byte ATAPI command phase](https://wiki.osdev.org/ATAPI#PACKET_command_(0xA0)). The device accepts TEST UNIT READY, REQUEST SENSE, INQUIRY, READ CAPACITY, READ(10) and READ(12). It supports PIO byte limits and bus-master reads from the beginning of the XISO. Unsupported packets return CHECK CONDITION with illegal request sense. Unsupported ATA commands and PIO writes still exit.
* [Packet tests](tests/atapi.omg) cover partial command replay, empty media, bounded PIO transfers, DMA, sense data and reset. A successful ready check only establishes that the drive sees media.

## MCPX SMBus

[The host controller](core/chipset/smbus.omg) uses the [Xbox I/O layout](https://xboxdevwiki.net/SMBus#SMBus_Controller_Port_Layout) at `0xC000` for byte and word data cycles. The status, control, target, data and command offsets are 0, 2, 4, 6 and 8. PCI function 00:01.1 gates both fixed I/O windows. A BAR size probe disables only the selected window. Unsupported access widths and commands remain port exits.

* With the address LSB clear, control `0x0A` writes the low data byte. `0x0B` writes a pair in little-endian order. Set the address LSB to read instead. The start bit self-clears. Synchronous completion latches status bit 4. Writing one to a status bit clears that bit. The register layout and protocol/error distinction follow the [Xbox guide](https://xboxdevwiki.net/SMBus#SMBus_Controller_Programming) and [xemu host](https://github.com/xemu-project/xemu/blob/master/hw/xbox/amd_smbus.c#L80-L162). Control bit 4 enables IRQ11 on completion or protocol error. The interrupt source clears when the relevant status is acknowledged or interrupts are disabled. Transfer timing, arbitration and abort remain unmodeled.
* The retail 1.0 profile selects a [Conexant encoder](https://github.com/xemu-project/xemu/blob/master/hw/xbox/smbus_cx25871.c#L51-L83) at seven-bit address `0x45`. Writes update register bytes. Only initialized bytes can be read. Word access at the last index stops. Alternate encoder addresses `0x6A` and `0x70` signal protocol error, bit 2. The register file does not transform video.
* [PIC register 1](https://xboxdevwiki.net/PIC#PIC_version_string) at address `0x10` returns successive bytes of P01, wrapping after the third. Writing a zero byte rewinds the sequence. The [memory reports in Cromwell](https://github.com/XboxDev/cromwell/blob/master/boot_rom/Xcodes.h#L250-L262) use byte writes to commands `0x13` and `0x12`. Each retains its last byte and a separate presence flag. These writes do not affect RAM capacity. Reads of those commands and word cycles remain unsupported. Tray motion, power and thermal commands remain unimplemented.
* [Tray state](https://github.com/xemu-project/xemu/blob/master/hw/xbox/smbus_xbox_smc.c#L58-L61) at PIC register 3 reports closed with media (`0x60`) or empty (`0x40`). Register `0x19` records the reset-on-eject setting. In the startup diagnostic a byte write to undocumented register `0x0B` is retained without assuming any external effect.
* [PIC register 4](https://xboxdevwiki.net/PIC#The_AV_Pack) reports a standard A/V cable (`0x06`). No cable changes or button presses occur, so register `0x11` reports no pending front-panel events. Register `0x1A` latches the interrupt enable on a write of one. Scratch byte `0x1B` and the error byte written at `0x0E` and read at `0x0F` survive console copies. These are separate from SMBus transaction interrupts.
* [LED commands](https://xboxdevwiki.net/PIC#The_LED) set the red and green phase bits with register `0x08` and enable or disable the override with `0x07`. The probe records the phase byte as `led_sequence` only while the override is active. The board retains the pattern across checkpoints without driving a physical LED.
* The optional [serial EEPROM](https://xboxdevwiki.net/EEPROM) is a 256-byte read-only device at address `0x54`. Populate `xbox.smbus.eeprom` and set `eeprom_present` before the first step. Command selects the offset. Byte and little-endian word reads increment `eeprom_reads` once per transfer. Sequential addressing wraps at 256 bytes. Writes and absent-device transfers still exit. The board copy includes the full image, so treat checkpoints as private.
* The startup diagnostic also sets `smbus.capture_aux`. A separate byte output at BAR2 port `0xC200` records a count and value, matching the location of [Cromwell's early output](https://github.com/XboxDev/cromwell/blob/86f547387184d1001d377cce97d3756c8acf91cc/boot_rom/Xcodes.h#L87-L91). Its physical meaning is unverified. Other offsets and reads in this window still exit.

### PIC boot watchdog

The [system controller](core/chipset/pic_boot.omg) arms on the first positive execution window at reset with a valid ROM pair. Direct guest entry leaves it inactive. The four challenge registers use [xemu's repeatable input](https://github.com/xemu-project/xemu/blob/master/hw/xbox/smbus_xbox_smc.c#L187-L197). The BIOS must read all four bytes and write its two reply bytes in order. The controller checks the complete transaction against the [Cromwell protocol](https://github.com/XboxDev/cromwell/blob/86f547387184d1001d377cce97d3756c8acf91cc/boot_rom/2bPicResponseAction.c#L81-L132). The first write only latches the byte. Invalid widths, directions and ordering leave the transaction intact.

The [approximate 250 ms deadline](https://xboxdevwiki.net/PIC#PIC_Challenge_(regs_0x1C~0x21)) uses the board's retirement clock and explicit idle ticks. Verification disarms it. A wrong reply stops at the port output. Expiration ends the execution window with a budget exit. Both terminal states block further ticks and execution until reset or restore. The board preserves the stopping state for diagnosis and does not automatically cycle power. Copy `xbox.smbus` with the console to preserve a partial transaction.

[Tests](tests/smbus.omg) cover byte lanes, both PCI windows, a replayed start strobe, incomplete and rejected replies, and the watchdog across execution and idle windows.

## Legacy LPC ports

The startup diagnostic treats byte ports `0x72` and `0x73` as unassigned. Reads return all ones and writes leave the RTC unchanged. Separate counters track these accesses. The hardware behavior is unverified. With `legacy.probe_cmos` disabled, either port exits.

[Legacy I/O](core/chipset/legacy_io.omg) requires the ISA bridge I/O command bit and byte-wide transfers. The [optional debug Super I/O board](https://xboxdevwiki.net/Super_I/O) is absent on both memory profiles. Its configuration ports `0x2E` and `0x2F` follow [unassigned I/O behavior](https://github.com/xemu-project/xemu/blob/master/system/ioport.c#L42-L50). Reads return 255 and writes have no effect.

The [system control port](https://github.com/xemu-project/xemu/blob/master/hw/audio/pcspk.c#L126-L158) at `0x61` latches the channel 2 gate and speaker data bits. The refresh indication toggles per read. The unprogrammed timer output is high. This is a diagnostic model without speaker audio. Save `xbox.legacy` with the board to preserve the latch and read phase.

The [CMOS clock](core/chipset/rtc.omg) at ports `0x70` and `0x71` starts at midnight on 1 January 2000 for deterministic replay. It uses a 100-year calendar, 24-hour BCD or binary output and the board's retirement and idle ticks. The [register defaults and update window](https://github.com/xemu-project/xemu/blob/master/hw/rtc/mc146818rtc.c#L613-L636) follow the MC146818 model. The index masks bit 7 and records the NMI mask separately. Register C clears its periodic and update flags on read. The model supports divider reset and freezing updates. Setting calendar fields, interrupt delivery, alarm matching and battery-backed persistence remain unimplemented.

## LPC power management

The [LPC model](core/chipset/lpc_pm.omg) follows the [Xbox I/O map](https://xboxdevwiki.net/Memory#I/O_ports) and [xemu PM regions](https://github.com/xemu-project/xemu/blob/master/hw/xbox/acpi_xbox.c#L161-L179). ISA bridge command bit 0 enables the fixed BAR0 window at `0x8000`. Disabled accesses return their original port exit.

* PM1 status, enable and control at `0x8000`, `0x8002` and `0x8004` support byte lanes and aligned words. Writing ones clears the selected event bits. Sleep requests remain port exits. Each transition of PM timer bit 31 latches status bit 0, including during idle time. The fixed event line follows the [xemu enable mask](https://github.com/xemu-project/xemu/blob/master/hw/xbox/acpi_xbox.c#L80-L95). The GPE status and enable words at `0x8020` and `0x8022` support the same lane and acknowledgment rules. External event sources remain disconnected.
* The free-running PM timer at `0x8008` uses the [Xbox frequency of 3,375,000 Hz](https://github.com/xemu-project/xemu/blob/master/include/hw/acpi/acpi.h#L47-L52) and [32-bit rollover](https://github.com/xemu-project/xemu/blob/master/hw/acpi/core.c#L464-L523). Naturally aligned 1-, 2- and 4-byte reads sample the count before the instruction. Timer writes are ignored. Idle and retired board ticks both contribute. Save `xbox.pm` with the rest of the console for replay.
* Byte outputs to GPIO at `0x80C0–0x80D9` retain the last byte per pin. External pins and their input values are unmodeled.
* The gap between GPE and GPIO (`0x8024–0x80BF`) accepts byte outputs. Both NV2A startup diagnostics also allow aligned word and dword outputs and return [open bus values](https://github.com/xemu-project/xemu/blob/master/system/ioport.c#L42-L54) for naturally aligned byte, word and dword reads. The output is recorded without readback. `pm_gap_reads` and `pm_gap_writes` count these accesses. Physical behavior is unverified. Set `xbox.pm.stop_unassigned = true` to stop on any access to this range.

A local reset check with a 1 MiB flash and 512-byte boot ROM previously stopped at 116 retirements on the ISA command write. With command handling alone the next stop was a byte output at `0x8049` after 145 retirements. The default PM profile proceeds through GPIO output at `0x80D9`. With strict vendor handling the first AGP write at `0x4C` stops execution at 227 retirements.

With the configured profile the same run reached 482 retirements. The bridge window became `0x0F000000–0x0FFFFFFF`, BAR0 moved to `0x0F000000` and execution read PMC_BOOT_0. The next bus fault was `0x0F0010B0`, offset `0xB0` within [PBUS](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a.c#L115). Two further runs with the same 4627/1.0 pair identified a four-byte store of `0x07633461` at this address. The [Cromwell startup sequence](https://github.com/XboxDev/cromwell/blob/86f547387184d1001d377cce97d3756c8acf91cc/boot_rom/Xcodes.h#L35-L46) independently writes that value in one configuration. The [Envytools PBUS map](https://github.com/envytools/envytools/blob/master/rnndb/bus/pbus.xml#L12-L28) documents nearby debug registers. [xemu PBUS](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pbus.c#L22-L60) handles the PCI mirrors. Neither establishes the effect or readback of offset `0xB0`, so the default profile retains that fault. The run included two unassigned PM writes and two vendor reassertions. Actual pin behavior, vendor register effects and complete boot remain unverified.

## Legacy interrupts

For an x87 device-not-available fault in 32-bit protected mode, the board asks Silicon to enter the guest's vector 7 gate when the IDT has a nonzero base and covers the entry. The frame preserves the faulting IP. The handler can restore the floating-point context and retry the instruction. A failed entry propagates to the caller. Other synchronous CPU exceptions still exit.

[PIT channel 0](core/interrupts/pit.omg) uses the [Xbox timer frequency](https://xboxdevwiki.net/Porting_an_Operating_System_to_the_Xbox_HOWTO#Timer_Frequency) of 1,125,000 Hz. The kernel selects [binary mode 2](https://wiki.osdev.org/Programmable_Interval_Timer#Mode_2_%E2%80%93_Rate_Generator) at port `0x43` and writes the low and high divisor bytes to `0x40`. Zero selects 65,536 clocks. A changed divisor takes effect after the current period. Count latches, oscillator phase and partial byte transfers survive a console copy. Both instruction retirement and explicit idle time can raise IRQ0. Masked edges remain pending and multiple pulses coalesce in the interrupt controller. Other channels and modes remain unsupported.

The [MCPX interrupt path](core/interrupts/interrupts.omg) connects the LPC power and SMBus lines, USB0, both AC'97 output engines and the NV2A master line to a [cascaded pair](core/interrupts/pic.omg). The profile follows [xemu's board wiring](https://github.com/xemu-project/xemu/blob/master/hw/xbox/xbox.c#L240-L256) and [LPC route selection](https://github.com/xemu-project/xemu/blob/master/hw/xbox/xbox_pci.c#L65-L134). Configuration starts with the [DVT4 PCI values](https://xboxdevwiki.net/PCI#Devices). These defaults describe a configured machine.

| LPC register on 00:01.0 | Source | Initial IR |
| --- | --- | --- |
| [0x64 bits 7–0](https://github.com/xemu-project/xemu/blob/master/hw/xbox/xbox_pci.c#L137-L149) | PM fixed events | 12 |
| 0x64 bits 15–8 | SMBus | 11 |
| 0x6C bits 3–0 | USB0 | 1 |
| 0x6C bits 19–16 | AC'97 | 6 |
| 0x68 bits 23–16 | AGP PIRQC | 3 |

The internal selectors disconnect at zero. PIRQC accepts 0–15. Line 2 is reserved for the cascade. INTx disable suppresses the corresponding PCI function. Shared lines combine before edge detection. Changing the type 0 line byte has no effect on routing.

Program [8259-compatible registers](https://wiki.osdev.org/8259_PIC) with byte I/O at 0x20/21 and 0xA0/A1. Each controller needs ICW1 = 0x11, an aligned vector base, ICW3 = 4 or 2 respectively, and ICW4 = 1 or 3 for normal or automatic EOI. The primary begins sampling after initialization. Masks, fixed priority, specific and nonspecific EOI, IRR and ISR selection are supported. The [ELCR masks](https://github.com/xemu-project/xemu/blob/master/hw/intc/i8259_common.c#L90-L100) are 0xF8 and 0xDE at 0x4D0 and 0x4D1. Rising edges latch even when masked. A level remains eligible while asserted after EOI. A withdrawn secondary level can produce a spurious IRQ15. Unsupported commands return a port exit.

The board samples between instructions. Silicon handles the gate, stack and return. IF and the interrupt shadow govern entry. On a gate failure the board retains the request for retry. Gate entry adds no retirement. HLT still returns to the caller. Advance idle time explicitly with `elapse` and call `run` again to accept a pending wakeup. Preserve the whole console including `pic` and RAM for replay. Rotating priority, special mask modes, APIC and precise INTA timing are outside this profile.

[Guest tests](tests/interrupts.omg) check an AC'97 completion across HLT, a missing gate and retry, STI shadow, service and IRETD. A PTIMER alarm during a longer run checks the saved instruction pointer against a run split on that tick. The tests use synthetic guests and do not validate physical timings.


## USB0 and the Controller S

The [OHCI model](core/usb/ohci.omg) exposes PCI `00:02.0` at `0xFED00000`. Accesses use aligned 32-bit loads and stores. Disabling the PCI memory command bit or sizing BAR0 prevents MMIO. Clearing bus master stops DMA independently. The four-port, always-powered hub follows [xemu's Xbox wiring](https://github.com/xemu-project/xemu/blob/master/hw/xbox/xbox.c#L293-L300) and the [QEMU OHCI reset profile](https://github.com/qemu/qemu/blob/master/hw/usb/hcd-ohci.c#L292-L344), including [synchronous port reset](https://github.com/qemu/qemu/blob/master/hw/usb/hcd-ohci.c#L1435-L1461). No attached devices are assumed at startup.

After creating the console or starting a guest, call `ohci::attach(@mutable xbox.usb, true)` for one full-speed [Controller S](core/usb/pad.omg) on port one. Update `xbox.usb.queue.pad.input` between runs. Supply the buttons byte, eight pressure bytes (A, B, X, Y, black, white, left and right trigger) and four raw 16-bit stick words (LX, LY, RX, RY). A GET_REPORT setup packet or a scheduled interrupt IN samples those values. Set the connection flag to false through the same API to unplug. Checkpoint the console and its RAM together.

* The guest can reset and enable the port, clear port change bits, set the HCCA and control ED pointers, enter USB Operational with CLE enabled, and write CLF. The controller tracks frame number, SOF, overflow, root hub changes, done head writeback, interrupt masks and write-one-to-clear status. `ohci::irq` reports the local line for polling.
* The [descriptor walker](core/usb/control.omg) follows [OpenHCI 1.0a](https://www.cs.usfca.edu/~cruse/cs698f11/hcir1_0a.pdf), sections 4 and 7. The supported profile uses one full-speed endpoint-zero ED with eight-byte packets and up to eight general TDs per submission. It supports one-page data spans in low RAM, short IN transfers, rounding, status packets, toggle carry, reverse done links and DI delays. All DMA is bounded to the supplied slice and 64 MiB. Invalid pointers, unsupported list shapes or cycles latch UE and a reason in `xbox.usb.queue.problem`. Earlier completed TDs can remain visible. Reset the host to resume after a queue problem.
* The [documented Controller S 23-0923H](https://xboxdevwiki.net/Xbox_Input_Devices#23-0923H) is connected directly, omitting the internal accessory hub. Device and configuration descriptors, SET_ADDRESS, SET_CONFIGURATION, GET_CONFIGURATION, [XID descriptor and input GET_REPORT](https://xboxdevwiki.net/Xbox_Input_Devices#XID_Overview) are implemented. Unsupported requests produce STALL. Missing devices return DeviceNotResponding without modeling retries.
* USB time advances one tick per retirement or explicit idle tick. The fixed 1 ms frame spans 733,000 ticks. At the frame boundary the controller services a pending control list in a batch. Individual packet timing, alternate frame durations and bandwidth arbitration remain outside the model. Enabling isochronous or bulk traffic faults. There is no second OHCI engine, rumble or host input backend. This profile has no physical timing validation.

[USB tests](tests/usb.omg) run x86 MMIO through a one-tick frame boundary and replay it, then verify the Controller S descriptors, address and report through control requests. Another x86 program reuses its own descriptors to set the address, configure the pad, request input, write a pixel and program the CRTC. Starting from the same checkpoint, two pressure inputs produce `0xFFFF0040` and `0xFF00C800`. Tests also cover PCI gating, failed transfers, DMA bounds, delayed completion and malformed chains.

### Controller S interrupt polling

Enable PLE in HcControl and program HcPeriodicStart at offset `0x40`. The [periodic walker](core/usb/periodic.omg) follows [OpenHCI 1.0a](https://www.cs.usfca.edu/~cruse/cs698f11/hcir1_0a.pdf#page=48) sections 4.4.2.1, 6.4 and 7.3.4. The low five bits of HcFmNumber select one of the 32 interrupt-list pointers at the start of the HCCA. The guest controls the interval. Linking the same ED into every fourth slot gives the pad's advertised 4 ms cadence. A value of 10,799 for HcPeriodicStart selects tick 73,300 of the current frame, when HcFmRemaining reaches that value. A start at or above the initial count uses the first tick.

* Link a full-speed IN endpoint 1 ED with 32-byte maximum packet size. The Controller S sends one 20-byte report on the first poll after configuration and on changed input. [Unchanged reports NAK](https://xboxdevwiki.net/Xbox_Input_Devices#Interrupt_transfers), leaving the queued TD and toggle intact. A control GET_REPORT uses a separate buffer.
* A 20-byte buffer fits the report exactly. For a 32-byte buffer enable rounding to accept the short packet. Without rounding the TD retires with DataUnderrun. The model reports DataOverrun for smaller buffers and leaves them untouched. Each list visit services at most one packet per ED. Skipped, empty and halted EDs still link to the next ED.
* At the service tick the report and ED/TD updates become visible in RAM. The completed TD joins HcDoneHead. HCCA done-head writeback can occur at the next frame boundary, subject to DI delay and acknowledgement of the preceding WDH. Polling and done-head delays are checkpointed. PCI bus mastering gates the transfers.
* This profile visits up to 16 EDs per list and requires separate, nonoverlapping schedule storage and data buffers. It batches service at the programmed priority threshold. Disconnected devices follow the same immediate error policy as control transfers. Interrupt OUT, bus contention and retry timing remain unimplemented.

The [guest test](tests/periodic.omg) configures a pad over endpoint zero, writes a schedule for frames 4, 8 and 12, and loads the first pressure sample one instruction after DMA. Frame 8 NAKs. Replaying the frame 12 sample with a one-tick split reproduces the same pixel. Changing the sample changes the pixel at the same guest retirement count. Other cases check frame wrap, delayed completion, bus master and PLE gates, cycles, short reports and out-of-range DMA.

## AC'97 output

[The MCPX controller](core/audio/ac97.omg) accepts PCI 00:06.0 BAR2 accesses at `0xFEC00000`. The [nxdk audio driver](https://github.com/XboxDev/nxdk/blob/master/lib/hal/audio.c#L142-L252) programs global control at offset `0x12C`, polls codec ready at `0x130` and uses separate 32-entry descriptor lists for analog PCM at `0x110` and digital PCM at `0x170`. Clearing cold reset stops both engines. Releasing reset sets ready immediately. Input is disabled. Register widths, status acknowledgement and interrupt masks follow the [AC'97 bus master](https://github.com/xemu-project/xemu/blob/master/hw/audio/ac97.c#L691-L848).

[Playback](core/audio/playback.omg) fetches a descriptor on its first transfer. Each eight-byte entry holds a physical address, a count of 16-bit words and flags. Bit 31 requests completion status. The engine reads one little-endian stereo pair per 48 kHz edge, using the board's retirement clock. PCI memory enable controls register access and PCI bus master enable controls RAM reads independently. The list and the full sample span must fit the caller's RAM and the 64 MiB DMA aperture. Odd or empty buffers and invalid ranges halt that channel with a FIFO error until reset. This is a conservative emulator policy.

The last 1,024 transferred pairs are available in `xbox.audio.analog.output.stereo` and `xbox.audio.digital.output.stereo`. Use the corresponding `frames` counter modulo 1,024 as the next write index. Bits 0–15 contain the left sample and 16–31 the right, both signed. Output counts exclude gaps while paused, starved or disabled. The [guest tests](tests/audio.omg) check live RAM, checkpoint replay, status and PCI gating. This records DMA data before any analog conversion. Host playback, underrun synthesis, S/PDIF framing, codec mixing and the APU remain outside this model.

## Linear display reads

Use [scanout::programmed_mode](core/nv2a/display/scanout.omg) to size an output slice of u32 pixels, then call `render_programmed` with `xbox.display`, guest RAM and that slice. The guest sets PCRTC_START at `0xFD600800` to a byte offset in RAM. Successful scanout produces opaque `0xFFRRGGBB` pixels in row order, skipping padding. Invalid dimensions, format selection, pitch, backing memory or output bounds leave the output untouched. For a caller-specified mode use `render`.

The [CRTC decoder](core/nv2a/display/crtc.omg) follows xemu's [PRMCIO mapping](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/prmcio.c), [VGA geometry](https://github.com/xemu-project/xemu/blob/master/hw/display/vga.c#L1350-L1364) and [NV2A pitch and depth](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a.c#L128-L178). Write a byte index to `0xFD6013D4`, then read or write one byte at `0xFD6013D5`. Unsupported data indices and transfer widths fault. The board saves the index and register values in each console.

| Register bits | Linear scanout interpretation |
| --- | --- |
| CR01 | Last visible group of eight pixels, starting at zero |
| CR12, CR07 bits 1 and 6 | Last visible row, low byte and bits 8 and 9 respectively |
| CR13, CR19 bits 7–5, CR25 bit 5 | Pitch in eight-byte units, low byte, bits 10–8 and bit 11 respectively |
| CR11 bit 7 | [Protects CR00–07](https://github.com/xemu-project/xemu/blob/master/hw/display/vga.c#L485-L505) except CR07 bit 4 |
| CR28 bits 1–0 | 3 selects A8R8G8B8. 2 selects A1R5G5B5 or R5G6B5. Other depths are unsupported. |
| [PRAMDAC_GENERAL_CONTROL](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a_regs.h#L743-L744) at `0xFD680600` | A 32-bit access. Bit 12 selects R5G6B5 when set in 16-bit mode. |

The [color bars guest](../../apps/xbox_probe/README.md#guest-programmed-scanout) exercises this emulator-derived single-scan profile. Only the listed bit effects are modeled. The display clock remains independent of the visible rectangle. Tiling, interlacing, split screens, scaling, complete VGA timing and the video encoder remain unimplemented. Physical hardware validation is pending.

The board accepts 32-bit data accesses to START, INTR and INTR_EN. Each leading edge of vertical blank sets bit zero of INTR even if interrupts are disabled. Writing a one to that bit acknowledges the request. Further edges coalesce while it remains pending. `irq` reports the enabled pending line. The board supports polling and delivery through the [legacy interrupt controller](#legacy-interrupts).

See [nxdk's video HAL](https://github.com/XboxDev/nxdk/blob/master/lib/hal/video.c) for register offsets and formats and [xemu's PCRTC](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pcrtc.c) for address masking and interrupt acknowledgement.

## Display timing and replay

A successful `start` resets the [raster clock](core/timing.omg) to the first active line of P480. For a 720p guest assign `xbox.raster = |timing|::create(|timing|::Mode::P720)` immediately after startup. These fixed progressive profiles use [standard video timings](https://github.com/torvalds/linux/blob/master/drivers/gpu/drm/drm_edid.c#L791-L805). Display cadence is independent of the dimensions selected by `render` or `render_programmed`. The CRTC registers do not select a raster clock profile.

| Profile | Pixel rate | Total pixels per line | Lines per frame | First blank line, zero-based | Frames per second |
| --- | ---: | ---: | ---: | ---: | ---: |
| P480 | 27 MHz | 858 | 525 | 480 | 60000 / 1001 |
| P720 | 74.25 MHz | 1650 | 750 | 720 | 60 |

The board uses the [nominal 733 MHz CPU frequency](https://xboxdevwiki.net/CPU) as a synthetic clock. Each retired instruction costs one tick. This is an approximation for direct-entry tests. Silicon counts a restartable REP as one retirement even when it spans multiple steps. A fault before retirement costs zero ticks. This model cannot predict real Pentium III instruction latency or game speed.

`run` limits each CPU batch to the next leading edge. A register access in the boundary instruction sees the old state. The next instruction sees the new event. Fractional pixels carry across calls in units of 1/2932 pixel. `scanline`, `blanking` and `until_vblank` inspect the beam. Clearing INTR during blanking leaves it clear until the next edge. Reading registers or rendering never advances time.

Use `elapse(xbox, ram, ticks)` in [console.omg](console.omg) with the same mutable RAM as `run` to advance USB and audio DMA, the display, timer and board timestamp by an explicit number of idle ticks, for example during HLT. It returns the number of new blanking edges and leaves the CPU halted. While PCM DMA is active, idle advancement steps through each output pair. USB writes are visible to PCM reads on the same tick. Save a copy of the complete `Console` and the matching RAM contents between calls for in-memory replay. The state includes the beam phase, cumulative edge count, latched status and enable bits. A portable snapshot format is outside this implementation.

## NV2A core clock and master interrupts

The [core clock](core/nv2a/display/nvpll.omg) follows xemu’s [PRAMDAC programming](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pramdac.c#L85-L97), [coefficient fields](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a_regs.h#L720-L723) and [16,666,666 Hz reference](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a_regs.h#L1458). The guest reads or writes NVPLL_COEFF at BAR0 + `0x680500`. M occupies bits 7–0, N bits 15–8 and P bits 18–16. NVCLK in integer Hz is the reference times N divided by M and by 2 to the power P, rounded down. A zero M stops the source. Bits above 18 are outside the supported profile.

A core coefficient write first charges earlier ticks at the old rate. The new rate drives [PTIMER](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/ptimer.c#L67-L92) immediately, retaining the partial core cycle and divider remainder. This model does not simulate analog PLL lock time, physical frequency limits or changes in memory bandwidth. The raster clock stays independent. Full-width idle intervals are split internally into at most eight pieces to avoid intermediate overflow even at the highest encoded rate.

The [PRAMDAC register file](core/nv2a/nv2a.omg) also stores the memory and video coefficients at BAR0 offsets `0x680504` and `0x680508`. The [xemu reset profile](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a.c#L292-L295) initializes them to zero and `0x3C20D`. The [readback model](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pramdac.c#L85-L103) keeps both independent of the core clock. This implementation accepts only the low 19 coefficient bits of the [NV3-style layout](https://github.com/envytools/envytools/blob/master/rnndb/display/nv3_pramdac.xml#L36-L38). The guest may read back a written zero. Unsupported values fault without changing the register.

The opt-in startup recorder accepts [PLL_CONTROL](https://github.com/envytools/envytools/blob/master/rnndb/display/nv3_pramdac.xml#L56-L78) writes at `0x68050C` that select NVPLL_PROG (bit 10) and optionally set either TV pixel clock bit (17 and 19). This covers the [Cromwell initialization sequence](https://github.com/XboxDev/cromwell/blob/86f547387184d1001d377cce97d3756c8acf91cc/boot_rom/Xcodes.h#L186-L188). The written selection stays in `startup.pll_control` for observation. Readback, clock switching, lock status and other selections remain unsupported. [Guest tests](tests/nv2a.omg) use the relocated BAR, replay across coefficient writes and check fault ordering.

The [card master](core/nv2a/nv2a.omg) combines [locally enabled PTIMER and PCRTC requests](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a.c#L33-L53). [NV2A register definitions](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a_regs.h#L58-L67) supply the source bits. The enable, software latch and active-low output use the [Envytools pre-GT215 PMC profile](https://envytools.readthedocs.io/en/latest/hw/bus/pmc.html). All addresses are BAR0-relative 32-bit accesses subject to the existing AGP window and PCI decode gates.

| Offset | Behavior |
| --- | --- |
| `0x100` | INTR shows the timer on bit 20 and vertical blank on bit 24. Acknowledge hardware events at their source. Bit 31 is a writable software interrupt latch. |
| `0x140` | INTR_EN bit 0 enables hardware requests on the output and bit 1 enables software requests. Masking the output preserves pending state. |
| `0x160` | INTR_LINE reads zero for an asserted output and one otherwise. `nv2a::irq` returns the positive logical level. |

The [legacy interrupt controller](#legacy-interrupts) samples this line. Other NV2A sources and physical board validation remain open. Save both `xbox.master` and `xbox.timer` with the rest of the console for replay.

## NV2A timer and alarm

[PTIMER](core/nv2a/display/ptimer.omg) uses the same synthetic board ticks as the display. Each timer access observes the retirements before the current instruction. Both `run` and `elapse` carry the fractional core clock and divider remainders forward. Idle time never adds retirements. Include `xbox.timer` in replay checkpoints.

The board starts with [xemu’s 233,333,324 Hz NVCLK](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a.c#L292-L293) and [initial 1:1 timer ratio](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/ptimer.c). A successful start clears time, alarm, pending and enable. The board supports these 32-bit data accesses following [Envytools’ PTIMER register description](https://envytools.readthedocs.io/en/latest/hw/bus/ptimer.html).

| Address | Register | Behavior |
| --- | --- | --- |
| `0xFD009100` | INTR | Bit 0 records alarm matches even when masked. Write one to clear. |
| `0xFD009140` | INTR_ENABLE | Bit 0 gates the pending line returned by `irq`. |
| `0xFD009200`, `0xFD009210` | CLOCK_DIV, CLOCK_MUL | Low 16 bits scale NVCLK by MUL / DIV. Zero MUL stops counting. |
| `0xFD009400`, `0xFD009410` | TIME_LOW, TIME_HIGH | The 56-bit count occupies bits 5–31 of LOW and 0–28 of HIGH. Each half is independently writable. |
| `0xFD009420` | ALARM | Compare bits 5–31 against TIME_LOW. Repeated events coalesce. |

This profile latches a match on a counter increment. Setting the target to the current value waits for a full low-word wrap. A ratio change restarts the divider and preserves the core clock phase. DIV zero or MUL above DIV raises a bus fault without changing the ratio. These programming edge cases are emulator choices pending hardware verification. The NV2A master routes the enabled alarm.

## NV2A DMA submission

[PFIFO](core/nv2a/pfifo.omg) services channel 0 through aligned 32-bit accesses behind the existing PCI and bridge decode. The guest writes a linear local-memory DMA object into the first 4 KiB of PRAMIN, selects its 16-byte instance, enables DMA mode and both push gates, then publishes a byte offset through USER DMA_PUT. CACHE1 exposes up to 128 method/data pairs, including its upper aliases. DMA_GET is a byte offset in the selected object. Partial packets wait for more input. A full cache blocks further fetches.

The pusher accepts incrementing and repeated methods, both jump encodings and one-level calls. Every fetch checks the object’s inclusive limit, the 64 MiB physical range and caller backing. Invalid DMA suspends the pusher with error 6, also used here for unsupported descriptor formats. Read DMA_STATE and DMA_PUSH to diagnose a stop. Unsupported MMIO remains a bus fault. After each guest retirement, the scheduler tries to pull one cached method, then fetch one DMA word before USB service. This deterministic order lets a full cache reuse the slot just released. Idle elapse does not consume commands. Save the console and RAM together to resume in the middle of a packet.

[Submission tests](tests/fifo.omg) include a guest that writes its own packet, extends PUT midway and reads back the exact incremented method, payload and GET through MMIO after a checkpoint. Other checks exercise aliased entries, backpressure, a self-jump, subroutines and malformed DMA. PFIFO interrupts and asynchronous GPU clocks remain open.

References include the [Envytools cache layout](https://github.com/envytools/envytools/blob/master/rnndb/fifo/nv4_pfifo.xml#L315-L495), [nxdk descriptor setup](https://github.com/XboxDev/nxdk/blob/master/lib/pbkit/pbkit.c#L1028-L1062), [xemu object addressing](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a.c#L59-L86) and [xemu push-buffer decoding](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pfifo.c#L235-L420).

### Pulling methods and binding a 2D surface

The [channel-zero front end](core/nv2a/pgraph.omg) accepts a 4 KiB RAMHT at PRAMIN + `0x10000` (RAMHT register value `0x100`). It supports direct hits for handles 0–511 only. Each 8-byte slot must match the full handle, valid bit, channel zero, expected engine and a supported instance in the low 4 KiB. Larger handles and collisions stop at the head of the queue. This avoids assuming a hash for larger handles where [nxdk](https://github.com/XboxDev/nxdk/blob/master/lib/pbkit/pbkit.c#L1072-L1089) and [Nouveau](https://github.com/torvalds/linux/blob/master/drivers/gpu/drm/nouveau/nvkm/core/ramht.c#L24-L35) use different folding widths.

Enable PGRAPH context validity (`CTX_CONTROL = 0x10000`), PGRAPH FIFO access and CACHE1 PULL0 access to drain the cache. The model advances CACHE1 GET by four per completed method, using a 256-position counter over 128 physical slots. [Nouveau advances GET in four-byte steps](https://github.com/torvalds/linux/blob/master/drivers/gpu/drm/nouveau/nvkm/engine/fifo/nv04.c#L292-L319). The exact wrap point and service rate still need Xbox hardware confirmation.

SET_OBJECT selects a graphics context for one of eight subchannels. ENGINE, PULL1 and the five CTX_CACHE banks expose the binding. The graphics classes are NV062 CONTEXT_SURFACES_2D, NV09F IMAGE_BLIT and the color-clear and triangle subsets of NV097 KELVIN_PRIMITIVE. NV062 methods `0x300` through `0x30C` set the shared surface format, source and destination pitches and offsets. The board retains a stalled entry and records the reason in `xbox.master.fifo.graph.stop` until a dispatch succeeds. This diagnostic belongs to the emulator. No guest interrupt is synthesized. Other classes remain unsupported.

[Pull tests](tests/pull.omg) exercise an x86 guest that submits five methods on subchannel 3 and reads back GET, class, engine and empty status across split execution. Further tests check failed bindings, an unknown method, a blocked full cache and slot reuse across wrap. See the [xemu puller](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pfifo.c#L142-L221), [context cache and NV062 methods](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/pgraph.c#L649-L758) and [class definitions](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a_regs.h#L776-L807).

### Linear image copy

[SRCCOPY](core/nv2a/raster/blit.omg) copies a rectangle in unified RAM. NV062 methods `0x184` and `0x188` select DMA handles using [nxdk’s engine-zero entries](https://github.com/XboxDev/nxdk/blob/master/lib/pbkit/pbkit.c#L1052-L1089). NV09F method `0x19C` links the active NV062 object. Method `0x2FC` selects operation 3. The input and output points at `0x300` and `0x304` each pack X in the low 16 bits and Y in the high 16 bits. SIZE at `0x308` packs width and height in that order and starts the copy. See [xemu method dispatch](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/pgraph.c#L734-L788).

The model follows [xemu’s linear copy](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/gl/blit.c#L66-L195) for row width and XRGB alpha. It clips width to the smaller pitch in whole pixels. A nonzero X that would still cross the row, malformed DMA, out-of-range backing or overlapping source and destination spans stalls SIZE before the first write. This conservative overlap rule includes gaps between rows. Source class 2 and destination class 3 are directional. Class 0x3D works in either direction. Each extent includes the DMA base adjustment, surface offset, point and final row. Only linear local memory is supported. Tiling, overlap semantics, clip objects, other operations and hardware timing remain open.

After the initial SIZE check the scheduler copies one pixel per eligible guest retirement, retaining the method until completion. DMA_GET can reach PUT before the pixels arrive. The built-in [x86 blit guest](../../apps/xbox_probe/blit_guest.omg) waits for CACHE1 GET instead. Save RAM together with the console, including the in-flight transfer. [Board checks](tests/blit.omg) cover different pitches, offsets and adjusted DMA bases, clipped rows, byte and RGB formats, inclusive last-byte limits and failures before any write.

### NV097 color clears

[Clear commands](core/nv2a/raster/clear.omg) support subchannel 0, a zero-origin surface, pitched single-sample A8R8G8B8 and linear local DMA. Bind the graphics object, select the color DMA handle with `0x194` and set clip dimensions, format, pitch and offset at `0x200` through `0x210`. Accepted format words are `0x118` for Z16 and `0x128` for packed Z24S8. Both support [depth clears](#nv097-z16-and-z24s8-clears).

The model takes 12-bit inclusive minima and maxima at `0x1D98` and `0x1D9C`, intersects the rectangle with the programmed surface and reads the clear color at `0x1D90`. CLEAR_SURFACE (`0x1D94`) selects red, green, blue and alpha independently with bits 4–7. Enabled channels replace the corresponding destination bytes. The complete clipped extent must fit the writable DMA object, physical RAM and caller backing before the first pixel changes. An entirely clipped rectangle consumes the method without a store. Inverted rectangles and unsupported operations stall with a diagnostic. The board holds CLEAR_SURFACE at the head and writes one pixel per eligible retirement. The timing and clip model still need physical Xbox validation.

The [hardware register definitions](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a_regs.h#L830-L870), [nxdk clear masks](https://github.com/XboxDev/nxdk/blob/master/lib/pbkit/nv_regs.h#L637-L647) and [xemu clear path](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/gl/draw.c#L25-L105) inform this subset. [Board tests](tests/clear.omg) check exact masked bytes, the last legal pixel, out-of-bounds rejection, disabled channels and empty intersections. The [guest probe](../../apps/xbox_probe/clear_guest.omg) programs an entire frame through PFIFO. No vertex processing, shaders, texture sampling or triangle rasterization is involved.

### NV097 Z16 and Z24S8 clears

`SET_ZSTENCIL_CLEAR_VALUE` (`0x1D8C`) latches a 32-bit word. For Z16, bit 0 of CLEAR_SURFACE writes its low 16 bits to the Z plane at every selected pixel. The same 12-bit inclusive rectangle and clipping apply to both planes. This write uses the clear mask independently of the draw-time depth test and write mask. Bits 4–7 can request color channels in the same command. Unrecognized mask bits and empty masks stall the command. A stencil clear requires Z24S8.

For [Z24S8](https://github.com/XboxDev/nxdk/blob/master/lib/pbkit/nv_regs.h#L61-L62), each four-byte little-endian word contains a stencil byte in bits 0–7 and integer depth in bits 8–31. The [packed clear value](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/pgraph.c#L2909-L2935) has the same layout. CLEAR_SURFACE bit 0 replaces the depth bits. Bit 1 replaces the entire stencil byte. A component omitted from the mask retains its previous value. The command can select both together or include color channels as well.

A depth-only clear needs a writable linear Z DMA object at `0x0198`, byte pitch in the upper half of `0x020C` and a byte offset at `0x0214`. The color object and pitch may be absent. For a combined clear both selected ranges must pass alignment, bounds and conservative non-overlap checks before any store. The model counts one eligible tick per pixel even with both planes selected. A checkpoint preserves both pitch cursors. On resume each pixel must still fit the supplied RAM before either write.

This follows [nxdk clear methods and masks](https://github.com/XboxDev/nxdk/blob/master/lib/pbkit/nv_regs.h#L637-L648), [xemu Z16 value extraction](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/pgraph.c#L2906-L2924) and [xemu clear masks and scissor](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/gl/draw.c#L33-L99). The [probe](../../apps/xbox_probe/depth_guest.omg) clears part of an interpolated Z plane between draws. Physical Xbox timing and clip behavior remain unverified.

### NV097 immediate triangles

[Triangle commands](core/nv2a/raster/triangle.omg) use the same color DMA object, zero-origin clip rectangle and pitched A8R8G8B8 target as clears. The guest explicitly selects a color mask and smooth shading, then sends triangle lists, strips or fans between BEGIN and END. The command subset follows the [nxdk register definitions](https://github.com/XboxDev/nxdk/blob/master/lib/pbkit/nv_regs.h) and [xemu immediate vertex handlers](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/pgraph.c#L2616-L2641).

| Method | Supported values |
| --- | --- |
| `0x0358` SET_COLOR_MASK | Bits 0, 8, 16 and 24 enable blue, green, red and alpha individually |
| `0x037C` SET_SHADE_MODE | `0x1D01` selects smooth interpolation |
| `0x17FC` SET_BEGIN_END | 5 begins TRIANGLES, 6 TRIANGLE_STRIP, 7 TRIANGLE_FAN, 0 ends |
| `0x156C` SET_DIFFUSE_COLOR4UB or `0x194C` SET_VERTEX_DATA4UB slot 3 | Latch R, G, B, A in low-to-high byte order |
| `0x1900` SET_VERTEX_DATA2S slot 0 | Signed X in low 16 bits and signed Y in high 16 bits, Z=0 and W=1. Emit a vertex with the latched diffuse color. |

The synthetic pipeline assumes screen-space positions and defaults to direct diffuse output. Immediate vertices and arrays can select a [linear](#nv097-linear-textures) or [swizzled](#nv097-swizzled-textures) stage 0 texture. Transforms, programmable shaders, general combiners and culling remain unsupported. Integer pixel centers and top-left ownership follow the [Direct3D rasterization convention](https://learn.microsoft.com/en-us/windows/win32/direct3d9/rasterization-rules). Signed edge functions normalize winding. The model interpolates RGBA using integer barycentric weights and rounds each channel to nearest with ties up. Pixel rules, rounding and timing await hardware comparison.

The clipped bounding box must fit writable DMA, RAM and caller backing before the first sample. This conservative check includes uncovered corners. Degenerate and fully clipped primitives produce no stores. Each vertex completing a triangle holds the FIFO head for one eligible tick per bounding-box sample. Unsupported setup, incomplete groups at END and invalid targets retain the failing entry with a diagnostic. [Tests](tests/triangle.omg) check both windings, a shared diagonal, signed clipping, empty primitives, pitch padding and recovery after extending a short DMA object.

### NV097 linear textures

The [stage 0 sampler](core/nv2a/raster/texture.omg) accepts a pitched 2D A8R8G8B8 rectangle in readable local DMA A. The guest must select PROJECT2D and route T0 through the final combiner. A passing sample feeds the [fragment stage](#nv097-alpha-test-and-blending), including texture alpha discard before Z writes. Setup outside this subset stalls at the unsupported method or at BEGIN for inconsistent state.

| Method | Supported configuration |
| --- | --- |
| `0x0184` | Bind context DMA A by RAMHT handle |
| `0x1B00`, `0x1B04` | 64-byte aligned offset, format `0x11229` selects A, color border, 2D, linear ARGB and one level |
| `0x1B08`, `0x1B0C` | Clamp to edge on all axes (`0x30303`), enable with bit 30 alone or disable with zero |
| `0x1B10`, `0x1B14`, `0x1B1C` | Upper half gives pitch in bytes, a nonzero multiple of 64. Use point minification and magnification at level zero (`0x01010000`). Width in high half and height in low half, 1–4096 each. |
| `0x1E60`, `0x1E70` | Zero general combiner stages, texture shader 1 for PROJECT2D or 0 for disabled |
| `0x0288`, `0x028C` | Final RGB input D and alpha input G select T0 (`8`, `0x1800`) or diffuse (`4`, `0x1400`) together |
| `0x1598` | Set U in low signed short and V in high signed short. The next immediate position latches these coordinates. |

[Method fields](https://github.com/XboxDev/nxdk/blob/master/lib/pbkit/nv_regs.h#L526-L615) follow nxdk. The model uses xemu’s [signed coordinates](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/pgraph.c#L2085-L2098), [linear image dimensions](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/texture.c#L218-L255), [stage and register codes](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/psh_regs.h#L28-L122), [rectangle sampling](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/glsl/psh.c#L1077-L1110) and [combiner input order](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/glsl/psh.c#L1506-L1570) as references.

With W and Q both one, integer edge weights interpolate texel coordinates as signed fractions. Point selection floors each coordinate and clamps to the last valid column or row. The model snapshots the descriptor at triangle setup, checks the final reachable byte against DMA, caller backing and physical RAM, then reads live texels as samples advance. It rejects feedback into the clipped color or Z ranges conservatively, including padding. Alignment and size limits define the accepted subset. Texture arrays, extra stages, mipmaps, other filters, cache coherence and hardware precision are unverified.

### NV097 swizzled textures

The same sampler accepts [SZ_A8R8G8B8](https://github.com/XboxDev/nxdk/blob/master/lib/pbkit/nv_regs.h#L530-L587) for a single 2D level in DMA A. At `0x1B04` set FORMAT to `0x10629 | (log2(width) << 20) | (log2(height) << 24)`. The accepted exponents are 0 through 12, subject to RAM and DMA bounds. The [dimensions come from FORMAT](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/texture.c#L214-L262). Stored linear pitch and IMAGE_RECT settings have no effect on this layout.

For [PROJECT2D](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/glsl/psh.c#L1077-L1110) the array or immediate UV values represent normalized coordinates. The sampler scales the signed interpolated fraction by the axis length before division, then clamps to the nearest edge. The [Morton layout](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/swizzle.c#L36-L64) interleaves low U and V bits, U first. Remaining bits on the longer axis select successive square blocks. DMA must cover exactly the reachable texels or more, with four bytes per texel and no row padding. The model reads live RAM for each sample. Physical texture cache behavior and hardware rounding await validation.

### NV097 alpha test and blending

[Fragment processing](core/nv2a/raster/fragment.omg) snapshots the controls for each triangle. Failed alpha comparisons discard the sample before any depth writes. A passing depth test may update Z even if the color mask is zero. Enabled color channels receive the blend result and the others keep their previous values. These draw controls do not affect clears.

| Method | Supported values |
| --- | --- |
| `0x0300`, `0x0304` | Alpha test and blending each accept 0 or 1 and start disabled |
| `0x033C`, `0x0340` | Compare interpolated alpha against the 8-bit reference using the same functions as depth. Program the function before drawing. |
| `0x0344`, `0x0348` | Source and destination factors support ZERO, ONE, source, destination and constant colors or alphas and their complements. SRC_ALPHA_SATURATE is supported on the source only. |
| `0x034C` | A8R8G8B8 constant color |
| `0x0350` | ADD, SUBTRACT, REVERSE_SUBTRACT, MIN and MAX. Set both factors and the equation before drawing with blending enabled. |

Method encodings follow [nxdk](https://github.com/XboxDev/nxdk/blob/master/lib/pbkit/nv_regs.h#L220-L306). The model follows xemu’s [alpha discard](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/glsl/psh.c#L1424-L1446) and [OpenGL blend and mask setup](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/gl/draw.c#L128-L176). The reference and constant start at zero. MIN and MAX compare unweighted channels. Other equations combine two byte products, clamp to 0–65025, divide by 255 and round to nearest. Signed equations and destination saturation stall the draw setup. Precision and reset defaults await hardware comparison.

### NV097 Z16 and Z24S8 depth tests

The [depth unit](core/nv2a/raster/depth.omg) compares screen-space integer Z with a 16-bit value or the upper 24 bits of the packed word for each covered sample. A passing packed depth store preserves the low stencil byte. Draw-time stencil comparisons and operations are unsupported. Use a read/write linear DMA object at `SET_CONTEXT_DMA_ZETA` (`0x0198`), format `0x118` or `0x128`, byte pitch in the upper half of `0x020C` and a 28-bit byte offset at `0x0214`. The draw validates both planes against RAM and their DMA limits before the first sample. The depth base and pitch must be aligned to the sample size (two or four bytes). The depth range must be valid and disjoint from the color range within the conservative clipped bounds. Changing the DMA limit can unblock a stalled vertex without resubmitting its XY pair.

| Method | Supported values |
| --- | --- |
| `0x030C` SET_DEPTH_TEST_ENABLE | 0 bypasses both depth reads and writes. 1 enables comparison. |
| `0x0354` SET_DEPTH_FUNC | `0x200` through `0x207` select NEVER, LESS, EQUAL, LEQUAL, GREATER, NOTEQUAL, GEQUAL and ALWAYS in order. Set explicitly before enabling a draw. |
| `0x035C` SET_DEPTH_MASK | 1 writes passing depth values. 0 keeps the previous depth. Failed comparisons leave both planes untouched. |
| `0x1980`, `0x1984` SET_VERTEX_DATA4S slot 0 | Two consecutive signed-short pairs, XY followed by ZW. The second word submits the vertex with the latched diffuse color. |

The [nxdk method definitions](https://github.com/XboxDev/nxdk/blob/master/lib/pbkit/nv_regs.h), [xemu register fields](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a_regs.h#L851-L870) and [xemu inline short handler](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/pgraph.c#L2642-L2654) establish encodings. This model assumes already transformed coordinates, W=1 and nonnegative signed-short Z. XY-only vertices still supply Z=0. Interpolation uses the same integer weights and rounding as color. Z24S8, floating depth, perspective, negative Z, stencil and hardware rounding validation remain open. The [depth guest](../../apps/xbox_probe/depth_guest.omg) establishes its first plane with ALWAYS, then draws an oppositely wound triangle using LESS.

### NV097 vertex arrays

[Vertex fetching](core/nv2a/raster/vertex_arrays.omg) feeds the same screen-space triangle pipeline. The supported method fields follow [nxdk](https://github.com/XboxDev/nxdk/blob/master/lib/pbkit/nv_regs.h#L477-L511) and [NV2A definitions](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a_regs.h). The [xemu method handlers](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/pgraph.c#L2254-L2303) and [vertex formats](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/gl/vertex.c) inform object selection, byte order and stride.

| Method | Supported values |
| --- | --- |
| `0x019C` and `0x01A0` SET_CONTEXT_DMA_VERTEX_A/B | Handles for readable linear local DMA objects |
| `0x1720`, `0x172C` and `0x1744` SET_VERTEX_DATA_ARRAY_OFFSET | Bit 31 selects B instead of A. Low 31 bits are a byte offset into the selected object. |
| `0x1760`, `0x176C` and `0x1784` SET_VERTEX_DATA_ARRAY_FORMAT | Bits 31–8 give byte stride, zero repeats one item. Slot 0 (XY) and slot 9 (UV) take `0x25` for two signed shorts. Slot 3 takes `0x40` for D3D BGRA bytes or `0x44` for OpenGL RGBA bytes. Writing zero disables slot 3 or 9. |
| `0x1800` ARRAY_ELEMENT16 | Two unsigned 16-bit indices, low half first |
| `0x1808` ARRAY_ELEMENT32 | One unsigned 32-bit index |
| `0x1810` DRAW_ARRAYS | First index in the low 24 bits, vertex count minus one in the high byte. The sequential path currently restricts the last index to 65,535. |

Every draw needs XY. Diffuse output requires slot 3, while [stage 0 texturing](#nv097-linear-textures) requires [texture attribute 9](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/nv2a_regs.h#L1442-L1454). The latter uses [unnormalized S32K components](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/gl/vertex.c#L106-L118) with U in the low half and V in the high half. These integer values specify texel units for linear images and normalized units for [swizzled images](#nv097-swizzled-textures). The model assumes Z = 0 and W = Q = 1 for arrays. It keeps immediate UV and array UV independent.

All enabled streams require aligned four-byte reads and strides. The board checks each stream against DMA limits and physical backing before accepting the operand. If either packed index is invalid, neither vertex is consumed. The full 32-bit index participates in address calculation for ARRAY_ELEMENT32. These [method numbers](https://github.com/XboxDev/nxdk/blob/master/lib/pbkit/nv_regs.h#L503-L517) and [index ordering](https://github.com/xemu-project/xemu/blob/master/hw/xbox/nv2a/pgraph/pgraph.c#L2514-L2555) also support non-increasing packets. Each eligible tick then reads one vertex from live RAM or advances a pending triangle by one sample. The FIFO head stays on the draw until the final vertex and its raster work complete. Timing is deterministic and uncalibrated. Floating-point attributes and programmable transforms remain unsupported.

Immediate and DMA submissions share primitive assembly. Lists consume independent triples. [Strips](https://learn.microsoft.com/en-us/windows/win32/direct3d9/triangle-strips) retain two vertices and alternate the corner replaced on each triangle, including degenerate ones. [Fans](https://learn.microsoft.com/en-us/windows/win32/direct3d9/triangle-fans) retain the first vertex as the center. Assembly continues across method boundaries and resets on END. This model rejects END after an incomplete list triple or an initial strip or fan with just one or two vertices.

The [guest replay](../../apps/xbox_probe/array_guest.omg) draws two triangles from interleaved, padded records through separate DMA contexts. The indexed variant draws the same frame using four vertices in a strip. [Board tests](tests/triangle.omg) also cover fan anchoring, degenerate strips, zero stride, split packets and rejected indices, offsets, ranges and permissions.

## Verification

Run `omega build --compare-tests consoles/xbox/build.omg` from the repository root with sibling Silicon available. The tests cover synthetic XBE mapping, bounds and failure handling, split versus uninterrupted x86 execution, and an out-of-range store that must leave RAM unchanged.

[ROM checks](tests/rom.omg) use only generated arrays. A synthetic reset vector jumps from the overlay into flash. Code there reads a word straddling the two regions, writes `0x5577` to low RAM and halts after four retirements. Restoring after the jump and splitting the remaining budget gives the same result and display phase. Another guest reads through a flash mirror boundary, writes through the RAM alias and exercises a faulting ROM write. These tests do not establish firmware or retail boot compatibility.

[PCI checks](tests/pci.omg) include a synthetic reset vector using 32-bit port operations with 16-bit defaults. It selects the host bridge and reads `0x02A510DE`. A direct-entry program reads the NV2A ID `0x02A010DE` with matching split, uninterrupted and replayed execution. Other checks cover absent functions, lane selection, independent BAR probes, unsupported writes, REP INSD, a faulting INS retry after the address latch changes, command masks, status acknowledgement, AGP renumbering, memory-window limits, vendor diagnostics, BAR0 and BAR1 relocation, suspended shadow RAM during sizing, overlap rejection, PFB capacity, GPU decode gating and replay after a blocked read. [PM checks](tests/lpc_pm.omg) cover fractional and wrapping timer reads, gated GPIO, strict exits and replay.

A synthetic x86 program writes two RGB565 pixels to RAM, changes the display start register, reads it back and halts. The test checks black before the flip and red and green afterward. Separate tests cover padded rows, failed reads, color expansion and vertical blank acknowledgement. [CRTC checks](tests/crtc.omg) verify split pitch and height fields, indexed byte accesses, register protection, 555 and 565 pixels, and output preservation on invalid modes or short buffers.

[Timing tests](tests/clock.omg) check fractional deadlines, 60,000 frames over 1,001 simulated seconds, a full-width idle interval and a restartable copy at the 720p boundary. The synthetic 480p guest enables INTR, samples status across the first edge, acknowledges it and stores the sequence 0, 1, 0. A checkpoint taken one tick before the edge reproduces the same observations, CPU position, retirement count, timestamp and display phase in a single run.

[Master tests](tests/nv2a.omg) relocate BAR0 to the reset window. An x86 guest changes NVCLK from 233,333,324 to 366,666,652 Hz after five retirements. On the tenth retirement PTIMER reaches five counts as the first vertical blank arrives. The guest reads both sources, clears them separately and checks masking. Running in split windows and restoring for a continuous 25-instruction run give identical samples and timer phase. Other tests cover software requests, rejected register accesses, a stopped clock and maximum-length idle at the highest encoded frequency.

[Timer tests](tests/ptimer.omg) verify clock conversion, maximum idle duration, counter rollover and masked alarm acknowledgement. An x86 guest polls at ticks 4, 7 and 10. It sees the alarm on the third read, clears it, records a zero status and samples TIME_LOW = 160 at tick 17. The guest halts after 20 retirements in split, replayed and uninterrupted runs. Retrying an invalid divider store costs no additional ticks.

A local read-only check of the 3,268,608-byte default.xbe in 007 – Everything or Nothing mapped 10 preload sections and deferred four. The loader reported 3,214,224 copied bytes and 3,474,436 zero-filled bytes, matching independent totals from the section table. This check stopped at mapping. Game execution remains unverified.
