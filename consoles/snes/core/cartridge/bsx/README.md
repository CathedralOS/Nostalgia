# BS-X base cartridge

Start at [driver.omg](driver.omg) for board selection and CPU reads and writes. The extended product code must designate a slotted board with a LoROM header, mode $30 and type $E5. Other [slotted boards](../bsc/README.md) use their own decoder.

* [state.omg](state.omg) models the memory controller (MCC). A write to $02–$0D:5000 stages a bit. Either value written to $0E:5000 applies the pending mapping. Bit 15 immediately selects the hidden register page. The chip drives only D7, so the remaining bits come from the CPU bus latch.
* [mcc.omg](../../../hardware/mcc.omg) resolves competing selects on the cartridge edge. The 1 MiB BIOS has priority, then 512 KiB of PSRAM, then the empty expansion socket, then the data pack. BIOS wiring stays fixed as the PSRAM mapping changes. The 8 KiB HiROM windows use A0–A18 directly.
* The 32 KiB battery RAM occupies eight 4 KiB windows at $10–$17:5000–5FFF. Cold power clears PSRAM and resets the controller. [Replay](../../../lab/replay.omg) compares both memories and the pending, active and hidden registers.

The decoder follows [nocash's measurements](https://wiki.superfamicom.org/bs-x-mmio) and the [BSC-1A5B9P board description](https://github.com/ares-emulator/ares/blob/master/mia/Database/Super%20Famicom%20Boards.bml#L21-L32). The HiROM aliases and commit behavior need bench checks against the differing [ares implementation](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/mcc/mcc.cpp). Register 1 stores the interrupt enable. No receiver raises interrupts yet.

## Broadcast memory packs

[layout.omg](layout.omg) separates the BIOS and one to eight 128 KiB blocks. Each image can have a 512-byte copier header. It looks for the first [broadcast header](https://wiki.superfamicom.org/bs-x-satellaview-header) at a LoROM or HiROM position in any block, checking the mapping byte at $D8 and checksum complement. The BIOS validates content and handles native programs or bytecode.

Full images retain their physical order. For a shorter file with a header in its first block, the loader uses the little-endian allocation bitmap at $D0–D3 if it names exactly as many blocks as the file contains, all within the chip. It assigns file blocks in ascending order and reads $FF from the gaps. For example, $000000F0 places a 512 KiB file in blocks 4–7. This is an inference about how a dump was shortened. Only the upper-half case has been checked against an actual broadcast and the BIOS. Ambiguous layouts retain the file at offset zero.

The player and headless runner warn when the first program has zero starts left ($8000 at $D4–D5). The BIOS decides which programs to list.

[pack.omg](pack.omg) models a read-only 1 MiB pack. MCC bit 12 enables flash commands. The command states cover array reads, identification, status and the signature page, following the [ares Sharp flash model](https://github.com/ares-emulator/ares/blob/master/ares/sfc/slot/bsmemory/bsmemory.cpp). Serial digits read as zero. Byte program and erase requests report failure. Other operations including page programming, per-block wear and busy timing remain unimplemented. No header fields are rewritten. `--save` persists the base cartridge's battery RAM only.

See the [bus tests](tests.omg), [pin tests](../../../hardware/tests.omg), [town replay](../../../../../docs/snes/VERIFICATION.md#bs-x-base-cartridge) and [pack replays](../../../../../docs/snes/VERIFICATION.md#bs-x-memory-packs).
