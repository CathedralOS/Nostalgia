/*
 * Clean-room NostalgiaBIOS System Shell — startup trampoline (0x80030000)
 * License: MIT / CC0 (original code for CathedralOS/Nostalgia)
 */
    .section .text.startup, "ax", @progbits
    .set noreorder
    .global _start
    .type _start, @function

_start:
    /* MIPS O32 ABI requires 16-byte arg home area at 0($sp)..15($sp) */
    addiu $sp, $sp, -32
    sw    $ra, 28($sp)
    sw    $s0, 24($sp)

    /* Clear .bss */
    la    $t0, __bss_start
    la    $t1, __bss_end
    beq   $t0, $t1, 2f
    nop
1:
    sw    $0, 0($t0)
    addiu $t0, $t0, 4
    bne   $t0, $t1, 1b
    nop
2:
    jal   shell_main
    nop

    lw    $ra, 28($sp)
    lw    $s0, 24($sp)
    nop
    jr    $ra
    addiu $sp, $sp, 32
