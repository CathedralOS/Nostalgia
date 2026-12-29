# PS2 boot media references

Original Omega implementation and synthetic tests for Nostalgia.

- The [ELF file header](https://gabi.xinuos.com/elf/02-eheader.html) and [program loading](https://gabi.xinuos.com/elf/07-pheader.html) specification describe ELF32 layout, segment alignment, initialization and zero filling.
- [PS2tek](https://psi-rockin.github.io/ps2tek/) describes the Emotion Engine virtual and physical memory map.
- [PCSX2 CDVD implementation notes](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/CDVD/CDVD.cpp) record observed BIOS handling of `BOOT2` filename versions. The loader uses this behavior for the boot path only.

The fixed path and header limits, overlap rejection and static executable requirements are restrictions of this implementation.
