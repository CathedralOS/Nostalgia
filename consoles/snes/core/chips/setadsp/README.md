# SETA ST010 and ST011

[driver.omg](driver.omg) connects the console to the [Silicon µPD96050](https://github.com/CathedralOS/Silicon/tree/8220ee0/processors/upd96050). [cartridge.omg](../../cartridge/cartridge.omg) recognizes mode $30, type $F6 and subtype $01 in the LoROM header. The known 1 MiB boards use ST010 and the 512 KiB board uses ST011. This size rule is specific to the [tested images](../../../../../tests/snes/setadsp/README.md). The console sees the game ROM in the upper half of each cartridge bank. It cannot read the appended processor firmware there.

| Console bank | Offset | Device |
| --- | --- | --- |
| $60–67 and $E0–E7 | $0000–3FFF even | Data register |
| $60–67 and $E0–E7 | $0000–3FFF odd | High byte of status on reads, writes ignored |
| $68–6F and $E8–EF | $0000–7FFF | Shared RAM mirrored every $1000 bytes |

The [board database](https://github.com/ares-emulator/ares/blob/master/mia/Database/Super%20Famicom%20Boards.bml) describes the EXNEC LoROM windows. The [console interface](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/necdsp/memory.cpp) selects the port with A0. The [oscillator values](https://github.com/ares-emulator/ares/blob/master/mia/medium/super-famicom.cpp) are 11 MHz for ST010 and 15 MHz for ST011. [crystal.omg](../../clock/crystal.omg) carries the phase between observations. Run to the console clock before a port or shared RAM access and at each field boundary. The two processors share one 4 KiB buffer in [board.omg](../../board.omg). Power cycling preserves its contents and resets the processor.

[tests.omg](tests.omg) uses a small program to request a word, exchange bytes and publish the result in shared memory. It checks address mirrors, data timing, RAM retention and ROM boundaries. [Checkpoint replay](../../../lab/replay.omg) compares [registers, stack, phase and transfers](state.omg) and includes the shared memory in the save digest. No electrical measurements have established phase at power-on, access ordering on coincident edges, open bus values or battery retention on each board revision.
