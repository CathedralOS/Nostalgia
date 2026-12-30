# Console core

Start at [console.omg](console.omg). `frame` drives the normal run loop. A debugger can use `begin_frame` and `step` to observe execution between instructions. `reset` powers up a prepared board and reads the vector. `soft_reset` retains memory. The [host session](../../../apps/nes/host/session.omg) owns file loading, cartridge identity and save files.

| Follow a signal | Entry point | Where it goes |
| --- | --- | --- |
| CPU read or write | [cpu_bus.omg](cpu_bus.omg) | CPU RAM, PPU registers, APU, [controller shift registers](controllers.omg), DMA and cartridge windows |
| Clock and interrupt edges | [clocking.omg](clocking.omg) | PPU dots, APU clocks, cartridge counters and interrupt sampling |
| Video dot | [video/ppu.omg](video/ppu.omg) | [Background fetch](video/background.omg), [OAM](video/oam.omg), [sprite evaluation](video/sprite_eval.omg), [output units](video/sprite.omg) and [scanout](video/scanout.omg) |
| PPU register access | [video/registers.omg](video/registers.omg) | Scroll latches and delayed transfers on the [PPU bus](video/ppu_bus.omg) |
| Audio | [audio/apu.omg](audio/apu.omg) | [Channel state](audio/channel.omg), expansion audio and the [PCM mixer](audio/mixer.omg) |
| Cartridge access | [cartridge/cartridge.omg](cartridge/cartridge.omg) | [Header decoding](cartridge/ines.omg), [banks](cartridge/banks.omg), [work RAM](cartridge/prg_ram.omg), [fixed wiring](cartridge/rom_bus.omg) and the [mapper driver](cartridge/mappers/driver.omg) |

## Following a cartridge write

Start at [cartridge.write](cartridge/cartridge.omg) and follow [driver.write](cartridge/mappers/driver.omg) by mapper number. The same driver owns board limits and power-up. [MMC3](cartridge/mappers/mmc/mmc3.omg) handles bank selection and IRQ registers. [Discrete latches](cartridge/mappers/latches/discrete.omg) handle the fallback. Both update [bank maps](cartridge/banks.omg) used by the next bus read.

Keep chip-specific helpers with their family, such as [VRC IRQs](cartridge/mappers/vrc/vrc_irq.omg) and [Bandai EEPROM](cartridge/mappers/bandai/eeprom.omg). Follow [clocking.omg](clocking.omg) for CPU clocks and [ppu_bus.omg](video/ppu_bus.omg) for PPU address changes.

## State and replay

[board.omg](board.omg) defines the mutable console state. A [checkpoint](../lab/timeline.omg) includes CPU registers, board state and the populated range of pattern RAM. ROM bytes, assembled wiring, trace buffers and presentation output stay outside that snapshot. Put new hardware latches in the saved state and test a seek across the cycle that changes them.

Keep register side effects on the bus path. Debugger inspection uses `peek`. A discarded CPU or PPU read can still affect open bus, a mapper latch or an interrupt counter.

## Tests

[build.omg](build.omg) registers the hardware tests in [tests/](tests). Run `make test` from the repository root for native and Psi comparisons plus host, desktop and kernel checks. [Verification](../../../docs/nes/VERIFICATION.md) covers cartridge diagnostics, movie replay, external comparisons and the remaining uncertainties.
