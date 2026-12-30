# SETA ST018

[driver.omg](driver.omg) synchronizes the ARM and console at port accesses and at the end of each field. [cartridge.omg](../../cartridge/cartridge.omg) selects the 512 KiB LoROM by mode $30, type $F5, extended header marker $33 and subtype $02. The [host loader](../../../../../apps/snes/host/firmware.omg) attaches the two internal ROMs outside the console address space. The 8 KiB save RAM is visible in both halves of banks $70–7D and $F0–FF. See the [ARM LoROM board description](https://github.com/ares-emulator/ares/blob/master/mia/Database/Super%20Famicom%20Boards.bml#L554-L565).

## Communication

The [bridge](state.omg) holds one byte in each direction. The console sees eight-byte mirrors throughout $3800–38FF in banks $00–3F and $80–BF. Even and odd addresses alias. Only reading a pending byte consumes it.

| Action | Console | ARM | Status bit |
| --- | --- | --- | --- |
| Console sends | Write $3802 | Read $40000010 | 3 |
| ARM replies | Read $3800 | Write $40000000 | 0 |
| ARM signals | Read $3802 to acknowledge | Write $40000010 | 2 |
| Read flags | Read $3804 | Read $40000020 | 7 indicates startup complete |

Writing $3804 with bit 0 set holds reset. Release starts a 65,536-clock wait. Reset clears the bridge and preserves the internal RAM. Cold power starts with zeroed RAM. The port model follows the [ares console interface](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/armdsp/io.cpp), [bridge flags](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/armdsp/armdsp.hpp) and [startup sequence](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/armdsp/armdsp.cpp). [Fullsnes](https://patrickjohnston.org/ASM/ROM%20data/snestek.htm) documents the commands used by the game.

## ARM execution

[arm_bus.omg](arm_bus.omg) connects [Silicon](../../../../../../Silicon/processors/arm/README.md) to 128 KiB of program ROM at $00000000, 32 KiB of data ROM at $A0000000 and 16 KiB of private RAM at $E0000000. The ARM executes the supplied firmware. The console sends board positions and receives the computer’s choices through the bridge.

The [oscillator](../../clock/crystal.omg) runs at 21.440 MHz based on the [reported part marking](https://forums.nesdev.org/viewtopic.php?p=120320). Synchronization carries fractional phase and instruction overshoot. For long intervals the driver looks for a return to the initial PC within 64 instructions. [waiting.omg](waiting.omg) compares the active and banked registers, processor flags, bus fetch, bridge and all 16 KiB of RAM. Only an exact recurrence allows whole iterations to advance together. It executes any remaining instructions normally. An external access always ends the interval.

[Tests](tests.omg) include a small ARM program that exchanges a byte, reads the data ROM, stores to RAM and raises a signal. [Replay checks](../../../../../tests/snes/st018/README.md) include a control with loop detection disabled.

The ARM7TDMI runs in ARM mode as an approximation to the earlier ARM core. Instruction timings, cold RAM contents, reset delay and unmapped reads need hardware measurements. The [internal port model](https://github.com/ares-emulator/ares/blob/master/ares/sfc/coprocessor/armdsp/memory.cpp) records timer writes. No timer interrupt is wired. An interrupt or any other new asynchronous event would also need to bound loop detection.
