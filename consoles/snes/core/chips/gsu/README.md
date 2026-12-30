# Super FX cartridge

[driver.omg](driver.omg) selects the cartridge, powers the processor and advances its clock. [host.omg](host.omg) maps the S-CPU ports, LoROM and linear ROM windows, Game Pak RAM and the replacement interrupt vectors visible while the GSU owns ROM. The reusable [Silicon processor](../../../../../../Silicon/processors/gsu/README.md) owns the instruction pipeline, cache and pixel operations. No file access or title selection occurs in that processor.

## Board assumptions

The current decoder accepts mode $20 with types $13, $14, $15 and $1A. When the extended header has maker code $33 and expansion exponent 5 through 7, the board supplies 32, 64 or 128 KiB. The RAM array is shared with the host. A copier header is outside the ROM address space.

A legacy type $13 header with a populated checksum and no extension selects the early 32 KiB board. Unstamped images without expansion metadata default to a 64 KiB board. This is a heuristic. The ROM cannot identify all physical board revisions. There is no filename check. The model currently assumes power-of-two ROMs on the GSU side. Separate backup RAM, exact MC1 address decoding and battery persistence remain open.

[crystal.omg](../../clock/crystal.omg) uses the console clock for MC1 and a separate X1 rate for later boards. Both default to the same nominal NTSC frequency of 21,477,272 Hz. PAL changes the console frequency to 21,281,370 Hz. The fractional phase survives checkpoints. The nominal setting is a working assumption. The [Fullsnes clock and pin tables](https://patrickjohnston.org/ASM/ROM%20data/snestek.htm) list approximate board rates and [PCB photographs](https://www.fabiensanglard.net/snes_carts/index.html) show the separate oscillator. The [timing experiment](../../../../../docs/snes/VERIFICATION.md#super-fx-hardware-comparison) varies that rate only in its second run.

## Two independent failure modes

The selected Star Fox 2 prototype has no expansion size. With only 32 KiB, the upper half of Game Pak RAM aliased the lower half. A write cleared a word at $2610 used as a count by the loop at $01:D343. The extended bank fixed initialization.

Later, a cached GETB waited while the console held ROM. On regaining the bus it used the previous byte $1F instead of $14 and jumped into unrelated data. The processor now resolves overdue reads before retrying the instruction, even when the pending event predates the current clock. The [processor tests](../../../../../../Silicon/processors/gsu/tests.omg) reproduce the error with a two-byte ROM. The [board tests](tests.omg) exercise grants, vector reads, RAM mirrors, IRQ acknowledgment and oscillator phase.

## References

- [Nintendo development manual, book II](https://www.backoldgaming.com/data/medias/files/documents/book2.pdf#page=98) and [SNESdev](https://snes.nesdev.org/wiki/GSU) for registers and operation.
- [Hardware speed experiments](https://github.com/MiSTer-devel/SNES_MiSTer/issues/340) for clock modes, transparency and pixel transfer observations.
- [ares processor](https://github.com/ares-emulator/ares/tree/master/ares/component/processor/gsu) and [cartridge](https://github.com/ares-emulator/ares/tree/master/ares/sfc/coprocessor/superfx) for implementation cross-checks.
