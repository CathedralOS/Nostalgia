# Satellaview cartridge slots

Start at [driver.omg](driver.omg). [layout.omg](layout.omg) checks the extended header of the selected image. A four-character product code starting with Z and maker marker $33 identifies a slot. The board type, ROM size and memory map determine the wiring. A title or filename never changes the decoder.

## 24 Mbit BSC-1A

[Program selection](../../../hardware/bsc.omg) uses A21 and A23 to choose one of three 1 MiB regions. The upper halves of banks $00–1F select region zero, $20–3F and $A0–BF select region one and $80–9F select region two. Unpopulated windows return the bus latch. WRAM and cartridge SRAM take precedence. See the [Fullsnes data pack notes](https://patrickjohnston.org/ASM/ROM%20data/snestek.htm) and [ares board definitions](https://github.com/ares-emulator/ares/blob/master/mia/Database/Super%20Famicom%20Boards.bml#L33-L52).

Derby Stallion 96 jumped from $00:FF03 to $80:854D. Ordinary LoROM selected file offset $00054D and the first byte there caused BRK. The slotted board selects $20054D and begins with SEI. In Sound Novel Tsukuru the same addressing mistake left the console waiting at $3F:DDF3 for an audio response. Both images now start without modifying the CPU, audio ports or ROM contents.

The [socket tests](../../../hardware/tests.omg) cover each program window. The [board test](tests.omg) exercises both types of 3 MiB cartridge, SRAM, a copier header and the empty slot. See [verification](../../../../../docs/snes/VERIFICATION.md#satellaview-cartridge-slots) for replay checks.

## 4 Mbit mask ROM packs

The [layout parser](layout.omg) checks the type-7 MP header at $FF00 or $7F00 in the last 512 KiB. The base must supply the matching map mode and a slotted product code. Only the program supplies the reset vector and SRAM size. The player accepts independent copier headers, adjacent images, and dumps padded up to the socket boundary. In padded dumps it uses the program header's declared capacity for mirroring. The G Next combined image duplicates its last 512 KiB to fill the declared 2 MiB before the zero padding.

* BSC-1J selects the pack with A21 after SRAM and WRAM decoding. The upper halves of $20–3F and $A0–BF, and full banks $60–7D and $E0–FF, reach the pack.
* BSC-1L selects it with A22 **after** [Super MMC translation](../../chips/sa1/map.omg). This covers both processors, the bit reader and ROM DMA. For example, writing $04 to $2220 directs $C0:0000 to the pack while $00:8000 stays on the program. Writing $84 switches both.

The decoder mirrors the low 19 lines, ignores writes and assumes an empty socket leaves the reader's bus latch alone. This last behavior needs a hardware trace. The loader checks electrical layout and format. Games decide whether to accept the data. The [BS-X base cartridge](../bsx/README.md) uses a separate memory controller. Writable flash and broadcast reception remain unimplemented.

References include the [ares board maps](https://github.com/ares-emulator/ares/blob/master/mia/Database/Super%20Famicom%20Boards.bml#L53-L96), [SA-1 ROM selection](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/sa1/rom.cpp#L24-L37) and [Snes9x pack detection](https://github.com/snes9xgit/snes9x/blob/master/memmap.cpp#L3013-L3068). The [verification notes](../../../../../docs/snes/VERIFICATION.md#removable-mask-roms) distinguish a game starting from showing content supplied by the pack.
