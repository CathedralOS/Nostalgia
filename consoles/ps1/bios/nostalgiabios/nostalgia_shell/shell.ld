/*
 * Clean-room NostalgiaBIOS System Shell — Linker script (loaded at 0x80030000)
 * License: MIT (CathedralOS/Nostalgia)
 */
OUTPUT_ARCH(mips)
ENTRY(_start)

SECTIONS {
    . = 0x80030000;
    .text : {
        *(.text.startup)
        *(.text .text.*)
        . = ALIGN(4);
    }
    .rodata : {
        *(.rodata .rodata.* .rdata .rdata.*)
        . = ALIGN(4);
    }
    .data : {
        *(.data .data.* .sdata .sdata.*)
        . = ALIGN(4);
    }
    .bss (NOLOAD) : {
        . = ALIGN(4);
        __bss_start = .;
        *(.sbss .sbss.* .bss .bss.* COMMON)
        . = ALIGN(4);
        __bss_end = .;
    }
    /DISCARD/ : {
        *(.MIPS.abiflags)
        *(.reginfo)
        *(.comment)
        *(.note.*)
        *(.eh_frame)
    }
}
