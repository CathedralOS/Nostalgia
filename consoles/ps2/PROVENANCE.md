# PS2 boot media and board references

Original Omega implementation and synthetic tests for Nostalgia. Instruction execution comes from the sibling Silicon package `silicon_r5900`. The console uses the nominal EE clock from [runtime/machines](../../runtime/machines/clocks.omg).

- The [ELF file header](https://gabi.xinuos.com/elf/02-eheader.html) and [program loading](https://gabi.xinuos.com/elf/07-pheader.html) specification describe ELF32 layout, segment alignment, initialization and zero filling.
- [PS2tek](https://psi-rockin.github.io/ps2tek/) describes the Emotion Engine virtual and physical memory map.
- [PCSX2 CDVD implementation notes](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/CDVD/CDVD.cpp) record observed BIOS handling of `BOOT2` filename versions. The loader uses this behavior for the boot path only.

The fixed path and header limits, overlap rejection and static executable requirements are restrictions of this implementation.

## Direct-entry startup model

[PS2SDK startup code](https://ps2dev.github.io/ps2sdk/ee_2startup_2src_2crt0_8c_source.html) shows the argument registers, the guest move into `sp` and the call to `SetupHeap`. Its [linker defaults](https://github.com/ps2dev/ps2sdk/blob/master/ee/startup/src/linkfile) use -1 for the automatic stack address and heap size. The [EE syscall table](https://www.psdevwiki.com/ps2/EE_Syscalls) identifies selectors 0x3C through 0x3E.

The automatic 4 KiB reserve, fixed and automatic heap end calculations, and empty argument layout follow the behavior documented by [Play! startup services](https://github.com/jpd002/Play-/blob/master/Source/ee/PS2OS.cpp#L2420-L2519). The [Play! thread context definition](https://github.com/jpd002/Play-/blob/master/Source/ee/PS2OS.h#L151-L167) sizes the context at 0x2A0 bytes. These are compatibility assumptions for direct entry. Verification covers synthetic programs and observed progression through startup calls, without a BIOS or hardware timing comparison.
