# Tracing a Genesis bus access

Begin at the [board](../console.omg) and [68000 address map](memory.omg).
For a bad read, record the bus master, address, byte lanes and grant time.
Compare the same address through the cartridge slot before changing the CPU.

| Symptom | Trace |
| --- | --- |
| Wrong bytes after insertion | Check [image setup](linear.omg), [mapper identity](mapper_id.omg), [expansion identification](expansion.omg), [split ROMs](split_rom.omg) and [lock-on](lock_on.omg). Follow [the shared slot](slot.omg) into [Silicon cartridge devices](https://github.com/CathedralOS/Silicon/blob/main/cartridge/README.md). |
| Save data disappears | Match [SRAM wiring](SRAM.md) with [SRAM](sram.omg) or [serial wiring](SERIAL.md) with [EEPROM](eeprom.omg). |
| No sound | Check [Z80 grants and sound timing](audio/sound.omg), then [the Z80 bus](audio/zbus.omg) and [YM2612 notes](audio/YM2612.md). Inspect the FM, DAC and PSG counters in [the field buffer](audio/audio.omg) before changing playback. |
| Wrong picture or input | Start at [VDP ports](video/ports.omg) and [video timing](video/VDP.md). Check [controller lines](ports.omg) and [light gun timing](lightgun.omg) for position-sensitive input. |

For DSP cartridges see [SVP](svp/README.md). Return to the
[Genesis guide](../README.md) for probes and replay instructions.
