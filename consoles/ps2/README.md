# PlayStation 2 execution

Start at [console.omg](console.omg) for entry and stepping. [The EE memory map](core/memory/memory_map.omg) routes register accesses to the device that owns them.

- Follow [kernel calls](core/kernel/kernel.omg) to [scheduling](core/kernel/scheduler.omg) and [saved thread frames](core/kernel/thread_context.omg).
- Follow [DMAC](core/dma/dmac.omg) to [GIF DMA](core/dma/gif_dma.omg), [packet handling](core/graphics/gif.omg) and [GS state](core/graphics/gs.omg).
- [Interrupt delivery](core/interrupts/delivery.omg) connects [timers](core/devices/timers.omg) and devices to the CPU. [SIF](core/sif/sif.omg) connects the [IOP](core/iop/iop.omg).

## EE reset

Firmware reset enables the R5900 [kernel segment 3 mapping](https://docs.alexrp.com/mips/ee.pdf#page=117). Guest TLB entries translate kernel fetches, loads and stores in `E0000000–FFFFFFFF` before the board checks the physical bus. The [ROM tests](tests/rom_tests.omg) map the last virtual page, round-trip both 64-bit lanes of a saved register and verify that write protection faults before any RAM access. Keep the CPU and its TLB with RAM across slices. ELF entry retains direct bus addressing. This does not enable a full MMU, deliver TLB exception vectors or relax CACHE restrictions.

The [ROM0 probe](../../apps/ps2_rom_probe/README.md) exercises an EE firmware reset independently of the direct ELF loader. Call `reset_ee(@mutable ps2)` and then `run_with_rom(@mutable ps2, ram, rom, budget)`. Supply fresh zeroed RAM for a cold boot. Keep the same RAM and immutable 4 MiB ROM across slices. The board allows short ROM backing for [synthetic tests](tests/rom_tests.omg) and faults on every unbacked access.

The reset PC is `0xBFC00000`. ROM0 spans physical `0x1FC00000–0x1FFFFFFF` and the corresponding KSEG0 and KSEG1 aliases. Stores fault. Calls use no host clock, synthetic syscall services or file I/O. The EE-only mode leaves the IOP idle. Neither reset mode initializes a disc or populates the direct-entry kernel.

A cold reset sets `rom_reset`. Preserve that field, CP0 and shared memory across slices. When the EE reports SYSCALL, [Silicon](https://github.com/CathedralOS/Silicon/tree/main/processors/r5900) enters the guest's common exception vector. [The EE Core User's Manual](https://docs.alexrp.com/mips/ee.pdf#page=105) specifies the normal address `0x80000180` and bootstrap address `0xBFC00380` when BEV is set. The guest handler must update EPC itself and return with ERET. A missing vector faults on fetch. No fallback service is invoked.

On firmware reset, [the EE DMAC](core/dma/dmac.omg) drives INT1 before each instruction fetch. Completion on an even EE tick is visible to the next issue, including across a budget split. Silicon samples the level, checks CP0 masks and selects the guest interrupt vector at `0x80000200` or `0xBFC00400` with BEV set. No instruction is issued at the cancelled PC. The first handler instruction uses the ordinary fetch and time charge. The guest must acknowledge D_STAT. ERET can return to a branch whose delay slot was cancelled. INT0 and timer interrupt entry remain disconnected on this path. Raw and kernel-assisted ELF execution retain their previous behavior.

The syscall attempt charges the ordinary tick and fetch waits, with coincident DMA and IOP edges still processed. It adds neither a retirement nor a direct-entry service. At a slice boundary after entry, `report.pc` holds the vector, `report.cause` and `report.epc` describe the event, and the next instruction fetch executes guest code. Other synchronous exceptions retain their diagnostic stops. [ROM tests](tests/rom_tests.omg) exercise a user call, guest reads of Cause and EPC, ERET, delay slots, an unbacked bootstrap vector and paired replay.

For an EE reset with the shared IOP RAM window attached, use `run_with_iop_ram(@mutable ps2, ram, rom, iop, budget)`. Supply separate zeroed 32 MiB EE RAM and 2 MiB IOP RAM and preserve both across calls. [The EE memory map](https://psi-rockin.github.io/ps2tek/#memorymap) exposes the IOP bytes at `0x1C000000–0x1C1FFFFF`. KSEG0 and KSEG1 aliases begin at `0x9C000000` and `0xBC000000` and require kernel access. The current bridge supports aligned 8-, 16- and 32-bit data transfers only. EE fetches from that window, wide transfers, unbacked bytes, and accesses with the bridge detached fault. The original `run_with_rom` leaves the bridge detached. No IOP boot data is prefilled.

With the window detached, an SCPH-39001 ROM0 reset stopped at a word read from `0xBC0003F0` after 6,297,658 EE instructions. Attaching zeroed IOP RAM reached the ten-million-instruction budget at `0x9FC42944` with 68 serial bytes sent. This establishes access to the mapped word. The IOP had not executed any instructions.

## Direct entry with a reset IOP

Use `boot_elf_paired(@mutable ps2, file, ram, seed)` to start the EE at the mapped ELF entry with the IOP at the ROM0 reset vector. Supply the raw KERNEL bytes in `seed`, or an empty slice for a synthetic image. A rejected load leaves the previous state and EE RAM intact. Attach any [configuration banks](#optional-read-only-configuration) after a successful load.

Call `run_paired_graphics(@mutable ps2, ram, vram, rom, iop, budget)` from tick zero. The kernel service path is enabled. Preserve the board, EE RAM, [GS local memory](#flat-sprites-and-local-memory), immutable ROM0 and IOP RAM across slices. The host probe uses 32 MiB, 4 MiB, 4 MiB and 2 MiB respectively. Tests can use shorter buffers with checked access. Empty or oversized ROM0 and IOP RAM, a late join, or a switch between paired direct entry and the other runners returns `IopUnavailable` without advancing. The [paired reset schedule](#paired-ee-and-iop-reset) determines issue order and faults.

This combines two different startup points for diagnostics. The EE skips firmware initialization. The IOP runs real instructions from reset. No one sets MSFLAG or SMFLAG on their behalf. An IOP waiting for [the EE's SIFINIT](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/system/sifman/src/sifman.c#L113-L140) can therefore wait indefinitely while the EE checks for an IOP response. The two CPUs share the mailbox and IOP RAM. The paired IOP supports [SIF0 send](#iop-sif0-send) and [SIF1 receive](#iop-sif1-receive). No RPC completion or disc service is implied.

[Direct-entry tests](tests/paired_entry_tests.omg) execute a synthetic ELF and independent IOP reset program. The EE publishes at tick 16. The IOP receives on that edge, computes the response, writes memory and publishes at ticks 80 and 96. The EE observes the new values one tick after those writes. The tests split at both load and branch delays and check that removing the sender leaves the receiver polling.

## Paired EE and IOP reset

Call `reset_ee(@mutable ps2)` and then `run_paired(@mutable ps2, ram, rom, iop, budget)` from tick zero. Preserve the console and both caller-owned RAM buffers between budgets. A late attempt to start the IOP after advancing the EE alone returns `IopUnavailable` without advancing either processor. The EE-only calls continue to leave the IOP idle.

The [IOP driver](core/iop/iop.omg) runs Silicon's R3000A from `0xBFC00000` with PRId `0x1F` and Status.BEV set. Both processors fetch from the same immutable ROM0. The [IOP bus](core/iop/memory.omg) maps the 2 MiB IOP RAM at zero and its KSEG0 and KSEG1 aliases. An IOP store at offset `0x3F0` is visible to the EE at `0xBC0003F0`. Both buses use [checked little-endian transfers](core/memory/memory_io.omg). No data is copied between separate images of the shared memory.

One IOP cycle corresponds to eight EE ticks. On coincident events the EE instruction completes, the SIF beat runs if due, then the IOP issues an instruction. The first IOP issue is at tick eight. The next edge advances by eight times Silicon's step cost. This ordering assumes the current zero-wait-state EE bus. It does not model bus contention, cache timing or pipeline overlap. The IOP interrupt controller receives SBUS IRQ1, CD/DVD IRQ2, DMA IRQ3, timer IRQs 14–16 and i.Link IRQ24. Other IOP interrupt sources remain idle. An unsupported IOP bus transaction latches `IopFault` and preserves the separate EE report. Inspect `ps2.io_processor.cpu.last_fault` and `ps2.io_processor.opcode`.

[Paired tests](tests/iop_tests.omg) execute a shared synthetic ROM. The CPUs select different code using PRId, exchange values in both directions and resume through branch and load delays. Tests also cover memory aliasing, truncated RAM and ROM, ROM writes and a sticky IOP stop.

### Optional IOP ROM1

Use `run_paired_with_rom1(@mutable ps2, ram, rom0, rom1, iop, budget)` from reset to attach the ROM1 filesystem as a separate immutable slice. Keep the same images across all calls. `run_paired` supplies an empty slice. The [ROM probe](../../apps/ps2_rom_probe/README.md) requires explicit input and checks the filesystem extent before attaching it.

[PS2Ident](https://github.com/ps2homebrew/PS2Ident/blob/12e38fdd22bc632859d2492ee306cdcaca42793b/sysman/rom.c#L63-L106) places ROM1 at the beginning of DEV1. The [PCSX2 IOP map](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/IopMem.cpp#L65-L78) locates it at physical `0x1E000000`. The supported profile decodes byte, halfword and word data reads at this base and the `0x9E000000` and `0xBE000000` aliases. [SSBUSC](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/system/ssbusc/src/ssbusc.c#L25-L74) must retain the normal DEV1 base at `0x1F801400`. Bits 16–20 of `0x1F80100C` give the [window size exponent](https://github.com/ps2homebrew/PS2Ident/blob/12e38fdd22bc632859d2492ee306cdcaca42793b/sysman/rom.c#L26-L31). The entire read must fit both the window and the supplied bytes.

The [bus](core/iop/memory.omg) limits backing to 512 KiB for this profile. Absent and oversized slices, unbacked reads, remapped bases, instruction fetches and writes fault. It adds no EE mapping, neighboring ROM regions, address mirroring or wait states. [Guest tests](tests/rom1_tests.omg) cover alias and lane selection, load delay and replay, controller settings and rejected accesses.

### IOP startup bus registers

The [IOP system bus controller](core/iop/control.omg) accepts aligned data words through physical, KSEG0 and KSEG1 aliases. Silicon enforces user-mode access restrictions.

- An SBUS control read at `0x1F801450` selects the MIPS IOP (bit 31 clear) in PS2 mode (bit 3 clear). The low bit supports the save, disable and restore sequence in [IOP cache maintenance](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/system/loadcore/src/loadcore.c#L1424-L1432). The word starts at zero and accepts only values zero and one. This models the configuration latch without generating an interrupt. Writes that request any other bit, including a mode change, and accesses to `0x1F801454` fault.
- SSBUSC address and delay/configuration registers at `0x1F801000–0x1F801020` and `0x1F801400–0x1F801420` retain masked writes. Channel 0 mirrors channel 11. The address limits depend on the channel. ADER clears on writing a one. The board does not yet raise external address errors. Common delay retains 18 bits.
- The MIPS PS2 configuration in the cited hardware notes supplies the initial address and delay fields. Common delay starts at zero. These are deterministic profile choices. Hardware power-on values have not been measured here. Configuration writes do not model wait timing, move ROM0 or implement the attached devices.
- [Retail MPU board ID](PROVENANCE.md#reset-io-and-ee-serial) returns `0xFFFF` on EE and IOP halfword reads of `0x1F803800` or its direct aliases. This requires the normal EXTR base and a window of at least 8 KiB. [Guest tests](tests/pif_tests.omg) cover signed and unsigned loads, IOP load delay, replay, changed window settings and rejected accesses. No other PIF ports or TOOL functions are inferred.
- A byte or word write at `0x1F802070` records the diagnostic pattern, width in bytes, write count and IOP cycle when channel 8 has the standard mapping and sufficient range. No peripheral responds to reads. Inspect `ps2.io_processor.control`.

On a local SCPH-39001 paired reset, the IOP reached the SBUS control read at cycle 18, then the boot ROM delay register at cycle 28 and the diagnostic port at cycle 65. The IOP first wrote `0xFFFE0140` at IOP cycle 191, EE tick 1,528.

### IOP memory configuration

[PS2SDK cache maintenance](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/system/loadcore/src/loadcore.c#L1439-L1476) saves, programs and restores the CPU-local BIU configuration at `0xFFFE0130`. This address accepts supervisor word accesses only and has no physical alias. Silicon handles the CPU's isolated reads and writes under Status.IsC. An isolated store changes the internal cache array without touching IOP RAM. Ordinary instruction fetches still use coherent memory.

The DRAM configuration register at `0x1F801060` accepts aligned words at the physical address and both kernel aliases. The [controller](core/iop/control.omg) starts both settings at zero and retains all 32 bits for readback. Save `cache_control` and `ram_config` with the controller. Readback masks and power-on values are model assumptions. The [related PS1 register map](https://psx-spx.consoledev.net/memorycontrol/) does not establish PS2 bit meanings. The two MiB installed memory, alias rules and wait states stay fixed.

[Guest tests](tests/iop_tests.omg) check split execution through a pending load and an isolated store, restoration of the saved word, aliases, permissions, rejected widths and reset. The paired [ROM probe](../../apps/ps2_rom_probe/README.md) exposes both settings.

In a local sample of 20 paired ROM0 resets the first BIU write occurred at cycle 226 or 268. The next DRAM configuration write occurred at cycle 1,712 or 1,754. All 20 eventually displayed BIU `0x0001EDD8` and DRAM `0x8000283D` at the subsequent SBUS control store between cycles 45,736 and 47,195. The sampled values come from guest stores. They are never preset. With the SBUS save and restore sequence in place, all 20 reached a byte read at CD/DVD address `0xBF402005` between cycles 272,558 and 277,928. This is a firmware checkpoint only.

### CD/DVD startup with an empty tray

The [IOP CD/DVD port](core/iop/cdvd.omg) models byte transactions through the physical, KSEG0 and KSEG1 aliases of `0x1F402000` while the SSBUSC channel retains its standard base. The deterministic profile starts with an initialized mechanism, a closed stationary drive, no disc and no DEV9 adapter. It omits the physical startup delay and bus wait states.

- NREADY at `+05` starts at `0x48`. In addition to [PS2tek's ready bit](https://psi-rockin.github.io/ps2tek/#cdvdioports), the initialized mechanism drives bit 3 as defined by [PCSX2](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/CDVD/CDVD_internal.h#L79-L86). Neither status bit reports installed media.
- The EE can read NREADY as a byte at the same physical address or either direct alias. The [EE register map](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/Memory.cpp#L384-L397) and [byte handler](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/Memory.cpp#L476-L481) in PCSX2 route this access to the [IOP drive](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/CDVD/CDVD.cpp#L1593-L1595). The EE samples the current command status before a coincident IOP store. Polling leaves the error and interrupt latches intact. Activity counters and timestamps cover only IOP transactions. Other EE CD/DVD accesses remain unsupported.
- At `+04`, NOP completes immediately. Standby, Stop, Pause, Seek, ReadCd and ReadDvd requests of the [documented lengths](https://psi-rockin.github.io/ps2tek/#cdvdncommands) terminate with [no-disc error `0x12`](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/CDVD/CDVD.cpp#L1750-L1761). The byte at `+06` clears on read. The error flag at `+05` reports the last command. Only 11 parameter bytes may be staged at `+05`. The empty drive never requests DMA.
- Completion sets bit 0 at `+08`, latched on IOP IRQ2. This follows [PS2SDK CDVDMAN](https://github.com/ps2dev/ps2sdk/blob/master/iop/cdvd/cdvdman/src/cdvdman.c#L4141-L4150) and [PCSX2](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/CDVD/CDVD_internal.h#L41-L48) where PS2tek describes bit 1. Acknowledge the drive by writing one to that bit. Clear IOP I_STAT separately. The source must fall before another edge can arrive.
- S-command `05` at `+16` snapshots drive status into the sticky register and makes one status byte available at `+18`. Bit 6 of `+17` stays clear until the result is consumed. Synchronous commands generate no completion IRQ. The parameter port accepts [up to 16 bytes](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/CDVD/CDVD.cpp#L2870-L2879). Unsupported requests preserve staged parameters.

Unrecognized commands, unsupported parameter lengths, an empty result port, attempts to overwrite unread results, instruction fetches and wide transactions fault without changing controller state. [Tests](tests/cdvd_tests.omg) check the error and interrupt latches, parameter bounds, port direction and timing through a split R3000A guest execution.

Without configuration backing, in a paired SCPH-39001 control run with only bit 6 set, firmware read NREADY 139,585 times by ten million EE ticks. With the initialized profile, SCPH-39001 reached a byte store of [OpenConfig](https://github.com/ps2dev/ps2sdk/blob/master/iop/cdvd/cdvdman/src/cdvdman.c#L8201-L8225) (`0x40`) to `0xBF402016` at IOP cycle 273,828. SCPH-10000 reached the same unsupported command at IOP cycle 273,479. Each probe recorded seven accepted CD/DVD transactions. Neither observation demonstrates a completed firmware boot.

### Optional read-only configuration

The [paired probe](../../apps/ps2_rom_probe/README.md) accepts an explicit `--nvm` path. It reads only three extents of the supplied 1,024-byte file. The [ROM directory](boot/romdir.omg) must provide one bounded ROMVER record of 14 or 16 bytes. The [layout selector](core/iop/config.omg) uses the leading four ASCII digits for 1.xx and 2.xx. Unsupported or ambiguous versions fail before execution. This follows the [ROMVER identification](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/ps2/BiosTools.cpp#L85-L115), [layout table](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/CDVD/CDVD_internal.h#L230-L247) and [bank limits](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/CDVD/CDVD.cpp#L296-L336) used by PCSX2.

| Bank | 16-byte records | Before 1.70 | From 1.70 |
|---|---:|---:|---:|
| 0 | 4 | `0x280` | `0x270` |
| 1 | 2 | `0x300` | `0x2B0` |
| 2 | 7 | `0x200` | `0x200` |

After reset, the host may populate `io_processor.drive.config.banks` with the 208 bytes in bank order and set `attached`. The [S-command sequence](https://github.com/ps2dev/ps2sdk/blob/master/iop/cdvd/cdvdman/src/cdvdman.c#L8201-L8269) starts by staging mode zero, bank and positive record count. OpenConfig (`0x40`) returns one zero status byte. Each ReadConfig (`0x41`) exposes the next 16 bytes in stored order, including the original checksum byte. The result cursor survives a pause after any byte. CloseConfig (`0x43`) ends the session and returns one zero byte. Overruns, writes, out-of-order commands and absent backing fault. No general NVM access or persistent writes are provided.

With matching local inputs, SCPH-39001 and SCPH-70012 each completed 268 drive transactions before stopping at an IOP read of `0xBF803204`. SCPH-10000 stopped at a store to `0xBF8014A4` after 269 drive transactions. A detached SCPH-39001 repeat still stopped on OpenConfig. These are firmware initialization checkpoints.

### IOP scratchpad

The [scratchpad](core/iop/scratchpad.omg) stores two independent 1 KiB banks in `ps2.io_processor.scratch`. Reset clears both banks and leaves them unmapped. Supervisor word stores to `0xFFFE0140` place bank 1 and stores to `0xFFFE0144` place bank 0. The local profile accepts distinct bases at `0x1F7FFC00`, `0x1F800000` and `0x1F800400`. Remapping preserves the bank's contents. A rejected store leaves both mappings and all data unchanged.

The IOP can read and write aligned bytes, halfwords and words through the low and KSEG0 aliases. The EE bridge only exposes shared IOP main RAM. Control reads, fetches, KSEG1 scratchpad accesses and unplaced banks fault. These limits leave unverified cache and alias behavior explicit. The [synthetic guest](tests/iop_tests.omg) writes the final word in each bank and remaps a bank during a load delay, checking both split and uninterrupted execution.

SCPH-39001 paired reset placed bank 1 at `0x1F800400` and bank 0 at `0x1F800000`. It first programmed the IOP DMA priority register `0xBF8010F0` at IOP cycle 205, EE tick 1,640. This verifies the firmware's setup writes only.

### IOP expansion interface and 32-bit timers

The EE and IOP read the same DEV9-C revision from the [IOP bus controller](core/iop/control.omg) at `0x1F80146E` through byte and halfword reads. The default expansion-bay profile reports `0x30`. Set `io_processor.control.pcmcia` after reset for the PCMCIA profile (`0x20`). These are [PS2SDK revision families](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/common/include/dev9regs.h#L21-L61) as [identified by DEV9](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/dev9/dev9/src/ps2dev9.c#L247-L260), with the other bits held at zero. The choice is independent of adapter presence and of the firmware filename. The EE accepts the physical address and both direct kernel aliases. Reads do not drive the DEV9 output lines. [A paired guest](tests/reset_io_tests.omg) checks both profiles, splits execution at a branch slot and waits for the IOP load delay. Adjacent addresses, writes and user-mode use of a kernel alias still fault.

[PS2SDK EECONF](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/system/eeconf/src/eeconf.c#L145-L161) takes different paths based on that byte. In the default expansion-bay mapping, a zero halfword store to `0xB600000A` records the transaction count and last IOP bus cycle. Its physical effect on the video encoder is unknown. Reads, other values and widths, and access after remapping the standard channel 11 window fault. There is no inferred encoder response.

[Timers 3–5](core/iop/root_counters.omg) use the [PS2tek registers](https://psi-rockin.github.io/ps2tek/#ioptimers) starting at `0x1F801480` with a 16-byte stride. Word accesses select count, mode and target at offsets 0, 4 and 8. Mode also supports the [TIMRMAN halfword accesses](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/system/timrman/src/timrman.c#L314-L382). The deterministic reset profile starts count and target at zero, mode at `0x400`. Each IOP edge advances the timers before DMA and CPU issue, including OTC bus holds, under the current zero-wait bus. Timers 4 and 5 divide the free-running IOP clock by 1, 8, 16 or 256. The divider phase follows [PCSX2's cycle alignment](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/IopCounters.cpp#L628-L665).

Mode writes clear count and arm interrupts. Target writes rearm pulse interrupts. Compare and wrap latch flags independently, including simultaneous events at target zero. Zero return resets the count on compare. Reading mode clears the flags and leaves [I_STAT bits 14–16](https://psi-rockin.github.io/ps2tek/#iopinterrupts) alone. Pulse interrupts support one-shot and repeat. Gating, LEVL toggle, timer 3 HBLANK and timers 0–2 remain unsupported.

[Synthetic tests](tests/iop_timer_tests.omg) cover register rejection, prescalers, overflow, rearming, R3000A interrupt entry and split execution. In paired probes with matching local NVM images, SCPH-10000 and SCPH-39001 programmed timer 5 to mode `0x470` and target `0xFFFEE000`, then stopped on reads at `0xBE000000` and `0xBD000060` respectively. SCPH-70012 stopped earlier at `0xBF80847C`. Both later models issued one zero halfword strobe. These probes establish firmware setup transactions only.

### IOP i.Link reset

The [i.Link controller](core/iop/ilink.omg) uses a disconnected, single-node profile. The [EECONF sequence](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/system/eeconf/src/eeconf.c#L118-L136) probes `0x1F80847C`, requests a PHY reset, polls NodeID, clears the receive FIFO and acknowledges three interrupt registers. The probe value `0x10000001` and local NodeID `0xFFC00001` follow the [retail observations recorded in PCSX2](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/FW.cpp#L61-L80). This is a fixed controller profile across firmware revisions, independent of whether an external connector is present.

PHY register 1 supports [iLinkman's word commands](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/iLink/iLinkman/src/iLink_PHY.c#L14-L56) at offset `0x14`. Writes retain root holdoff and gap count. Initiate Bus Reset is a pulse that increments the reset counter and raises PhyRst. A read after configuration returns the register number and data in the low halfword and raises PhyRRx. No pre-configuration PHY value is assumed. Reset and register transfers are synchronous, so NodeID remains the sole local node and no busy latency is modeled. No self-ID packet, remote traffic or DMA is generated.

The [three interrupt banks](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/iLink/iLinkman/src/include/iLink_internal.h#L159-L193) at offsets `0x20`, `0x28` and `0x30` latch pending bits. Writing ones clears selected bits. The adjacent mask words enable delivery on a rising combined signal to [IOP IRQ24](https://psi-rockin.github.io/ps2tek/#iopinterrupts). I_STAT needs separate acknowledgement. Other PHY registers, link control, data and DMA ports, narrow accesses and instruction fetches fault.

[Paired tests](tests/ilink_tests.omg) cover the setup sequence across a budget split, PHY status, invalid commands, interrupt masking and acknowledgements. With matching local NVM, SCPH-70012 reached `0xBD000060` at IOP cycle 564,597 after the controller probe and reset.

### IOP DMA and interrupts

The [DMA register file](core/iop/dma_registers.omg) accepts aligned word transactions at the physical, KSEG0 and KSEG1 aliases. Channels 0–12 have MADR, BCR and CHCR. The SIF0 and SIF1 BCR ports also accept halfword writes to the low block-size lane, preserving the upper block count. SPU1 and SIF0 also have TADR. The remaining tag counts are available for SPU1, SIF0 and SIF1. The profile starts with DPCR and DPCR2 at `0x07777777`, the three i.Link priority fields at `0x777`, and global gates off. These values give every ordinary channel priority 7 and leave it disabled. The i.Link, USB and CPU fields have no scheduling effect here.

The [controller](core/iop/dma.omg) selects the lowest numeric priority among enabled channels with a start bit and request. Ties rotate down from the previous winner, starting with channel 12. The forced channel 6 ordering-table clear (OTC), [SIF0 sender](#iop-sif0-send) and [SIF1 receiver](#iop-sif1-receive) can request the bus. Other channel starts, unsupported tag registers and wrong widths fault. No device response is synthesized.

With DMACEN and the channel enabled, an OTC burst starts at the next IOP edge. While held, each IOP cycle writes one 32-bit backward link into shared RAM instead of issuing an instruction. The final word is `0x00FFFFFF`. A low BCR count of zero selects 65,536 words. A 24-bit aligned cursor and remaining count survive split budgets and suspension. The burst leaves MADR and BCR unchanged. An access outside 2 MiB or a short backing slice stops the transfer with a bus error and no completion. This timing model omits bus startup overhead and EE stalls.

DICR and DICR2 latch individually enabled transfer completions. Their flag bits clear on writes of one. DICR bit 23 and DMACINTEN bit 0 gate the master flag. Bus error overrides both. DMACINTEN bit 1 masks the output without changing the flag. The [IOP interrupt controller](core/iop/interrupts.omg) latches the rising DMA signal in I_STAT bit 3. I_STAT bits clear on writes of zero. I_MASK and I_CTRL gate Silicon's R3000A external interrupt input. Reading I_CTRL disables interrupts and returns the previous enable bit.

The [tests](tests/iop_dma_tests.omg) check register rejection, priority rotation, interrupt masking, pause and resume, address wrap and a guest-triggered OTC burst through interrupt entry. They compare split execution across the three DMA writes with uninterrupted execution. A local paired SCPH-39001 reset issued a diagnostic byte write at IOP cycle 221, then reached the cache control write at `0xFFFE0130` at cycle 268 (EE tick 2,144). The synthetic guest verifies OTC behavior separately from these early firmware register accesses.

## Reset I/O and EE serial output

The EE and IOP can both read the TOOL board ID byte at physical `0x1F803204` and its KSEG0/KSEG1 aliases. This retail profile assumes an absent board returns `0xFF` on a pulled-high bus. The exact byte on retail hardware is unverified. Wider loads, stores, instruction fetches and neighboring addresses remain unmapped.

The EE can write two [DEV9 halfword registers](core/devices/dev9.omg) through the IOP window and its KSEG0/KSEG1 aliases. Physical `0x1F801470` accepts zero. Physical `0x1F801472` accepts zero or one. A first store establishes a known level. Subsequent changes advance the edge count and record the transaction tick in `ps2.dev9`. Repeating the same level preserves the timestamp. These latches do not drive a simulated expansion device. Reads, other values, other widths and adjacent DEV9 registers fault.

### Video encoder transactions

[EE decode](core/graphics/dve.omg) connects two register layouts to a single [serial device](core/graphics/dve/serial.omg). Both accept physical, KSEG0 and KSEG1 addresses subject to the normal access checks. The separate IOP EECONF strobe is unchanged. All device and controller state travels with the board across execution slices.

* At `0x1A000000`, use halfwords. Offsets 4 and 8 retain the low halfword of setup writes. At +0A, zero requests standby and one releases it. The initial level reads as one. Actual power transitions are unmodeled.
* Write 3 at +06 to acknowledge the previous transfer. Select target 0x42 at +02, stage a register number at +10 and issue 0x81 at +00 to select it. For a one-byte write, also stage the payload at +12 and issue 0x82 instead. With target 0x43, command 0x81 moves the selected register into +10. A committed transfer sets +06 bit 1 until acknowledgement. Reading status has no side effects.
* At `0x1F801900`, the EE uses byte accesses except for a halfword 1 releasing the +18 standby request. The observed byte zero requests standby. Setup bytes at +07 and +0A through +0D are retained. The address at +04/+05 is 0x0042. Stage a register at +00 and write 1 to +06 to select it. Write 3 to +06 to read it back through +00. Writing 8 at +08 clears the transaction marker. Status bit 0 models a busy controller at the issue tick and clears on the next tick, regardless of polling frequency.
* The board accepts both layouts to support different reset sequences under the same test profile. This does not establish that both ports coexist on hardware. Unsupported addresses, widths, command lengths, reads without a selected register and unknown targets fault. A failed command leaves the previous device state intact.

[PCSX2](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/Memory.cpp#L239-L316) informed the halfword register layout and transfer lengths. Local reset traces determine direction here. The 0x42 phase carries the index, followed by 0x43 and a data load. Later firmware performed the same reads through the byte interface. The two layouts are also described in [PS2-native's reference notes](https://github.com/fabegalo/ps2-native/blob/main/docs/REFERENCE-AUDIT.md). No firmware is part of the tests.

The 256-byte register bank starts at zero as a modeling assumption. The physical reset values, per-register functions, transfer latency, error flags and effects on video output are unverified. [Guest and bus tests](tests/dve_tests.omg) cover nonzero readback, aliasing, split execution, privilege, faults, status and reset. [Setup tests](tests/reset_io_tests.omg) cover the original latches.

### EE serial output

The [EE serial port](core/devices/sio.omg) exposes polling and a transmit-only endpoint under `0x1000F100` and its two supervisor aliases. Use 32-bit accesses to the control registers and a byte store for TXFIFO.

| Offset | Supported behavior |
| --- | --- |
| 0x00 LCR | CPU clock selection and 7/8 data bits, one/two stop bits and parity configuration. |
| 0x10 LSR, 0x20 IER | Clear line status with no receiver. Interrupt enables must stay zero. |
| 0x30 ISR | Bits 12–15 give the transmit queue length. Bit 1 latches when the queue drains. Writing one to bit 1 or queuing a new byte clears the latch. |
| 0x40 FCR | Bits 0 and 2 together discard pending transmission and hold the transmit FIFO in reset. Previously completed bytes remain available. |
| 0x50 BGR | Low byte sets the divisor and bits 8–9 set the power-of-four prescaler. |
| 0x80 TXFIFO | Eight transmit slots. The oldest byte remains counted until its frame completes. |

Set LCR bit 5 and a nonzero BGR divisor before transmitting. Each serialized bit consumes `256 × divisor × 4^prescaler` logical EE ticks. A frame includes one start bit, data bits, optional parity and stop bits. Queue depth, phase and the completed-byte ring are part of the console snapshot. `ps2.serial.sent` counts completed bytes. The latest 256 are available by zero-based sequence number in `ps2.serial.history[sequence & 255]`. No host output occurs inside the board. FIFO occupancy at the frame boundary and empty-event behavior are functional assumptions. Unsupported accesses, full-queue writes, reprogramming the line or baud rate mid-frame, and receive FIFO reads fault.

[Reset I/O tests](tests/reset_io_tests.omg) exercise alias and privilege checks, DEV9 transitions and replay, guest polling across a split budget, FIFO overflow and reset, seven-bit data, clock wraparound and access faults. With Silicon `d0c2abb`, 17 of 20 local ROM0 images reached a graphics register store at `0xB2000010`. The other three stopped at an unsupported division instruction. In an instrumented run, SCPH-10000 programmed LCR to `0x20` before that stop. Synthetic tests verify the completed bytes.

With Silicon `6b766ef` and a ten-million-instruction limit, an instrumented reset probe recorded two transitions on `0x1472` for 17 local ROM0 images. Three showed no pulse. All 20 transmitted 54–66 bytes before stopping on the same unsupported MCH_RICM broadcast write, `0x80460060` at `0xB000F430`, after 4,175,917–5,571,111 instructions. No external serial device was attached.

## Image Processing Unit

The [IPU](core/devices/ipu.omg) handles control, input buffering and quantization-table commands. Keep `ps2.ipu` and `ps2.state.interrupts` in checkpoints. The EE sees physical `0x10002000` and both privileged kernel aliases.

- IPU_CTRL at +0x10 takes word accesses. Writes retain IDP, AS, IVF, QST, MP1 and PCT. Reserved IDP 3 and PCT 5–7 fault. Zero is accepted for the unconfigured picture type. IFC counts queued input quadwords. BUSY shows a command waiting for more input. OFC, CBP, ECD and SCD read zero. RST (bit 30) drops queued and partially consumed input and reads back clear. Ending a pending command by reset latches INTC bit 8. Idle reset leaves pending requests alone. This profile retains completed tables and thresholds across a soft reset.
- IPU_CMD at +0 accepts words and doublewords. Only the low word issues a command. BCLR (command 0) clears the input FIFO and sets the seven-bit position when the input DMA channel is inactive. SETTH (command 9) sets the two nine-bit alpha thresholds. Each finishes on issue and latches INTC status bit 8 even if masked. Acknowledge the line by writing that bit to INTC_STAT. IPU_CMD reads zero in the absence of a decoded result.
- IPU_BP at +0x20 reports bit position, external input count and the number of internally held quadwords. The [input path](core/devices/ipu_input.omg) loads one quadword on demand. A partially consumed quadword remains available to the next command.
- Input at `0x10007010` and its two kernel aliases accepts aligned quadword stores carrying both halves at once. The eight-entry FIFO consumes bytes in ascending address order, high bit first in each byte. A ninth store to a full FIFO faults without changing the queue. Hardware stall timing is unmodeled.
- SETIQ (command 5) skips FB bits (0–32), then consumes 64 bytes into the intra or non-intra table selected by bit 27. SETVQ (command 6) consumes 32 bytes for the 16-entry RGB16 palette and takes no options. If the stream runs out, the remaining skip, partial byte and staging table are saved. A later store resumes the command. Only a complete table replaces the previous one and raises the command-end interrupt. Tables retain stream order for a future decoder.

A second command while busy, IPU_TOP, output reads, stream decoding, reserved options and unsupported widths fault. No MPEG decoding, conversion, IPU DMA or processing latency is modeled. [Table tests](tests/setiq_tests.omg) exercise both command and data arrival orders, bit offsets, reset during an upload, the maximum skip at an exact buffer boundary and palette uploads with further data queued.

[Tests](tests/ipu_tests.omg) cover simultaneous status and mask behavior, a split through command completion and reset, both kernel aliases, rejected user access and the first unsupported FDEC. See [reference notes](PROVENANCE.md#ipu-and-ee-setup).

## EE memory initialization

The [memory controller](core/memory/mch.omg) models selected 32-bit registers under physical `0x1000F400` and the supervisor aliases. A successful boot or reset clears pending operations, device IDs and programming history. Include `ps2.memory` in a checkpoint. It contains both the live device chain and any transaction waiting to complete.

- `0x1000F500` accepts the observed cold-start words 1 and `0xFFFFFFFF`. It records the word only. Its meaning is unknown. Reads and other values fault.
- `0x1000F510` records the observed zero-word setup write and its last bus tick. No read mask or effect on other registers is established. Reads, other widths and nonzero writes fault.
- `D_ENABLER` at `0x1000F520` reports `0x1201` as a fixed reset profile across all input images. No board revision is inferred from a ROM filename. The DMA hold bit follows writes to `D_ENABLEW` at `0x1000F590`.
- `F400`, `F420`, `F450`, `F460`, `F480`, `F490`, `F4A0` and `F4C0` retain written values for readback. Only `F400` permits a read before its first write, returning zero. `F480` also permits a low halfword read. These latches have no modeled timing or calibration effects. `F410` latches ordinary control words with bit 31 clear. Writing `0x80000000` starts an independent 4,719-tick busy interval. Reads during this interval report bit 31 set, then return zero. Writes while busy and other words with bit 31 set fault. The duration is a functional assumption.
- `MCH_RICM` at `0x1000F430` starts serial transactions with bit 31 set and reports that bit as busy. `MCH_DRD` at `0x1000F440` supplies the low 16 data bits for writes and receives serial read results. The previous register contents remain visible until the operation completes. Writes to either serial port while busy fault.

The [two-device RDRAM chain](core/memory/rdram.omg) models serial pin initialization, SETR, CLRR, SETF and register transactions. A broadcast INIT write can turn off both serial repeaters. Assigning a new serial ID to the first visible device at ID 31 and enabling its repeater exposes the next device. With both assigned, an INIT read at ID 31 returns zero. Repeated reads of the data port never advance enumeration. Configuration registers 0x23 and 0x24 identify the selected profile. The independently writable DEVID and a subset of timing and test registers retain their programmed fields. Undefined reads, invalid fields, ambiguous responses and unsupported commands fault.

CCA and CCB (`0x43`, `0x44`) retain seven current bits and one asymmetry bit each. Both clear on SETR or serial initialization. TEST34 and TEST78 (`0x22`, `0x4E`) are opaque 16-bit latches that clear on serial initialization and survive SETR. The [register sources](PROVENANCE.md#rdram-and-reset-profile) describe the limits of this approximation.

Power-state exit timing registers retain their values per device. NAPX (`0x45`) accepts two nonzero five-bit phases in serial clocks with DQS set in bit 10. PDNXA (`0x46`) accepts 1–31 units of 64 serial clocks. PDNXB (`0x47`) accepts 1–7 units of 256 serial clocks. Bits outside those fields fault. A broadcast updates only the devices reachable at the start of the transaction. Reads require one selected device and a programmed value. These settings do not yet control a sleep or wake transition.

TPARM (`0x48`) accepts tCAS and tCLS of two cycles each and a delay of three to five cycles. SKIP (`0x4B`) accepts zero for automatic mode. Reading SKIP faults because the model has no physical autoskip measurement. These settings do not change EE memory access latency.

The functional model budgets one microsecond per serial clock. A 16-clock control operation takes 4,719 logical EE ticks and a 64-clock register operation takes 18,875, rounded up. SETR needs another 16-clock gap before CLRR. These are deterministic timing assumptions. The model does not simulate physical calibration or gate RAM access on firmware setup.

[Controller tests](tests/mch_tests.omg) verify device numbering, delayed data publication, register bounds, reset spacing, tick wraparound and replay through an in-flight operation. Earlier ROM0 checks with Silicon `47c7fdd` observed both accepted F500 values. Five of six images reached an unmapped byte read at `0xBF803204`, and one stopped on an unsupported instruction. These runs did not reach the serial registers.

With Silicon `6b766ef`, a ten-million-instruction reset probe and an instrumented copy confirmed the next serial writes at `0xB000F430`. SCPH-50009 stopped after 5,683,652 instructions on TEST78 (`0x804E0060`, data 4). SCPH-10000 stopped after 4,706,317 instructions on current control A (`0x80430060`, data `0x40`). Both writes stopped the earlier model.

With Silicon `caa1140` and the current and test registers above, all 20 local ROM0 images passed those earlier writes in two identical cold-start sweeps. At ten million instructions, 17 had stopped at an unmapped read of `0xBC0003F0`. SCPH-10000, SCPH-30000 and SCPH-30003 reached the budget. An instrumented local build with a thirty-million limit reached the same unsupported opcode `0xBF470000` at `0xBFC008E0` on those three images after 24,189,044 to 25,337,405 instructions. This covers early initialization only. The stock probe retains its ten-million limit.

## Direct ELF entry

The `nostalgia_console_ps2` package resolves the game executable named in a PS2 disc configuration and maps a validated executable into caller-owned Emotion Engine RAM. The caller supplies both files. No filesystem access or system clock is required.

## Integration sequence

1. Read `SYSTEM.CNF` from the root of the optical filesystem. Pass its bytes to [`parse_boot2`](boot/system_cnf.omg).
2. On `BootStatus::Found`, look up the first `length` bytes of `path` relative to the disc root. Resolve ISO names ignoring version suffixes. For example, `BOOT2 = cdrom0:\BIN\SLUS_123.45;2` produces `BIN/SLUS_123.45`. Missing and malformed directives return distinct statuses and an empty path.
3. Pass executable bytes to [`inspect_elf`](boot/elf.omg) for metadata only, or `load_elf(file, ram)` for installation. Both return an `ElfImage`. The loader checks all segments against the actual RAM slice before writing any bytes. The slice starts at physical address zero and normally spans `RAM_BYTES` (32 MiB).
4. On `ElfStatus::Ready`, `entry` is the original virtual PC and `segments` counts nonempty loadable segments. Only initialized image bytes and the zero-filled tails of these segments change. Errors leave RAM untouched. Empty `PT_LOAD` placeholders with both lengths zero may have incongruent file and virtual offsets. Their file offset and alignment field are still checked. They never establish an entry point or affect the segment count.

## Running a program

For execution, use [`boot_elf`](console.omg) in step 3. The caller owns the console and RAM. Start with zeroed RAM for a repeatable cold boot. Pass the same RAM to each call.

Both board boot paths also accept read-write, non-executable `PT_LOAD` reservations with no file bytes wholly inside the EE scratchpad (`0x70000000` through `0x70003FFF`). Each nonempty reservation counts as a segment. On successful boot the new console supplies zeroed scratchpad storage. An invalid segment leaves the old console and RAM intact. The RAM-only inspection and loading functions still reject these reservations. File-backed scratchpad data and execution from scratchpad remain unsupported by the loader.

```omega
mutable ps2: |console|::Ps2Console;
let image: |elf|::ElfImage = |console|::boot_elf(@mutable ps2, file, ram);
match image.status == |elf|::ElfStatus::Ready {
    true -> {
        let result: |console|::RunReport = |console|::run(@mutable ps2, ram, 10000u64);
        let v0: u64 = |console|::register(@ps2, 2u32);
    },
    false -> {}
};
```

A successful load resets the CPU, counters and 16 KiB scratchpad. A rejected image preserves the previous state. Direct entry starts with zeroed registers and selects supervisor access for kernel entry points. There is no firmware setup of stack, arguments or system services.

- `Unloaded` means no image has been installed.
- `Budget` means the next call can continue at `pc`. Delay slot state survives a pause. A zero budget returns the current report without stepping.
- `Unsupported`, `Exception` and `AccessFault` stop at the failed instruction and latch until the next successful load. Inspect `pc`, `in_slot`, `opcode`, `address`, `epc`, `cause` and `fault`. The address refers to the data access when applicable. A failed fetch has no opcode and reports zero.
- `retired` and `ticks` accumulate since boot. One attempted instruction consumes one logical tick plus bus waits. The RAM bus currently adds zero waits. `clock()` exposes the nominal EE frequency. The current execution model does not predict real hardware timing.

### Unaligned doubleword stores

The board opts into Silicon's masked stores for SWL, SWR, [SDL](https://docs.alexrp.com/mips/ee_insns.pdf#page=99) and [SDR](https://docs.alexrp.com/mips/ee_insns.pdf#page=101). The [EE memory map](core/memory/memory_map.omg) checks access privileges and requires the aligned span to be fully backed in EE RAM, VU memory or scratchpad. Word stores require four bytes and doubleword stores require eight. The IOP bridge does not support masked transfers. It writes only enabled bytes. Handler copies into installation pages mark those same bytes as covered. ROM and MMIO reject the transfer without device reads or writes.

Each instruction commits independently. A fault on the second instruction leaves the first store in place. The report retains the effective address before alignment. The usual RAM and scratchpad snapshots include partially completed copies.

## Optional startup services

After direct ELF entry, `run` reports a syscall exception. Use `run_with_kernel(console, ram, budget)` from the start to enable [direct-entry services](core/kernel/kernel.omg). Both entry points preserve a latched stop. Each accepted syscall consumes one attempt and one tick plus bus waits. Guest handler instructions have their own ordinary costs. The report counts retired CPU instructions in `retired` and completed calls separately in `services`. `last_service` records the last completed selector or zero if none.

Direct-entry services handle only plain `syscall` instructions outside delay slots. The selector is the low 32 bits of `v1`. Return values go into `v0`.

- `0x3C SetupThread` records the supplied global pointer, root function and stack. An automatic stack (`a1 = -1`) ends 4 KiB below the top of 32 MiB RAM. An explicit stack ends at `a1 + a2`. The return value leaves 0x2A0 bytes for context at the top. Guest code moves that value into `sp`. With no launch arguments, the service writes zero to `argc` and `argv[0]` at `a3`. A successful setup resets the heap state.
- `0x3D SetupHeap` records the end pointer for the initial thread. A size of -1 selects the stack base. Fixed sizes select `a0 + a1` even if the nominal stack and heap ranges overlap. This call has no allocator or memory clearing side effects.
- `0x3E EndOfHeap` returns the previously established limit.

Thread and heap setup require low RAM addresses, 16-byte stack alignment and a nonzero word-aligned argument buffer outside the reserved context. All memory bounds are checked before mutation. Invalid startup requests, calls in the wrong order, calls in delay slots and unimplemented services return the original exception.

### Thread descriptors

After `SetupThread`, the [thread table](core/kernel/threads.omg) has one running application at priority 0 and ID 1. Slot 0 is reserved for idle. Each successful ELF load resets all slots. Repeating `SetupThread` updates the running descriptor and retains dormant children.

| Service | Direct-entry behavior |
| --- | --- |
| `0x20 CreateThread` | Read a 36-byte `ee_thread_t` from `a0`. Copy entry, stack, size, global pointer and initial priority into the lowest free slot from 2 through 255. Return the ID and leave the thread dormant. |
| `0x21 DeleteThread` | Release only a dormant child named in `a0`. Return its ID. |
| `±0x2F GetThreadId` | Return the running ID. |
| `0x30` or `±0x31 ReferThreadStatus` | Resolve `a0 = 0` to the caller. Return 1 for running, 2 for ready, 4 for waiting, 16 for dormant and 0 for a vacant slot. A null `a1` requests the status value alone. |

Entry points must be word aligned. Stacks are 16-byte aligned in both base and size with room for a 0x2A0-byte context. Both ranges must lie in backed user RAM. Priorities span 0 through 127, including priority 0 used by kernel library code. Invalid contents, invalid IDs and table exhaustion return −1. An inaccessible descriptor or status buffer leaves the call stopped at the original syscall without partial output.

For live IDs, nonzero `a1` must address a word-aligned 48-byte `ee_thread_status_t`. The model updates status, stack, size, both priorities, wait type and wakeup count. Threads waiting on a semaphore report wait type 2 and its ID at offset 0x28. Other words retain their previous values. [Thread tests](tests/thread_tests.omg) check the byte layout, failed writes, slot reuse and split execution through a guest program.

### Cooperative scheduling

The [scheduler](core/kernel/scheduler.omg) supports positive user-mode calls after thread setup. The [ready queue](core/kernel/ready_queue.omg) contains the running thread and its runnable peers. Smaller priority numbers run first. Equal priorities retain FIFO order. An interrupt-form signal can leave a higher-priority thread at the head until the next rescheduling call.

- `0x22 StartThread` starts dormant child `a0` with argument `a1`. The caller receives the child ID when it runs again. A higher-priority child takes over immediately. A peer waits behind the caller.
- `0x29 ChangeThreadPriority` moves a runnable thread to the tail of priority `a1` and returns its old priority. ID zero selects the caller.
- `0x2B RotateThreadReadyQueue` moves the first thread at priority `a0` to the back of that priority and returns the priority.
- `0x23 ExitThread` resets the caller to dormant. `0x24 ExitDeleteThread` clears its slot. Both require a runnable successor. The model has no idle thread.

A new child receives a [guest frame](core/kernel/thread_context.omg) at stack top minus `0x2A0`. Its initial SP and FP equal top minus `0x20`. GP comes from the descriptor and RA from the root supplied to `SetupThread`. A yielding thread saves its register frame at SP minus `0x2A0` and resumes after the syscall. CP0, the shared heap, memory and hardware clocks remain global. Switches add no time beyond the ordinary service charge.

The model checks guest backing, alignment, physical alias overlap between live stacks, entry and resume addresses, and the incoming SP before committing a switch. Seeded sessions exclude the reserved first MiB. Repeating `SetupThread` requires the main thread with no ready or waiting peers. Privileged scheduling remains unsupported. [Scheduler tests](tests/scheduler_tests.omg) cover guest return through the root, mid-delay-slot replay, ready order, stack images, restart, cleanup and atomic rejection.

### Semaphores

After `SetupThread`, the [shared semaphore table](core/kernel/semaphores.omg) supports creation, deletion, signaling, waits, polling and status queries. The table has 256 slots and assigns the lowest free ID from 1 through 256. Reinitializing the thread preserves the table. A successful ELF boot clears it.

- `0x40 CreateSema` takes a 24-byte `ee_sema_t` pointer in `a0`. It requires a positive signed maximum and a nonnegative initial count at most that maximum.
- `0x41 DeleteSema` cancels all waits on the semaphore with −1, releases its ID and reschedules when waiters were present.
- `0x42 SignalSema` hands the token to the oldest waiter on that semaphore and reschedules. Without waiters it increments the count, even past the nominal maximum, up to the signed 32-bit limit.
- `0x44 WaitSema` and `0x45 PollSema` consume one available token. An empty poll returns −1. An empty wait saves the caller and selects the highest-priority runnable peer. If no peer exists the syscall remains stopped.
- `0x47 ReferSemaStatus` writes count, maximum, waiter count and option into the structure at `a1`. It leaves the initial count and attribute fields untouched.
- Interrupt selectors `-0x43`, `-0x46`, `-0x48` and `-0x49` perform the corresponding signal, poll, status and delete operations. Positive `0x49` remains reserved.

Operations on existing semaphores take the ID in `a0`. Successful calls return the ID except that `iSignalSema` returns −2 when it releases a waiter. Interrupt forms defer switching. Invalid IDs, invalid counts and table exhaustion return −1. Descriptor pointers must be word-aligned and fully backed by accessible RAM. Invalid pointers leave the syscall unhandled without partial output.

The [wait queue](core/kernel/semaphore_wait.omg) records blocked thread IDs in arrival order. A queued wait counts as a completed service only when signaled or cancelled. Its result is written to the saved guest frame. The releasing syscall is reported as `last_service`. [Guest tests](tests/wait_tests.omg) cover split execution, FIFO selection with different priorities, direct handoff, saved return values and cancellation after failed frame validation.

### OSD settings

After thread setup, `0x4B GetOsdConfigParam` writes a little-endian four-byte settings word at `a0`. `0x4A SetOsdConfigParam` reads the same format and retains all bits for this session. Both calls leave `v0` untouched and require a nonzero, word-aligned pointer to accessible RAM outside any seeded kernel region.

Each successful ELF boot starts with `console.state.osd_word = 0x00012010`. This selects OSD version 1, English in both language fields, 4:3, RGB, digital audio enabled, UTC and zero PS1 driver flags. Set the field after ELF boot and before the first `run_with_kernel` to reproduce a different profile. The profile is independent of host settings and firmware region. No NVRAM persistence, early Japanese kernel variations, extended ConfigParam2 calls or changes to display output are modeled.

### Guest syscall registration

[FlushCache](https://ps2dev.github.io/ps2sdk/syscallnr_8h_source.html) (`0x64`) accepts operations 0 and 2 after thread setup. Instruction fetch and data access share coherent RAM, so the call leaves the memory and return register unchanged. Other modes still stop.

On successful SetupThread, the direct-entry profile sets only [Status.CU0](https://studylib.net/doc/28989088/ee-insns) to permit application CP0 transfers. This is a startup profile choice based on guest use of MFC0 after registration. It preserves the guest's privilege, exception and interrupt bits. Kernel aliases remain inaccessible to user-mode loads. Reset, raw ELF boot and rejected setup leave the bit alone.

`0x74 SetSyscall` takes a slot in `a0` and a guest handler address in `a1`. The opt-in runner records or replaces that slot after thread setup and leaves `v0` untouched. Each console owns its table. A successful ELF boot clears it.

Direct entry accepts slots 1 through 255 and word-aligned targets with a complete instruction in accessible, backed EE RAM above the reserved first MiB. Null targets, unsupported indices, inaccessible kernel aliases and incomplete targets leave the syscall exception and previous registration intact.

A positive registered selector takes priority over any built-in service. The [direct-entry trampoline](core/kernel/handler.omg) rechecks the target against current permissions and the RAM slice. It saves the caller's next PC, privilege, `sp` and `ra`, then runs the registered guest instructions in supervisor mode with the argument registers unchanged. This applies equally to slots such as `0x83` and `0x5A`. Their results come from the installed code.

The synthetic stack occupies physical RAM `0x000F8000..0x000FBFFF`. Its initial `sp` is `0x800FBFC0`. Handler reads and writes in the remaining first MiB require backed kernel data or the guest installation pages described below.

`boot_elf_seeded` optionally accepts the [KERNEL module](https://www.psdevwiki.com/ps2/Bios) extracted by the [ROMDIR reader](boot/romdir.omg) from a caller's ROM0. An empty slice selects ordinary direct entry. A nonempty module must have a multiple of eight bytes and end before the stack. The load floor for mapped EE RAM is the exclusive end of the callback stack at physical `0x000FC000`. The 16 KiB above that stack and below 1 MiB is available for ELF payloads. Scheduler allocations and callbacks retain their 1 MiB lower bound. The board checks both images before modifying RAM. The module is copied to physical address zero. Registered handlers gain data access to the supplied bytes. Save `kernel_bytes`, the syscall table offset and RAM with the console. A fresh boot clears the mapping.

Following [PS2SDK's table lookup](https://ps2dev.github.io/ps2sdk/getkernel_8c_source.html), the board checks the vector at `0x800002F0` for a matching LUI and LW and verifies space for 256 slots in the module. SetSyscall mirrors accepted overrides into the RAM table when recognized. The direct-entry dispatcher checks registered handlers first. SetGsCrt, both GS interrupt mask calls, the two SIF register calls and Deci2Call can fall back to reading a slot from the supplied image. An unrecognized vector leaves the RAM table untouched. The application reports direct-entry stops separately from ROM reset.

[TLB initialization](https://ps2dev.github.io/ps2sdk/tlbfunc_8c_source.html) uses the guest's copy handler at selector `0x5A` and registers the newly installed lookup routine at `0x80075000` as selector `0x5B`. [Alarm initialization](https://ps2dev.github.io/ps2sdk/alarm_8c_source.html) installs guest code at physical `0x76000` and EENULL data at `0x82000`. The board permits scalar stores from a handler into one 4 KiB page at each destination. The [installation map](core/kernel/installed.omg) tracks written bytes independently of RAM. Reads require coverage of the whole transfer. Only complete words written on the TLB and alarm pages can be registered and fetched as handler instructions. EENULL remains data only. Tracking installation does not emulate the TLB itself. These pages are available even without a kernel seed. The guest supplies the code and all arguments. Quadword transfers to unseeded installation pages remain unsupported. A fresh ELF boot clears the map. Save it with the board for replay.

SetSyscall also accepts `0x12C` to record the INTC 12 interrupt vector, mirroring the value when the seeded table has room. This slot is never dispatched as a syscall. Calling the vector on an interrupt remains unimplemented.

### EE interrupts

The [interrupt controller](core/interrupts/intc.omg) models the fifteen [EE interrupt sources](https://psi-rockin.github.io/ps2tek/#eeintc). Aligned 32-bit accesses use `0x1000F000` for STAT and `0x1000F010` for MASK, or their supervisor aliases. A one in STAT acknowledges that source. A one in MASK toggles the corresponding enable. [Vertical blanking](#gs-status-and-interrupts) feeds bits 2 and 3. Timer 0 through timer 3 feed bits 9 through 12. Status latches independently of the mask. Clearing a timer's mode flag and acknowledging STAT are separate operations. The counters and remembered edges survive budget boundaries.

After thread setup, the [direct-entry queues](core/interrupts/interrupts.omg) support [AddIntcHandler and RemoveIntcHandler](https://ps2dev.github.io/ps2sdk/kernel_8h_source.html) (`0x10`, `0x11`). A shared pool of 32 entries assigns the lowest available positive ID. This capacity and ID policy are local choices. Zero inserts at the front, minus one appends, and another ID inserts before that handler on the same cause. The model records the callback, argument, flag and global pointer. It accepts only aligned entries in backed user RAM above the reserved MiB. Failure returns minus one. Removal returns zero on success.

Enable and disable use [selectors](https://ps2dev.github.io/ps2sdk/syscallnr_8h_source.html) `0x14` and `0x15`, plus interrupt forms `-0x1A` and `-0x1B`. They change the same mask visible through MMIO and return one only on a change. Unsupported mask indices preserve the syscall exception. The [controller tests](tests/intc_tests.omg) cover the edge latch, MMIO, handler ordering, removal and mask changes. The EE timers and GS sync requests drive the controller. Pending status does not yet drive COP0, enter an exception or execute queued callbacks.

### DMA channel programming

The [EE User's Manual v6, sections 5.7–5.9](https://studylib.net/doc/25813272/emotion-engine-user-s-manual) defines the [channel register sets](core/dma/channels.omg). The physical ports and the two privileged aliases accept aligned 32-bit data accesses. VIF0/1, GIF, both IPU directions, SIF2 and both scratchpad channels retain idle CHCR, MADR and QWC. TADR exists on channels 0, 1, 2, 4, 6 and 9. Only 0–2 have ASR0/1. Only 8 and 9 have a 14-bit SADR and force MADR bit 31 clear. Addresses discard the low four bits. The SIF driver owns channels 5 and 6. Channel 2 accepts normal and source-chain GIF starts. Setting STR for any other channel faults before changing its state.

The SCPH-30000 reset loop writes zero to offsets including 0x80 on VIF0 and 0x30 on fromIPU. As a compatibility choice the board accepts zero clears of absent TADR, ASR and SADR slots within these ten channel blocks. They have no backing storage. Reads, nonzero writes and unrelated holes still fault. Compare the broader [PCSX2 register handling](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/Dmac.cpp#L424-L438) and its [fallback write](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/HwWrite.cpp#L249).

`D_PCR` at 0x1000E020 gates grants by channel when PCE is set. `dmac.condition` exposes CPCOND[0] when every selected channel has its CIS bit set. CPU BC0 instructions are outside this implementation. `D_ENABLEW` bit 16 suspends or resumes grants without consuming queued packets. `D_SQWC`, `D_RBSR`, `D_RBOR` and `D_STADR` at 0x1000E030–60 retain their documented fields. Interleave, MFIFO and stall transfers, DMA tag priority changes and active channel rewrites remain unsupported except for the idle SIF0 stop described below. [Channel tests](tests/channel_tests.omg) check reserved positions, masks, ordered SIF transfers, hold, acknowledgement, reset and split replay.

### DMAC interrupt status

The [DMA interrupt controller](core/dma/dmac.omg) accepts aligned 32-bit accesses to `D_STAT` at `0x1000E010` and the supervisor aliases `0x9000E010` and `0xB000E010`. Each ELF boot or EE reset starts with zero status and enables. Save `console.dma` with the machine when pausing. Reading does not consume an event.

Bits 0–9 record channel ends, bit 13 a stall, bit 14 an empty MFIFO and bit 15 a DMA bus error. Writing one clears a flag. Ones in bits 16–25, 29 and 30 toggle the corresponding enables. Reserved bits read zero and ignore writes. The two operations can share one write.

`channel_end`, `stall` and `mfifo_empty` accept explicit device events. A channel bus error sets both its channel flag and bit 15. `pending` reports the INT1 level independently of INTC. A latched enabled source or a bus error asserts the line. CPU bus faults never generate DMA events. [Tests](tests/dmac_tests.omg) inject events and execute guest loads and stores across split budgets. SIF transfers signal channels 5 and 6. The [reset runner](#ee-reset) connects INT1 to Silicon. [Paired SIF0 tests](tests/sif0_tests.omg) exercise completion, guest acknowledgment, branch restart and replay.

### Direct-entry DMAC handlers

After SetupThread, `AddDmacHandler` (0x12) and `RemoveDmacHandler` (0x13) use a separate 32-entry queue pool. Registration checks user RAM and ordering as for INTC. Removal returns the remaining number for the cause. Invalid registrations or removals return minus one. Channels 0–9, stall (13) and empty (14) share the exact enables exposed by D_STAT. `_EnableDmac` and `_DisableDmac` (0x16 and 0x17, interrupt forms −0x1C and −0x1D) return one on change and zero otherwise. Invalid mask requests preserve the syscall exception. None of these calls clear a pending event.

Runners with kernel services enabled deliver [guest DMA callbacks](core/interrupts/delivery.omg). Delivery requires a user-mode thread, Status.IE, EIE and IM1 set, EXL and ERL clear, and a masked-in pending cause. The runner waits through delay slots and existing kernel frames. It defers on BUSERR, competing enabled INTC requests and a missing handler for the highest numbered pending cause. It acknowledges only the selected flag before the first callback. A new event on that channel remains latched. Direct entry leaves the guest's interrupt enables alone.

The local callback profile suspends the thread's registers, uses the same reserved stack as a syscall handler, sets EXL and supplies the cause in a0, saved argument in a1 and saved gp. Return through the local marker `0x800F7FE0` takes effect after a successful delay instruction. A negative signed 32-bit v0 ends the chain early. The thread resumes with its original Status and registers. CPU-wide clock and TLB changes and guest RAM survive. Save `console.state.dma_frame` alongside the device and kernel state. Actual callback instructions consume the normal budget. Entry and exit add no firmware cycle cost.

Interrupt-form DMAC mask operations, idle SIF0 rearm and iSignalSema without a waiter can run inside the callback. Unsupported or overridden services stop at the syscall. Raw execution of an active callback returns KernelRequired. INTC callbacks, nested interrupts, scheduling on interrupt return, the extended third argument of AddDmacHandler2 and BIOS exception vector execution are outside this profile. [DMA handler tests](tests/dma_handler_tests.omg) cover a real SIF0 transfer from a synthetic producer, chain cancellation, split execution, status gates and precise faults.

### SIF messages and flags

The [mailbox](core/sif/mailbox.omg) is shared by both processors. It maps the four word registers in the [EE and IOP memory maps](https://psi-rockin.github.io/ps2tek/) at the physical addresses below and their KSEG0 and KSEG1 aliases.

| Word | EE | IOP | Sender |
| --- | --- | --- | --- |
| MSCOM | 0x1000F200 | 0x1D000000 | EE |
| SMCOM | 0x1000F210 | 0x1D000010 | IOP |
| MSFLAG | 0x1000F220 | 0x1D000020 | EE |
| SMFLAG | 0x1000F230 | 0x1D000030 | IOP |

Both processors can read all four words. Each sender replaces its message and sets bits by writing ones to its flag word. The receiver acknowledges bits by writing ones to that same word. A receiver write to the message is ignored in this model. Other widths and instruction fetches fault. See [IOP startup](https://github.com/ps2dev/ps2sdk/blob/master/iop/system/sifman/src/sifman.c), [EE flag writes](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/HwWrite.cpp) and [IOP flag writes](https://github.com/PSI-Rockin/DobieStation/blob/master/src/core/emulator.cpp). Reset and ELF entry clear all four words. Preserve `sif.mailbox` with the console.

[Paired tests](tests/mailbox_tests.omg) execute guest instructions on both CPUs. On coincident ticks an IOP read sees the EE write and an EE read sees the value before the IOP write. The transactions have no transport delay. An idle IOP never advances a handshake.

[SIF_CTRL](PROVENANCE.md#sif-control) uses a restricted compatibility profile. Aligned EE word writes at `0x1000F240` retain bit 8 and pulse IOP IRQ1 when bit 18 is set. A later write without bit 18 leaves pending I_STAT intact until the IOP acknowledges it. EE reads, PS1 reset and other control bits fault. IOP word reads at `0x1D000040` return the shared latch OR `0xF0000002`. An IOP write of `0x20`, `0x40` or `0x80` toggles the corresponding channel bit. The first and last also set bits 15–12 to 2. Other IOP writes fault. The latch starts clear. These operations leave the mailbox flags, DMA channels and transfer queues untouched.

[SIF_BD6](https://psi-rockin.github.io/ps2tek/#sifregisters) at EE `0x1000F260` and IOP `0x1D000060` has uncertain hardware semantics. The deterministic compatibility profile follows PCSX2's asymmetric access model. The [EE latch starts at the IOP physical address](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/Hw.cpp#L32-L34), [reads back](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/HwRead.cpp#L143-L147) and [accepts replacement words](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/HwWrite.cpp#L180-L185). The [IOP view reads zero](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/IopMem.cpp#L221-L226) and [an IOP word write clears the EE latch](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/IopMem.cpp#L421-L423). This models only aligned word data transactions.

[PS2SDK SIFMAN](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/system/sifman/src/sifman.c#L73-L85) recognizes both the self-address and values confined to the low twelve bits. Reading BD6 leaves all four message and flag words untouched. The guest must still [wait for MSFLAG bit 16](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/system/sifman/src/sifman.c#L113-L140). A synthetic pair verifies delayed acknowledgement and repeats the run with the EE publication omitted. In that case the IOP remains in its poll loop.

In paired runs with matching NVM images, SCPH-39001 and SCPH-70012 reached the ten-million-instruction EE budget. Both had DPCR2 at `0x0777FF77`, channels 9 and 10 idle and all four mailbox words clear. At twenty million EE instructions across two slices, SCPH-39001 still showed these values. The probes establish SIF setup only. They do not demonstrate completed firmware synchronization or a boot.

### IOP SIF0 send

The paired [IOP DMA scheduler](core/iop/iop.omg) arbitrates ready channels once per IOP cycle. [Channel 9](core/iop/sif0.omg) sends from IOP RAM through the incoming FIFO to EE channel 5. The supported CHCR is `0x01000701` with BCR block size `0x20`. DMACEN, DPCR2 channel 9, SIF_CTRL `0x20` and space for a quadword gate requests. A stalled sender leaves its counters and the FIFO unchanged. Another ready channel or the CPU can use that cycle. An active OTC burst keeps the bus.

- A tag grant reads the IOP source address, IRQ and END bits and the word count at TADR. It pushes the 16 bytes starting at TADR + 8 and advances TADR by 16. The low half is the EE destination tag. The following IOP header occupies the high half. The EE discards that high half in chain mode.
- Each payload grant reads one little-endian word, advances MADR by four and decrements TBCR. The sender assembles four lanes in order. The last partial quadword keeps untouched lanes from the preceding quadword, starting with the forwarded tag. For six words this yields words 1–4, then 5, 6, 3, 4. Preserve the lane contents and cursor together with the DMA channels, queues and guest RAM across calls.
- A nonterminal descriptor continues at the next tag. END clears CHCR start only after the final quadword enters the FIFO, or with the tag for an empty transfer. DICR2 bit 18 enables transfer completion and bit 9 independently enables IRQ tags. Either can set bit 26. The EE runs its own channel 5 logic and can complete later.
- A tag needs 24 readable bytes. Both the tag fetch and the entire source span must fit the supplied IOP RAM and the 2 MiB physical range. A failure raises DICR bit 15 and clears start. Unaligned addresses, reserved tag bits, counts above `0xFFFFF` and IRQ without END stop as `DmaUnsupported` before the tag is queued. Unsupported start modes and live channel rewrites fault. The one-cycle grant cost and full-quadword space rule are scheduling choices.

[Sender tests](tests/sif0_tests.omg) exercise guest stores from both processors, independent completion times, chain continuation, partial payloads, wraparound, priority, split execution, restore during a transfer, register faults and address bounds.

### IOP SIF1 receive

The paired runner feeds [channel 10](core/iop/sif1.omg) from the EE's SIF1 output. The supported setup is CHCR `0x41000300` with block size `0x20`. The guest can arm it before any data arrives. DMACEN, DPCR2 channel 10 and the SIF_CTRL `0x40` selection gate progress. Without a complete tag or the next payload half, the IOP can continue executing. An active OTC burst keeps the bus. Otherwise the DMA priority encoder arbitrates between ready channels.

- A grant accepts a complete four-word destination tag. The first word holds the aligned 24-bit IOP destination and end flags. The second gives the word count. The remaining two words are discarded. A count must be a multiple of four through `0xFFFFC`. An unaligned tag, reserved bits or IRQ without END leaves the tag queued, sets `io_processor.dma.sif1_rejected` and stops with `DmaUnsupported`.
- One payload grant writes one little-endian word, advances MADR by four and decrements TBCR. TBCR parity identifies the next word within a FIFO half. Both words must reach RAM to release that half. Tags and payload grants each cost one IOP cycle in place of an instruction. This is a deterministic scheduling model. No cache or exact bus timing is modeled.
- The driver checks the whole destination span against the supplied IOP RAM and 2 MiB limit before consuming a tag. A bus error clears start and raises DICR bit 15 without completing the channel. A nonterminal tag waits for another tag. END clears start only on completion of the final word or an empty packet. A tag with IRQ and END can set DICR2 bit 27 through bit 10 even with bit 19 clear. Normal transfer completion uses bit 19.
- Writing zero to CHCR can disarm a listener between packets. Active destination, count and control changes during payload are rejected. Preserve the entire DMA state, IOP RAM and queued halves across calls.

[Receiver tests](tests/sif1_tests.omg) run both processors with hand-encoded stores, compare split and uninterrupted runs, restore halfway through a FIFO half and check wraparound, sender backpressure, priority, interrupts, starvation, invalid modes and short memory.

### Normal GIF DMA

The [channel 2 driver](core/dma/gif_dma.omg) follows the [EE User's Manual v6, sections 5.2, 5.4 and 5.9](https://studylib.net/doc/25813272/emotion-engine-user-s-manual). At `0x1000A000`, setting D2_CHCR.STR with a nonzero D2_QWC starts a normal transfer to PATH3. The direction is fixed. D2_MADR selects aligned physical EE RAM or, with bit 31 set, the 16 KiB scratchpad. A scratchpad transfer that crosses the end of the bank faults at startup. Active register rewrites, zero-length normal starts and interleave starts remain unsupported.

The EE issues at most one DMA grant after a successful instruction on an even tick. DMAE, D_ENABLEW and D_PCR gate channel 2 alongside the SIF channels. GIF gets the first grant when ready. At each 128-byte source boundary, a ready SIF channel gets one competing beat before the next GIF slice. A full FIFO also allows SIF to proceed. This deterministic schedule models the eight-quadword slice boundaries. It omits EE bus stalls, exact hardware arbitration and cycle stealing. Save `dma.gif_yield` with the rest of the DMA, GIF, drawing and memory state for replay.

- Each accepted FIFO word advances MADR by 16 and decrements QWC. A zero remaining count clears STR and latches D_STAT.CIS2 independently of GS execution and packet boundaries.
- A full FIFO holds the source cursor until capacity returns. A rejected PATH3 command stops with `GifDmaUnsupported` before committing that quadword. The trigger instruction has already retired. Inspect D2_MADR and D2_QWC for the pending source. A masked or paused packet may already be buffered when DMA ends. Unsupported queued data still faults on release.
- A source outside installed RAM or the supplied memory slice clears STR and raises BEIS and CIS2. The offending word does not reach PATH3.

[Guest tests](tests/gif_dma_tests.omg) cover side effects, split execution, FIFO backpressure, unsupported commands, scratchpad bounds, bus errors and competition with SIF. A seeded Amagami direct entry accepted 12 of 15 quadwords including 11 GS writes before stopping at XYZ2 with STR set. Final Fantasy X transferred 17 quadwords, committed 16 GS writes and raised CIS2 before starting a source chain (D2_CHCR `0x105`). Both used the SCPH-39001 KERNEL. These earlier runs used the graphics-detached profile. See [flat sprites](#flat-sprites-and-local-memory) for the supported drawing path.

### GIF source chains

The [tag decoder](core/dma/gif_chain.omg) implements channel 2 source-chain transfers starting at D2_TADR with D2_QWC zero. The [EE User's Manual v6, sections 5.2.3, 5.4 and 5.6](https://studylib.net/doc/25813272/emotion-engine-user-s-manual) defines tag control, completion and stack behavior. A tag consumes one grant. Only the payload enters PATH3. A chain may join one GIF packet across several DMA tags or send multiple packets in one tag. A full FIFO holds the next transfer, including a tag read in this conservative schedule.

| Tag | Payload | Next tag |
| --- | --- | --- |
| CNT | Inline | After payload |
| NEXT | Inline | ADDR |
| REF, REFS | ADDR | After tag |
| REFE | ADDR | End after payload |
| CALL | Inline | Push the address after the payload, then branch to ADDR |
| RET | Inline | Pop the saved address or end after payload if empty |
| END | Inline | End after payload |

MADR advances for each accepted payload. TADR follows MADR during CNT. END and empty RET retain the original tag address. The [PCSX2 source-chain implementation](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/Hw.cpp#L178-L268) also provides a reference for cursor behavior and clearing popped ASR entries. A third CALL terminates without transferring its data and retains TADR and the two saved addresses.

Tag bits 31–16 replace CHCR.TAG. IRQ with TIE set ends the channel after the tagged payload, retaining the next tag pointer. An empty terminal tag completes on the tag grant. Save `dma.gif_chain_end` across budgets. The latch distinguishes an empty RET from a valid pop that leaves the stack empty. Cyclic lists consume grants and stay bounded by the EE execution budget.

D_CTRL stall control is disabled, so REFS follows REF. Tag forwarding, an initial nonzero QWC and scratchpad wrap are unsupported. Unsupported kicks fault before setting STR. A tag requesting priority changes or a payload that would wrap the scratchpad stops before altering the channel. For a `GifDmaUnsupported` stop, QWC zero selects TADR as the rejected tag address. Otherwise MADR addresses the rejected payload. A RAM bus error stops the channel with BEIS and CIS2.

[Chain tests](tests/gif_chain_tests.omg) exercise all eight tags, replay, scratchpad reads, interrupt timing, stack faults, FIFO backpressure, bus errors and a bounded NEXT loop. Final Fantasy X with the SCPH-39001 KERNEL started a chain at `0x01F00000` after its successful normal transfer. The END tag specified ten words. Six reached PATH3 before XYZF2 stopped execution at EE PC `0x002D6480`, with MADR `0x01F00070`, QWC 4 and STR set. CIS2 was already set by the previous normal transfer.

### SIF DMA

The [SIF driver](core/sif/sif.omg) links EE channels 5 and 6 to bounded queues. The paired IOP feeds the SIF0 queue through channel 9 and consumes the SIF1 queue through channel 10. Cold reset clears `D_CTRL.DMAE`. Direct ELF entry starts with DMAE set, matching the enabled state normally needed by application DMA. This is a profile choice. The board does not run a firmware initialization sequence to derive it. `D_CTRL` at `0x1000E000` accepts DMAE and RCYC encodings 0–5. RCYC has no effect while cycle stealing is disabled. With DMAE clear, channels retain their state and receive no grants.

The [channel registers](core/sif/registers.omg) accept aligned word accesses at `0x1000C000` (SIF0) and `0x1000C400` (SIF1), plus the usual supervisor aliases. CHCR, MADR and QWC are at offsets 0, 0x10 and 0x20. Only SIF1 exposes TADR at 0x30. Addresses are quadword aligned. Unsupported widths, zero-length normal starts, interleave and address-stack modes fault before mutation.

A SIF0 receiver waiting for a tag accepts a stop by clearing CHCR.STR. It requires an idle IOP sender, an empty incoming FIFO, QWC zero and no rejected transfer. The write preserves the other CHCR fields, MADR and all interrupt flags. Rearm the channel before receiving more data. Other writes to an active channel fault.

The [EE User's Manual v6 §5.7 and Dn_CHCR](https://studylib.net/doc/25813272/emotion-engine-user-s-manual) cautions against clearing STR during a transfer without suspending the DMAC first. Two uncached reads allow the hold to settle on hardware. Here the hold takes effect at an instruction boundary. The idle case is a functional assumption supported by the SCPH-70012 [sceSifStopDma](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/ee/kernel/include/kernel.h#L450-L458) path writing zero to CHCR with no hold or transfer in progress. [PCSX2](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/Dmac.cpp#L203-L233) also preserves all fields except STR on an active write. The [SIF tests](tests/sif_tests.omg) cover both held and unheld stops, rearm, IRQ behavior and replay. Cancellation of a transfer in flight remains unsupported, even under hold.

- SIF0 receives complete 128-bit units from the IOP. Normal mode writes payloads directly. A destination chain consumes each tag, then its payload. CNTS, CNT and END use the tag address. Stall control is disabled. The upper 64 tag bits never enter RAM.
- SIF1 reads EE RAM. Source chains handle REFE, CNT, NEXT, REF and END. TTE forwards the upper 64 tag bits before any payload. CNT advances TADR along with its inline payload.
- Payloads update MADR and QWC one quadword at a time. A terminal tag or an enabled tag IRQ takes effect after the packet, including an empty packet. Completion clears STR and sets the channel flag in D_STAT. An out-of-range RAM transfer sets BUSERR and that channel flag without moving the rejected quadword. Scratchpad DMA, priority changes and unsupported tag IDs stop with `DmaUnsupported`. Inspect `console.sif.reject`. No transfer completion is synthesized on rejection.

The [queue](core/sif/fifo.omg) holds 64 doublewords in each direction. With the IOP detached, supply complete SIF0 wire units through `push(@mutable console.sif.incoming, quad)` or use `push_half` in low-then-high order. Read SIF1 in order with `take_half(@mutable console.sif.outgoing, @mutable value)`. A false return leaves the queue unchanged. An incomplete incoming unit or insufficient output space keeps the channel busy. Save both queues, cursors and channels with the console. Repeat any external input or drain at the same tick for replay.

The timing model permits one tag or payload beat on an even EE tick after a successful CPU step or accepted service. Within a SIF grant, ready SIF0 takes precedence. This bounds chain execution, including loops. Queue capacity and arbitration are model choices. Direct entry leaves the IOP idle. The paired reset runner clocks the IOP separately. The paired IOP consumes SIF1 data only when armed by the guest. Neither mode supplies host-generated replies, SIF RPC or exact bus timing.

In the optional kernel, `sceSifSetDChain` (0x78) and its interrupt form (-0x78) clear QWC and write 0x184 to CHCR on an idle SIF0. The calls leave v0 unchanged. Starting while busy preserves the syscall exception. [SIF tests](tests/sif_tests.omg) use synthetic packets, EE guest code and deterministic split budgets.

### Kernel queries

After thread setup [GetMemorySize](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/syscallnr.h#L163) (`0x7F`) returns the retail 32 MiB EE capacity in bytes, as used by [PS2SDK](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/src/tlbfunc.c#L63). A shorter test buffer still faults on unbacked accesses. This service makes no memory accessible and does not enable development hardware modes.

With a recognized kernel table [Deci2Call](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/src/deci2.c) (`0x7C`) enters the supplied guest routine with the original request and argument pointer. It shares the SIF routines' execution bounds, suspended frame, stack and return path described below. An explicit SetSyscall override takes precedence. An absent table or invalid entry retains the syscall exception. No debugger or host transport is attached.

Direct entry bypasses the firmware's serial initialization. With a recognized table the board starts the EE serial port with an empty queue, LCR `0x20`, FCR zero and BGR `0x1D`, matching a local SCPH-39001 paired reset. At an EE limit of 2,210,000, 17 of 20 local ROMs showed this configuration and three used BGR `0x1E`. The single direct-entry profile does not detect the revision. Byte stores still use the clocked FIFO. Cold reset and images without a recognized table retain the original unconfigured port.

### Disconnected DECI2

For direct entry only, set `state.deci2.offline` after loading an ELF with a KERNEL. The [disconnected profile](core/kernel/deci2.omg) only replaces a valid table entry shared by `0x7C` and both unused slots 0 and 3 in [PS2SDK syscall numbers](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/syscallnr.h). This is a diagnostic heuristic for an uninitialized dispatch table, observed with a local SCPH-39001 KERNEL. A distinct target still executes, installed handlers retain priority and the table itself stays intact. Fresh boots clear the option and registration. Preserve the full console and RAM for replay.

The [PS2SDK request layout](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/src/deci2.c#L18-L57) and [error numbers](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/deci2.h#L16-L42) define the guest interface. The local capacity, descriptor 1 and zero on successful close are profile choices. One socket has [emulator precedent](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/R5900OpcodeImpl.cpp#L174-L206).

- Open registers the protocol, context, callback and user area. A duplicate protocol returns `-3`. Another protocol with no slot available returns `-4`.
- Close releases the matching socket. Request-send returns `-10` (no route). Both return `-2` for an unknown socket. Poll is void and has no pending events. No packet, callback, serial output, IOP activity or ready flag is produced.
- The argument words and callback must be aligned and backed by user EE RAM at or above physical 1 MiB. Context and user area are opaque. Unsupported requests, including kputs and extended operations, and unsupported argument layouts retain the syscall exception.

With the same SCPH-39001 KERNEL and a 10,000,000-step budget, Final Fantasy X (USA) stayed in the shared routine after 37 completed services by default. With the option enabled, two runs opened protocol `0x0210`, requested a send and progressed to `sceSifGetReg` at PC `0x80006CD8`. Amagami made no local DECI2 calls and kept its original stop at `0x80005F14`. Both titles remained in SIF routines with the IOP idle. The GS coverage counts stayed at the prior one and three screen clears respectively. This establishes progress through a startup service only.

### GS and SIF routines in a supplied kernel

After thread setup, the optional kernel runner can execute [GsGetIMR and GsPutIMR](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/syscallnr.h#L133-L136) (positive selectors `0x70` and `0x71`) and [sceSifSetReg and sceSifGetReg](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/syscallnr.h#L155-L158) (positive selectors `0x79` and `0x7A`). With a recognized table and no override, the runner reads the current entry from RAM and enters the guest routine on the reserved stack. The entry must point to a complete aligned KSEG0 word at a nonzero offset inside the module. Every instruction fetch in this frame must stay within the supplied KSEG0 image. Nested calls are refused.

[SetGsCrt](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/syscallnr.h#L9) uses positive selector `0x02` with [interlace, video mode and field/frame arguments](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/kernel.h#L326) in `a0`–`a2`. It uses the same checked guest entry as GsPutIMR. The caller's KERNEL code chooses register values. Writes take effect at the EE instruction that issues them, including stores in a return delay slot. A rejected access preserves the suspended frame and any earlier accepted writes. Without a valid routine the syscall remains unsupported.

In seeded direct entry with a local SCPH-39001 KERNEL, Final Fantasy X requested [field mode](https://github.com/ps2dev/ps2sdk/blob/master/ee/graph/include/graph.h#L54-L58) and left SMODE2 at 1. Amagami and Final Fantasy XII requested frame mode and left it at 3. All three used the NTSC line clock. The first two issued GIF DMA starts and the third reached an unsupported EE instruction. These observations establish register programming only.

The raw module has no memory-size field. With a recognized table, boot zeroes the gap from its end to the first patch page at physical `0x75000`, if any. The seeded GS, SIF and DECI2 routines gain access to this gap as kernel data. This boundary is a direct-entry assumption. The guest code interprets [register IDs](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/sifdma.h#L26-L42) and accesses RAM or hardware through the EE bus. SMFLAG at `0xB000F230` reads the shared mailbox. Direct entry can spend the entire budget polling a zero flag because the IOP is idle. No IOP-ready bit or reply is synthesized.

[Seed tests](tests/seed_tests.omg) execute synthetic routines with guest-defined results, split a call across its return delay slot and check the data and instruction boundaries. Preserve `state.frame.seeded` with the suspended caller.

### Guest handler return

A branch to the synthetic return address `0x800F7FF0` completes the call only after its delay instruction retires. The trampoline restores the saved caller state, leaves the guest's other register changes including `v0` intact, and resumes at the instruction following the syscall. No synthetic instruction retires. Faults and budget stops preserve the pending frame in `state.frame`. Save it with the rest of the console and RAM for replay. Resuming a paused handler with raw `run` returns `KernelRequired` without latching or advancing. Continue with `run_with_kernel`.

Nested calls, negative registered selectors and invalid targets stop with the original syscall exception. If a registered selector was refused, `blocked_handler` holds the target. The raw runner never processes registrations. Guest handlers cannot reschedule. The trampoline does not construct a BIOS exception frame. Only the positive selectors in the [seeded allowlist](core/kernel/handler.omg) can use the supplied firmware table.

## Graphics Interface and PATH3

The [GIF control block](core/graphics/gif.omg) accepts aligned 32-bit data accesses through physical, KSEG0 and KSEG1 addresses. Save `ps2.gif` with the console. The register directions, bit positions and initial status follow the [EE User's Manual v6.0, section 7.6, pp. 161–165](https://studylib.net/doc/25813272/emotion-engine-user-s-manual), [gsKit](https://github.com/ps2dev/gsKit/blob/19e43bcfb40a1ab76feab170385334122e0fe648/ee/gs/include/gsInit.h#L471-L502) and [PS2tek](https://psi-rockin.github.io/ps2tek/#gifio).

| Address | Access | Behavior |
| --- | --- | --- |
| `0x10003000` GIF_CTRL | Write | Bit 0 resets GIF. Bit 3 pauses transfer, and clearing it resumes. |
| `0x10003010` GIF_MODE | Write | Bit 0 masks PATH3 and bit 2 selects intermittent mode. A write replaces both settings. |
| `0x10003020` GIF_STAT | Read | Bits 0–3 report M3R, M3P, IMT and PSE. Bit 6 reports queued PATH3 data. Bits 9–11 report OPH and APATH. Bits 24–28 count buffered quadwords. |
| `0x10006000` GIF FIFO | Write | One aligned 128-bit SQ or SQC2 transaction. |

The [EE bus](core/memory/memory_map.omg) accepts the FIFO at the physical address and its two supervisor aliases. A rejected write leaves both the decoder and GS unchanged. GIF reset drops any buffered data and current packet, preserving both VIFs, GS state and line timing. A simultaneous reset and pause restores the initial state, following PCSX2's [control dispatch](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/HwWrite.cpp#L82-L106) and [register reset](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/Gif_Unit.h#L523-L552).

This is a synchronous single-path model. An open packet owns PATH3 through EOP, including gaps between CPU writes. A mask requested mid-packet starts holding data at EOP. Pause takes effect immediately. A paused or masked path buffers up to [16 quadwords](https://psi-rockin.github.io/ps2tek/#gifpath3masking). A full queue faults a CPU store and holds a DMA grant. A release drains queued data in order, staging the changes until the entire eligible prefix succeeds. An unsupported queued operation faults the release and leaves the queue intact. Timing within a transfer, other paths, debug registers and GIF interrupts remain open.

The [decoder](core/graphics/gif/path3.omg) follows the [EE User's Manual, sections 7.2–7.4](https://studylib.net/doc/25813272/emotion-engine-user-s-manual). It tracks NLOOP, NREG, descriptor position, EOP and packed Q across calls. PACKED supports PRE, PRIM, RGBA, STQ, UV, TEX0, CLAMP, FOG, A+D and NOP. REGLIST consumes the lower then upper doubleword, treats A+D as NOP, ignores PRE and drops the last half on an odd count. A zero-loop tag outputs no registers. Either unsupported half rejects the entire quadword.

Checkpoint `ps2.display.drawing` with `ps2.gif`. The [GS setup registers](core/graphics/gif/drawing.omg) retain raw words at their [GS indices](https://psi-rockin.github.io/ps2tek/#gsregisterlist), merge TEX2 into TEX0 and select primitive attributes via PRMODECONT. TEXFLUSH has no cached data to invalidate. [TRXDIR](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/GS/GSState.cpp#L2131-L2153) can arm a host upload by capturing the buffer, coordinates and extent or deactivate it. Palette loads, local copies, readback, HWREG, IMAGE and GS events remain unsupported. Without attached GS memory all vertex kicks remain unsupported.

### Flat sprites and local memory

Use `run_with_graphics(console, ram, vram, budget, enabled)` for direct entry with GS drawing. `enabled` selects the same kernel services as `run_with_kernel`. Pass 4 MiB of caller-owned, native-layout GS memory. The console never zeroes or owns this buffer. A page-aligned prefix in whole 8 KiB units is also accepted for focused tests. An unbacked drawing destination rejects the second vertex before any pixel writes. Preserve the same bytes and size across slices and save them alongside the console, including the GIF queue and `display.drawing.raster`. A missing or resized attachment returns `VramRequired` without advancing execution. CSR RESET abandons pending vertices and raster work but preserves the attachment and the contents of VRAM.

[Sprite assembly](core/graphics/gif/sprite.omg) accepts untextured flat PRIM 6 through A+D or REGLIST XYZ2/XYZF2, for either drawing context. PRIM restarts the vertex pair. The second kick supplies RGBAQ and Z. XYOFFSET is applied at each kick, rounding bounds up to integer pixel centers and clipping against inclusive SCISSOR. Top and left edges are inclusive. Color and depth use the display's 64×32 page layout, with Z block numbers XOR 24. PSMCT32/24 honor FBMSK and PSMZ32/24 honor ZMSK. Both 24-bit formats preserve the high byte. See the [GS User's Manual, §§3.2.7–3.2.9 and 8.3.1 and the TEST register](https://www.scribd.com/document/784545197/GS-Users-Manual).

The supported source alpha test is disabled or ALWAYS. Depth must be ALWAYS, with one compatibility case for startup clears. The manual warns against ZTE=0. With ZMSK=1 only, this implementation skips depth comparison and depth writes as in [PCSX2's software renderer](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/GS/Renderers/SW/GSRendererSW.cpp#L894-L945). That case is a deterministic emulator choice. Direct PACKED XYZ, destination alpha testing, forced alpha, blending, fog, antialiasing, scan masking, textures, context changes between vertices, page wrap, and overlapping color and writable depth page ranges are unsupported.

The functional scheduler processes up to 16 covered pixels after each successful even EE tick, before DMA arbitration. This is a work bound, without a cycle-accuracy claim. A pending draw holds GIF DMA at its next word and permits SIF service. CPU writes may use the existing 16-word FIFO. Eligible queued data resumes in order when the draw completes. DMA completion signifies delivery to GIF, independent of pixel completion. [Tests](tests/sprite_tests.omg) compare fixed byte offsets, depth and mask preservation, complete VRAM under split execution, refused and retried draws, and transfers competing for the bus. Sprite coverage alone does not establish visible gameplay.

[Control tests](tests/gif_tests.omg) and [PATH3 programs](tests/path3_tests.omg) cover aliases, permissions, replay, packet boundaries, queue capacity, atomic failures and reset isolation. With matching local NVM, SCPH-39001 issued the first FIFO store after 32,956,654 retired EE instructions. The decoder consumed one tag and 44 A+D register writes. The last armed a host upload with a zero extent. The next stop on this revision was a byte read from `0xBF80146E` at `0x8000C074` after 33,047,200 instructions.

## GS timing setup

The [GS display registers](core/graphics/gs.omg) accept aligned 64-bit stores to physical `0x12000000–0x120000A0` at 16-byte intervals and the corresponding supervisor aliases. Checkpoint `ps2.display`, `ps2.timers` and `ps2.state.interrupts` together.

- SMODE1 selects NTSC (CMOD 2, 18,740 EE ticks per line) or PAL (CMOD 3, 18,872 ticks). Other CMOD values and bits above 36 fault. SINT high holds the line clock. Changing the period, suspending or resuming starts a fresh line after accounting for edges through the write tick. Repeated writes at the same rate preserve phase.
- SMODE2 bit 0 selects interlace. The remaining SMODE2 bits, SRFSH, SYNCH1, SYNCH2, SYNCV and SMODE1.PRST retain their programmed values. The model uses nominal timing without deriving custom modes or simulating PLL lock.

### GS status and interrupts

The [status controller](core/graphics/gs_status.omg) shares the EE timer clock. CSR at `0x12001000` permits 32-bit and 64-bit reads and writes. IMR at `0x12001010` is write-only at the same widths. Both also accept KSEG0 and KSEG1 addresses in privileged mode. The [GS User's Manual, pp. 145–146, 154 and 157](https://www.scribd.com/document/784545197/GS-Users-Manual) describes the register fields. The fixed [PCSX2 identity profile](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/GS.h#L122-L137) uses ID `0x55` and revision `0x1B` for all machines. No external NFIELD signal is connected. The GS host FIFO reads empty because decoded writes commit synchronously, including submission to the bounded raster job. Queued PATH3 words remain upstream in GIF.

HSINT latches on a completed line. VSINT latches after one full nominal field from mode start, then once per field. This phase convention omits the exact vertical porch and sync pulse positions. [Nominal half-line counts](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/Counters.h#L77-L88) are 525 NTSC and 625 PAL in interlace, 526 and 628 otherwise. FIELD begins clear, [toggles in interlace and sets on progressive sync](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/Counters.cpp#L506-L522). Changing the field period restarts vertical phase. Suspended synchronization generates no events.

Vertical blanking drives two independent [EE INTC status bits](https://psi-rockin.github.io/ps2tek/#eeintc). Bit 2 latches at the start and bit 3 at the end, including while masked. Acknowledge each with a write of one. GS IMR and CSR acknowledgement do not affect these latches. Firmware can poll them even with CPU interrupts disabled. The firmware runner still leaves INT0 exception entry disconnected.

The [field clock](core/graphics/gs_status.omg) uses the [PCSX2 blanking approximation](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/Counters.cpp#L192-L205) relative to the existing VSINT phase. NTSC blanking starts 3.5 lines before interlaced VSINT or 4 lines before progressive VSINT and ends 19 lines after it. PAL uses 3 or 4.5 lines before and 21.5 after. A newly configured period begins outside blanking, so the first end follows the first start. Reset and clock suspension preserve previously requested events. [Guest and timing tests](tests/csr_tests.omg) exercise polling, acknowledgement, all four profiles, wraparound and replay across the start edge.

CSR bits 0–4 are [write-one-to-clear](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/GS.cpp#L30-L84). Only HSINT and VSINT have producers. IMR bits 8–12 mask the respective requests and bits 13–14 must be one. The bus accepts either value of bit 15 so GsPutIMR can store `0xFF00`. As in [PCSX2](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/GS.cpp#L77-L84), only the five mask bits affect interrupt selection. A newly latched unmasked event or unmasking a pending event requests [INTC bit 0](https://psi-rockin.github.io/ps2tek/#eeintc). Acknowledging INTC leaves CSR unchanged. RESET clears GS state, masks all five events and stops timing after accounting for edges through the write tick. Outstanding INTC requests and EE timer counts survive. FLUSH has no pending host FIFO writes to discard and leaves GIF and the raster job alone. Unsupported lanes and reserved writes fault.

[CSR tests](tests/csr_tests.omg) cover edge timing, replay, tick wrap, masking, reset and invalid accesses. In paired reset probes with matching NVM, SCPH-30000 and SCPH-30004R advanced from the same CSR load at `0x80007514` to a write at `0xB0008080` after 37,770,180 and 38,297,558 EE instructions respectively.

### GS display read circuits

The [scanout sampler](core/graphics/scanout.omg) uses PMODE, both DISPFB and DISPLAY pairs and BGCOLOR at `0x120000E0`. The EE programs the same fields as the [PS2SDK privileged register definitions](https://github.com/ps2dev/ps2sdk/blob/master/common/include/gs_privileged.h). Reserved bits must be zero. CSR reset clears the mixer with the timing registers.

Use `sample(@console.display.mixer, local_memory, x, y)` for one progressive raster position. Supply a GS local memory snapshot in native layout, separate from EE RAM. The caller owns this buffer and saves it alongside the display. Coordinates are in output clocks and lines. DX and DY set the origin. A width of DW+1 and height of DH+1 delimit each rectangle. A pixel is repeated MAGH+1 times horizontally and MAGV+1 times vertically. DBX and DBY select the initial source position.

PSMCT32 and PSMCT24 share the [64 by 32 page layout](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/GS/GSTables.cpp). The base is measured in 8 KiB pages and the pitch in 64-pixel units. Page addresses wrap within 4 MiB. A missing sampled word, zero stride or unsupported active format returns an invalid pixel. This also applies to an unsupported CRT mode or a request for pixel alpha from a 24-bit first circuit.

The RGB result uses red in bits 0–7. Circuit one blends over circuit two or the background. The fixed coefficient uses all eight ALP bits. The pixel coefficient doubles stored alpha and saturates at 255, following the [reference compositor](https://github.com/PCSX2/pcsx2/blob/master/bin/resources/shaders/vulkan/merge.glsl). Color components round to nearest after division by 255. This rounding is a model choice. AMOD is retained for output alpha and has no effect on RGB. Interlaced field scheduling, feedback writes, image transfer and primitives beyond flat sprites remain open. The sampler is independent of the line clock.

[Display tests](tests/gs_tests.omg) check shared HBlank phase, clock changes, suspension, wraparound, reset, fault and retry, and guest loads on either side of a line boundary across split budgets. With Silicon `861052b` and a one-million-step budget, the reset probe reached an unmapped halfword write at `0xBF801472` for 17 of 20 local ROM0 images. The other three stopped on `SWC1` (`0xE7AC00B8`). These are firmware execution boundaries. The synthetic tests establish the HBlank clock behavior independently of those traces.

## EE hardware timers

[Four independent counters](core/devices/timers.omg) are available in both runners. The [timer registers](core/devices/timer_io.omg) accept aligned 32-bit data accesses at `0x10000000 + 0x800 * n` and the corresponding supervisor aliases. COUNT, MODE and COMP are at offsets 0, 0x10 and 0x20. HOLD at 0x30 exists only for channels 0 and 1. Each successful direct boot starts with disabled, zeroed counters and COMP set to 0xFFFF. It does not synthesize firmware setup of timer 3.

The model uses the runner's logical ticks as EE cycles. BUSCLK, BUSCLK/16 and BUSCLK/256 thus advance a counter every 2, 32 or 512 ticks. Dividers share the absolute clock phase. Each MMIO access samples the timer at the bus transaction tick. Returning from a run also synchronizes counters to the reported tick, including when a fault ends the run. Splitting an instruction budget does not reset the phase.

- COUNT wraps at 16 bits. Zero-return mode clears it on equality with COMP. Writing a compare value at or below the current count waits for wrap.
- Compare and overflow flags latch when the corresponding interrupt enable is set. Writing a one clears that flag. The per-channel edge counts advance only on a fresh latch. The controller latches these edges on INTC accesses and at each execution boundary.
- `capture_sbus` latches both HOLD registers at a supplied SBUS event. There is no autonomous SBUS source yet.
- Selecting HBlank before a supported GS mode is programmed, video gating, register holes and unsupported widths stop on the original MMIO instruction. Inspect `ps2.timers.reject` and `ps2.timers.rejected_mode` for details. Failed writes leave the addressed register unchanged.

## Vector memory on the EE bus

The [EE User’s Manual v6, sections 2.2.2 and 6.2](https://studylib.net/doc/25813272/emotion-engine-user-s-manual) describes four banks visible to the EE. The [address decoder](core/memory/address.omg) maps the physical window and its privileged KSEG0 and KSEG1 aliases to a single 40 KiB store in `console.vu_ram`. Preserve this array across run budgets. Successful ELF boot and EE reset clear it deterministically.

| Physical address | Bank | Backing offset | Capacity |
| --- | --- | --- | --- |
| `0x11000000` | MicroMem0 | 0 | 4 KiB mirrored four times |
| `0x11004000` | VU Mem0 | 4096 | 4 KiB mirrored four times |
| `0x11008000` | MicroMem1 | 8192 | 16 KiB |
| `0x1100C000` | VU Mem1 | 24576 | 16 KiB |

The [EE bus](core/memory/memory_map.omg) supports ordinary little-endian data transfers, masked stores and preflighted quadwords. EE instruction fetches fault. Both VUs are stopped in this profile. The board rejects access during processing on the corresponding VIF. For VU1 it also rejects access with an active or queued GIF packet. These conservative stops do not implement arbitration or wait timing. [Tests](tests/vu_memory_tests.omg) cover aliasing, separate banks, full-width lane order, split execution, reset and rejected transfers. There is no vector microprogram execution, VIF packet upload or VU-local instruction access to these banks yet.

## Vector interface control

The [VIF register block](core/graphics/vif.omg) holds separate interface state in `console.vector`. The EE can read STAT, ERR, MARK and command results at the register blocks starting at `0x10003800` and `0x10003C00`, including their KSEG aliases. Word writes select VIF1 FIFO direction, mask errors, set MARK and acknowledge MRK, or use write-only FBRST for break, stop, cancel and reset. See [PS2tek VIF registers](https://psi-rockin.github.io/ps2tek/#vifioregisters) and the [EE User's Manual, chapters 2 and 6](https://studylib.net/doc/25813272/emotion-engine-user-s-manual).

The [FIFO decoder](core/graphics/vif_fifo.omg) accepts aligned SQ and SQC2 stores at `0x10004000` (VIF0) and `0x10005000` (VIF1), plus privileged KSEG aliases. It processes each quadword as four little-endian words in address order.

- Each command updates CODE. NOP has no further effect. STCYCL, ITOP, STMOD and MARK update their respective latches. MARK raises STAT.MRK. ITOP writes ITOPS. Without a microprogram launch or MPG/UNPACK transfer, ITOP, TOP and NUM remain zero.
- STMASK consumes one data word. STROW and STCOL consume four. VPS reports a wait for data across stores. The decoder saves the remaining count and keeps CODE on the command during the payload.
- VIF1 also accepts BASE, OFFSET and MSKPATH3. OFFSET clears DBF and copies BASE to TOPS. MSKPATH3 bit 15 controls GIF_STAT.M3P independently of GIF_MODE.M3R. Both masks apply at the next packet boundary. PATH3 drains only when both masks and pause are clear.

The profile consumes each supported store synchronously. Unsupported commands or a failed GIF drain leave the entire store uncommitted, including any GS changes. Earlier stores remain visible. Reverse transfers, stalled writes, interrupt requests, STMOD mode 3, microprograms, UNPACK, DIRECT, flushes and DMA transfers remain unsupported. STOP takes effect at a command boundary. During a partial payload, direction changes fault and break or stop requests require a simultaneous FBRST reset.

Combined FBRST writes follow the order in [PCSX2 Vif.cpp](https://github.com/PCSX2/pcsx2/blob/f6ed5cb1964a361da08754f734114db96d1c8327/pcsx2/Vif.cpp#L132-L219). Local reset abandons partial commands, clears status, errors and CODE, and retains programmed data latches. VIF1 reset releases its PATH3 mask. A rejected release leaves the interface and GIF intact.

[Control tests](tests/vif_tests.omg) and [FIFO tests](tests/vif_fifo_tests.omg) exercise split guest execution, aliases, register readback, cross-store data, rollback, independent masks and reset. With matching local NVM and Silicon `5a0b56e`, SCPH-30000 passed its VIF1 setup at 41,226,196 retired EE instructions and stopped on a word store to `0x1000F510` at `0x8000DA40` after 44,605,379 instructions.

## Scope

- The parser accepts the first line-leading `BOOT2` assignment with a case-insensitive key and `cdrom0:` or `cdrom:` device. It supports printable ASCII paths without whitespace or quotes up to 255 bytes, normalizes separators to `/`, and rejects dot components and empty internal components. It ignores PS1 `BOOT` directives.
- The loader supports static little-endian ELF32 MIPS executables with up to 128 program headers. It uses virtual addresses, checks alignment and extent, and rejects unmapped addresses and dynamic linking. The strict inspection and RAM-only APIs reject overlapping initialized bytes. It coalesces entirely zero-filled ranges at the same physical base. Two successive read-write, non-executable loads in low RAM may share a zero-fill tail when their initialized destinations are adjacent, their file ranges are ordered and disjoint, and the second load fully covers the first tail. The loader omits the redundant clear. Each segment passes independent validation and counts toward the reported total. The PC must be word-aligned with an entire instruction in an executable file-backed segment.
- Console boot also supports LOADFILE-style transfers for initialized RW or RWX segments in direct RAM with 16-byte-aligned file offsets and destinations. These copies need no page-offset match. The alignment field must still be zero or a power of two. Distinct sources may overlay the same destination if the entry instruction is unambiguous. The board validates every range first, clears zero-fill tails and copies in increasing file-offset order. Later transfers replace earlier bytes. These rules model the final RAM contents, omitting SIF traffic and transfer timing.
- The [EE bus](core/memory/memory_map.omg) shares the loader's [RAM map](core/memory/address.omg) and handles aligned little-endian byte, halfword, word and doubleword transfers. It checks the entire backing range before writes. User access to kernel aliases faults. The scratchpad is a separate window at `0x70000000`.
- The CPU uses the R5900 interpreter in the sibling Silicon repository. In addition to scalar transfers, `LQ` and `SQ` round the effective address down to a 16-byte boundary and transfer both register lanes. The board checks the entire 16-byte span in RAM, VU memory, scratchpad or read-only ROM before transfer. A ROM store faults on its first lane. Full kernel services, full address translation and cache simulation, drawing, scanout and audio remain unimplemented. These tests demonstrate bounded execution of synthetic programs. They establish no game compatibility.

## Verification

From the repository root run

```sh
omega build --offline --compare-tests --build-dir build/ps2/tests consoles/ps2/build.omg
```

[Boot tests](tests/boot_tests.omg) construct synthetic configuration files and a two-segment ELF in memory. They compare exact instruction and data bytes, BSS, entry PC, untouched sentinel bytes and rejection statuses. [Console tests](tests/console_tests.omg) run hand-encoded programs and check registers, memory, branch delay slots, split budgets, precise faults and restart behavior. [Startup tests](tests/kernel_tests.omg) check memory sentinels, automatic and explicit bounds, exception preservation and split execution against replay. [Handler tests](tests/handler_tests.omg) check split and uninterrupted execution, stack and register restoration, guest copying, loops, overrides, blocked calls, missing firmware and a fault in the return delay slot. [Semaphore tests](tests/semaphore_tests.omg) check slot reuse, status bytes, signed results, count balancing, invalid pointers and blocking waits. [Timer tests](tests/timer_tests.omg) cover divider phase across rollover, event flags, SBUS capture, rejected accesses and split execution through a branch delay slot. No game or firmware images are needed.
