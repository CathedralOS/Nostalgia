# PS2 boot media and board references

Original Omega implementation and synthetic tests for Nostalgia. Instruction execution comes from the sibling Silicon package `silicon_r5900`. The console uses the nominal EE clock from [runtime/machines](../../runtime/machines/clocks.omg).

- The [ELF file header](https://gabi.xinuos.com/elf/02-eheader.html) and [program loading](https://gabi.xinuos.com/elf/07-pheader.html) specification describe ELF32 layout, segment alignment, initialization and zero filling.
- [PS2tek](https://psi-rockin.github.io/ps2tek/) describes the Emotion Engine virtual and physical memory map, reset vector, RESET extent and ROMDIR format. [PS2tek memory maps](https://israpps.github.io/ps2tek/PS2/memory_maps.html) identify the shared 4 MiB ROM0 window.
- [PCSX2 CDVD implementation notes](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/CDVD/CDVD.cpp) record observed BIOS handling of `BOOT2` filename versions. The loader uses this behavior for the boot path only.

The fixed path and header limits, overlap rejection and static executable requirements are restrictions of this implementation.

## Reset I/O and EE serial

The [PS2SDK IOP register header](https://github.com/ps2dev/ps2sdk/blob/master/common/include/iop_regs.h#L367) specifies a byte at `0xBF803204`. [PCSX2's TOOL configuration](https://github.com/PCSX2/pcsx2/commit/c1d46b1866) identifies the board register. [PS2-native's firmware and PS2Ident analysis](https://github.com/fabegalo/ps2-native/blob/main/docs/M2.1-STATUS.md#L23-L43) distinguishes development hardware from the no-TOOL case and describes the limits of the `0xFF` assumption. We have no direct retail hardware measurement.

[PS2SDK's DEV9 register map](https://github.com/ps2dev/ps2sdk/blob/master/common/include/dev9regs.h#L20-L50) assigns two 16-bit slots at `0xBF801470` and `0xBF801472`, separate from POWER and REV. It gives no bit semantics. [PS2-native's startup observations](https://github.com/fabegalo/ps2-native/blob/main/docs/M2.2-STATUS.md#L19-L24) describe the write sequence, and [its DEV9 notes](https://github.com/fabegalo/ps2-native/blob/main/docs/M2.2-STATUS.md#L68) identify the same uncertainty about effects. Our accepted levels are restricted to the observed pulse, with no emulated peripheral response or inferred power state.

[PS2SDK's serial header](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/sio.h#L26-L76) names the UART ports, status bits and FIFO resets. Its [initialization and character routines](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/src/sio.c#L27-L85) show the framing fields, CPU clock divisor, polling for eight queued bytes and byte stores to TXFIFO. The deterministic queue models the resulting frame duration without a separate shift register, receiver or external cable.

## RDRAM and reset profile

[PS2tek's RDRAM notes](https://israpps.github.io/ps2tek/PS2/EE/RDRAM_Init.html) and [PCSX2 hardware reads](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/HwRead.cpp#L136-L172) document the two-device profile and configuration replies `0x0D0D` and `0x0090`. [PCSX2 hardware reset](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/Hw.cpp#L35-L36) supplies the fixed D_ENABLER value. [Hardware revision reports](https://www.psx-place.com/threads/request-im-collecting-info-about-ps2-consoles-revisions.23276/page-3) describe variation in this value and the two observed F500 writes. The profile does not identify the actual hardware associated with a ROM.

The [Direct RDRAM datasheet, InitDev](https://retrocdn.net/images/6/68/Direct_RDRAM_datasheet.pdf#page=28) describes assignment through repeaters. [Elpida's later serial packet and register tables](https://datasheet.octopart.com/EDR2518ABSE-8C-E-Elpida-datasheet-182244612.pdf#page=34) give the packet lengths and reset sequence. These describe related parts. We use a five-bit ID and the later CLRR encoding. [The PS2-native serial notes](https://github.com/fabegalo/ps2-native/blob/main/docs/M2.3-STATUS.md) and [observed boot sequence](https://github.com/fabegalo/ps2-native/blob/main/docs/M2.5-STATUS.md) cross-check EE field placement, latch accesses and the hypothesis that broadcast SOP 0xE configures the SIO pins. The [Intel controller datasheet](https://dtsheet.com/doc/657107/intel-298020-002) describes this pin setup separately from device reset. The EE opcode mapping, control latches, timing, preservation of programmed fields across SETR, and zero result for a missing INIT/31 target are compatibility assumptions pending hardware verification.

## Direct-entry startup model

[PS2SDK startup code](https://ps2dev.github.io/ps2sdk/ee_2startup_2src_2crt0_8c_source.html) shows the argument registers, the guest move into `sp` and the call to `SetupHeap`. Its [linker defaults](https://github.com/ps2dev/ps2sdk/blob/master/ee/startup/src/linkfile) use -1 for the automatic stack address and heap size. The [EE syscall table](https://www.psdevwiki.com/ps2/EE_Syscalls) identifies selectors 0x3C through 0x3E.

The automatic 4 KiB reserve, fixed and automatic heap end calculations, and empty argument layout follow the behavior documented by [Play! startup services](https://github.com/jpd002/Play-/blob/master/Source/ee/PS2OS.cpp#L2420-L2519). The [Play! thread context definition](https://github.com/jpd002/Play-/blob/master/Source/ee/PS2OS.h#L151-L167) sizes the context at 0x2A0 bytes. These are compatibility assumptions for direct entry. Verification covers synthetic programs and observed progression through startup calls, without a BIOS or hardware timing comparison.

## Single-thread semaphores

The [PS2SDK kernel header](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/kernel.h#L181-L189) defines the descriptor layout and a 256-object limit. The [syscall numbers](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/syscallnr.h#L77-L86) identify interrupt variants, and the [EE syscall table](https://www.psdevwiki.com/ps2/EE_Syscalls) distinguishes reserved positive 0x49 from negative iDeleteSema. The [PS2SDK semaphore documentation](https://akuhak.github.io/ps2sdk-doxy/ee/group__libkernel.html) describes the different outcomes of an empty wait and an empty poll.

Return IDs, error values and the status fields written follow [Play! semaphore services](https://github.com/jpd002/Play-/blob/master/Source/ee/PS2OS.cpp#L2522-L2691). The behavior of signals past `max_count` agrees with [PS2 developer observations](https://www.psx-place.com/threads/newlib-porting-challenges.26821/page-2). First-free allocation, rejection of invalid initial counts, and the signed overflow guard are explicit model choices. Interrupt delivery, thread queues and preemption remain outside this model.

## Guest syscall registration

The [PS2SDK selector table](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/syscallnr.h#L139) assigns 0x74 to SetSyscall and 0x83 to FindAddress. The [PS2SDK kernel header](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/kernel.h#L447) specifies the void result and argument order. [PS2tek](https://israpps.github.io/ps2tek/PS2/BIOS/EE_Syscalls.html) describes replacement semantics and notes that the firmware lacks bounds checks. The [EE memory map](https://israpps.github.io/ps2tek/PS2/memory_maps.html) identifies the kernel reservation.

This direct-entry model restricts registration to nonzero indices below 256 and backed application RAM. [Play!](https://github.com/jpd002/Play-/blob/master/Source/ee/PS2OS.cpp#L2757-L2765) also distinguishes ordinary indices below 256 and [normalizes signed selectors before dispatch](https://github.com/jpd002/Play-/blob/master/Source/ee/PS2OS.cpp#L3026-L3045). The table limits are compatibility choices.

[PS2SDK startup patches](https://ps2dev.github.io/ps2sdk/libosd_8c_source.html) install an ordinary [guest copy function](https://ps2dev.github.io/ps2sdk/setup_8c_source.html) at 0x5A. [PS2tek](https://israpps.github.io/ps2tek/PS2/BIOS/EE_Syscalls.html) distinguishes the kernel stack used for positive selectors from the thread stack used by negative selectors. [Play!'s custom handler](https://github.com/jpd002/Play-/blob/master/Source/ee/PS2OS.cpp#L537-L562) demonstrates a linked call, preservation of the caller's return address and a separate exception return. Our bounded positive-call model uses an explicit continuation. Stack location and size, return marker, completion accounting and memory guards are direct-entry choices. The firmware's exact exception frame and scheduling behavior are unverified.

## GS privileged display setup

[PS2SDK's GS register map](https://github.com/ps2dev/ps2sdk/blob/master/common/include/gs_privileged.h#L11-L44) and [field packing macros](https://github.com/ps2dev/ps2sdk/blob/master/common/include/gs_privileged.h#L102-L132) identify the timing registers. [PCSX2's GS layouts](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/GS/GSRegs.h#L395-L463) supply the 37-bit SMODE1 profile and NTSC/PAL CMOD encodings. The [SMODE1 field notes](https://docs.rs/playstation2/latest/playstation2/gs_privileged/smode1/index.html) identify the PCRTC and PLL controls.

[PS2tek's EE timer timings](https://psi-rockin.github.io/ps2tek/#eetimers) give the nominal BUSCLK cycles per line. [PS2-native's reset observations](https://github.com/fabegalo/ps2-native/blob/main/docs/M2.2-STATUS.md#L13-L27) and [timing profile](https://github.com/fabegalo/ps2-native/blob/main/docs/M2.2-STATUS.md#L50-L66) provide a comparison point for the setup sequence and SINT hold. Phase restart, handling of CSR RESET and the absence of PLL settling delay are assumptions of this model.

## EE timers

[PS2tek, EE timers](https://psi-rockin.github.io/ps2tek/#eetimers) describes the channels, clock sources, bit fields, SBUS capture and edge-triggered interrupts. The [PS2SDK EE registers](https://github.com/ps2dev/ps2sdk/blob/master/common/include/ee_regs.h#L207) use 32-bit accesses. The direct-entry initial compare value follows [PCSX2 counter initialization](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/Counters.cpp#L160-L169). Its [event handling](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/Counters.cpp#L640-L677) and [register writes](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/Counters.cpp#L831-L890) provide comparison points for enable-dependent latches, phase and late targets. The EE-cycle interpretation of the instruction budget is an approximation specific to this runner.
