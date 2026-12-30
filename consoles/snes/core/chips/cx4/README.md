# Capcom Cx4 cartridge

[**driver.omg**](driver.omg) drives the [Silicon HG51B core](https://github.com/CathedralOS/Silicon/tree/dba6dcd/processors/hg51b). The cartridge supplies the program. A write to $7F4F while halted sets the entry PC and starts fetching instructions. The register value can name any byte-sized PC. There is no game-specific command list.

## Bus and timing

[cartridge.omg](../../cartridge/cartridge.omg) selects mode $20, type $F3 and subtype $10. The [board database](https://github.com/ares-emulator/ares/blob/master/mia/Database/Super%20Famicom%20Boards.bml) describes the HITACHI-LOROM wiring. The high half of banks $00–3F and $80–BF normally reads game ROM. The 12 Mbit board repeats the last 4 Mbits in the unpopulated range. The two tested boards have no save RAM.

| Address in these banks | Function |
| --- | --- |
| $6000–6BFF, $7000–7BFF | 3 KiB shared byte RAM |
| $6C00–6FFF, $7C00–7FFF | Register window |
| $7F40–47 | DMA source, length and destination. The final destination byte starts a transfer when halted. |
| $7F48–4F | Cache selection, program base, locks, bank and entry PC |
| $7F50–5F | Wait settings, IRQ mask, stop, suspend, resume and status |
| $7F60–7F | Replacement vector bytes |
| $7F80–AF, $7FC0–EF | Sixteen 24-bit general registers in little-endian order |

[ports.omg](ports.omg) implements both register windows. Status bit 6 includes execution and bit 7 reports bus activity. While the DSP owns ROM, reads in $00:FFC0–FFFF and its bank $80 mirror expose the registers and vector bytes. Other ROM reads retain the CPU data bus. $7F5E clears the local interrupt flag. Masking interrupts at $7F51 releases the external IRQ line. See the [ares bus model](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/hitachidsp/memory.cpp) and [Mesen Cx4 implementation](https://github.com/SourMesen/Mesen2/blob/master/Core/SNES/Coprocessors/CX4/Cx4.cpp).

[crystal.omg](../../clock/crystal.omg) carries fractional phase for the 20 MHz processor. Synchronization occurs on cartridge access and at console instruction and DMA step boundaries. [bus.omg](bus.omg) tracks cache fills and DMA a byte at a time. On each active clock, the driver services any outstanding data bus request before checking lock, suspension, cache, DMA, halt, delay and instruction dispatch. [state.omg](state.omg) retains the in-flight operations. The [replay digest](../../../lab/cx4.omg) includes mutable memory, stack, register state, program cache, pending transfer addresses and timing.

## Numeric ROM

[constants.omg](constants.omg) builds all 1,024 words at power-on. The [published formulas](https://forums.nesdev.org/viewtopic.php?p=310647) describe reciprocal, square root, sine, arcsine, tangent and cosine. The implementation uses a Q44 sine series, binary search for inverse functions and 22-bit limbs for multiplication. It requires no host math library or additional firmware file.

The [board tests](tests.omg) cover page load completion, ROM contention and vectors, byte transfers, register aliases, suspend, IRQ and lock recovery. [Reproduction notes](../../../../../tests/snes/cx4/README.md) include a byte comparison of the generated table and gameplay tapes. Physical measurements are still needed for simultaneous accesses, zero-wait transfers, unpopulated addresses, power-on RAM, cache replacement and IRQ edges. The current bus model takes at least one processor clock per byte and the console samples IRQ at instruction boundaries.
