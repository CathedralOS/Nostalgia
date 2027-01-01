# Standalone firmware adapters

[driver.omg](driver.omg) handles adapter bus access after the console has selected its own work RAM. [layout.omg](layout.omg) identifies the board from the reset sequence and vectors. [Physical address wiring](../../../hardware/adapter.omg) selects volatile workspace and decodes the FC-301 BIOS selector. [Pro Action Replay and X-Terminator 2](../../../hardware/README.md#standalone-adapter-ram) use the same bus entry point.

## Gamars Super Disk FC-301

The 64 KiB V6.0 and 256 KiB V7.13 and V7.16 images have HiROM reset vectors. They write $00:5123 and compare against $00:5923. The [Fullsnes Gamars notes](https://problemkaputt.de/fullsnes.htm) describe the 2 KiB SRAM and its required mirror. The FC-301 is separate from the Gamars Puzzle cartridge.

After copying the program from bank $40 to work RAM, all three firmware versions compare the visible ROM with previously copied bytes while changing the mapping. The selector is inferred from address traces. The data bus carried $FF on all of these writes.

* V6.0 sends a sequence to $3F:5F00–5F03. The last two A0 samples are high for BIOS access. The program compares $00:CB7F onward against the work RAM copy.
* V7 writes $3F:500F, copies a page at $00:8255, and checks it under $500D, $500E and $500F. Only the last selection exposes the same page. The model uses A0 and A1 as the two enables.

### Empty drive

[fdc.omg](fdc.omg) models a subset of a 765-family disk controller. The exact part and signal timing are unknown. The [Intel 82077AA reference](https://mark-ogden.uk/files/intel/publications/290166-007%2082077AA%20CHMOS%20Single-Chip%20Floppy%20Disk%20Controller-May94.pdf) describes command phases, drive polling, status and READ ID in sections 4, 5 and 7.

| Address in bank $3F | Behavior |
| --- | --- |
| $5FC0 | D7 pending interrupt, D5 high for the V6 empty-drive poll |
| $5FC2 | D7 high for the V7 empty-drive poll |
| $5FD2 | Digital output register including reset and motor bits |
| $5FE4 | Main status reports request, direction and busy |
| $5FED | Command, parameters and results |
| $5FFF | Disk changed |

The BIOS issues Sense Interrupt Status after reset and programs Specify. Seek and Recalibrate complete immediately. Without media there are no index pulses or sector marks. After all parameters arrive, Read ID and Read Data remain in execution until reset. V7 can continue polling the pad during Read ID. The levels at $5FC0 and $5FC2 are inferences from the two polling loops. [Tests](tests.omg) exercise controller phases and overlay selection. Replay compares the latch, workspace and controller state.

### Reproduce

From the repository root with the [player](../../../README.md#play) built, use

```sh
bios="$HOME/Games/SNES/Gamars Super Disk FC-301 Copier BIOS.7z"
build/player/omega-program --replay tests/cartridge/fc6.sgc "$bios"
build/player/omega-program --replay tests/cartridge/fc7.sgc "$bios" "Gamars Super Disk FC-301 Copier BIOS V7.16 [!].smc"
```

[Catalog checks](../../../../../tests/snes/catalog/README.md#reviewed-milestones) cover all three images. The [V6 tape](../../../../../tests/snes/cartridge/fc6.sgc) holds L to change language, then A to enter the English menu. Its drive probe can miss short presses. The [V7 tape](../../../../../tests/snes/cartridge/fc7.sgc) presses A and then Down to select the second menu item.

| Revision | Field | No input | Tape |
| --- | ---: | --- | --- |
| 6.0 | 1,350 | `2bf5a449c18b3e60` | `2a45f3d33e49d10a` |
| 7.13 and 7.16 | 590 | `3fa6b2c99af75268` | `9d3f56ac751f821d` |

All six headless runs passed checkpoint replay. V6 reports 16M DRAM and V7 reports 0M. The model has no expansion DRAM. It leaves non-BIOS ROM reads on the data bus, which can affect memory detection. Cartridge pass-through, disk images, transfers, other mapping controls and exact drive timings remain open. These menu results do not establish board equivalence.

## Paged copier firmware

The [Fullsnes notes on Front Fareast and Sane Ting](https://problemkaputt.de/fullsnes.htm) describe 8 KiB BIOS windows at $E000–FFFF. The reset vector lives at offset $1FFC of the first page. [Layout detection](layout.omg) checks the entry code there and also tries the final 8 KiB of a 32 KiB block for padded dumps. A 512-byte file prefix is independent of that padding. The [edge decoder](../../../hardware/copier.omg) routes reads to ROM and writes to the selection logic. [paged.omg](paged.omg) connects the decoded windows and ports to board state.

### Front Fareast

* Banks $00–1F expose up to 32 BIOS pages. Writes to $E000–E003 select the workspace page by address. $E00D selects SRAM, including through the $F80D mirror. $E00C selects the empty cartridge socket. With SRAM selected, $00:A000 and $40:2000 address the same byte.
* DX tests that byte again after writing $38 to $DFF8. Leaving RAM writable made the 1994 firmware reload the graphics in a loop. The model treats D5 of $DFF8 or $C108 as an inhibit. A hardware trace is needed to distinguish write protection from a disconnected window.
* $C000 reports IRQ on D7 and holds the index input high on D6 with no disk. $C002 controls the drive, $C004 reads status and $C005 exchanges commands and results. DX2 polls an inverted IRQ at $C7C6 and uses the $CF8x and $DF8x ports. These levels are inferred from the polling loops.
* The older command set returns an invalid-command result for $13. On DX2 that left a visible menu with the CPU waiting to send the next byte. The enhanced ports accept the [82077AA Configure sequence](https://mark-ogden.uk/files/intel/publications/290166-007%2082077AA%20CHMOS%20Single-Chip%20Floppy%20Disk%20Controller-May94.pdf) and return to idle after three parameters. Replay compares the configuration and precompensation track. FIFO timing and the effects of those settings on transfers remain unmodeled.

### Sane Ting

Super Disk Interceptor maps four pages. $A003, $A005 and $A006 access drive control, data and status. The firmware checks IRQ on D7 of $A001 and waits for a disk with D4 high. On writes the model uses D3 to enable workspace at $8000–9FFF, selected by $E000–E002. This reproduces the startup alias probe at $A0:8000 and $E0:8000. The 32 bytes at $B000–B01F are separate, including the language setting at $B00F.

Both models assume empty sockets, volatile workspace and an empty drive. Expansion DRAM, attached cartridges, parallel transfers, disk images and physical timing still need work.

### Menu checks

Each pair passed headless checkpoint replay. The [archive checks](../../../../../tests/snes/catalog/README.md#reviewed-milestones) reproduce the rightmost column. Image IDs are SHA-256 prefixes. The two picture columns use the catalog digest at the same field.

| Firmware | Image | Field | No input | Tape |
| --- | --- | ---: | --- | --- |
| Super Magicom V1H | `c2f016e87ceb7667` | 575 | `50383e1bb3548aa5` | `eb769959d7371aa5` |
| Supercom Pro 2 | `f3b2f76291b7ece4` | 575 | `c6ff9fb0d9e4ef93` | `80249539321cc36d` |
| UFO Super Drive PRO 3 | `ef8bc9db50154127` | 575 | `89674e77f5b0e95c` | `8026b5c8f32c8933` |
| Super Disk Interceptor | `89cef2fbdf7788a0` | 400 | `892982e239dae34d` | `5b6492fd09796dc5` |
| Super Wild Card V2.8CC 06-08-94 | `199ff68891372509` | 575 | `92d93afcb73b8777` | `97565880f338ccff` |
| DX2 V1.106 | `8e2e8f92775a043e` | 1,080 | `170a22334746bf46` | `971a9ab8ce084be5` |
| DX V11-03-1994 | `9d59d7875a69fd24` | 1,080 | `10a9e7cce46c4d22` | `af058fd1091b543a` |
| DX V1.122 11-14-94 | `e515eab53e995299` | 1,080 | `10a9e7cce46c4d22` | `af058fd1091b543a` |
| DX V01-04-1996 | `c48334789d0551b3` | 1,080 | `a4cadd0500a64137` | `8447a4c7384cfa91` |

[Down](../../../../../tests/snes/cartridge/adapter.sgc) selects the second row in the first three menus. The [Interceptor tape](../../../../../tests/snes/cartridge/sdi.sgc) holds Y on port two for 60 fields to show “INSERT DISK” in English. [V2.8CC](../../../../../tests/snes/cartridge/wild.sgc) and [DX](../../../../../tests/snes/cartridge/dx.sgc) press Right for six fields after 520 and 1,000 fields respectively. The selection moves from the cartridge to the floppy disk.
