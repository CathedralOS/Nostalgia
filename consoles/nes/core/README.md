# Console core

Start at [console.omg](console.omg). `frame` drives the normal run loop. A debugger can use `begin_frame` and `step` to observe execution between instructions. `reset` powers up a prepared board and reads the vector. `soft_reset` retains memory. The [host session](../../../apps/nes/host/session.omg) owns file loading, cartridge identity and save files.

| Follow a signal | Entry point | Where it goes |
| --- | --- | --- |
| Optional lifted blocks | [tiers.omg](tiers.omg) | [Tiered runner](../../../apps/nes/jit/README.md), Silicon MOS blocks and bounded APU spans. The caller owns the cache and native dispatch outside snapshots. Silicon MOS validates absolute loads and stores against the borrowed internal RAM window and prepares link masks per frame. |
| CPU read or write | [cpu_bus.omg](cpu_bus.omg) | CPU RAM, PPU registers, APU, [controller shift registers](controllers.omg), DMA and cartridge windows |
| Clock and interrupt edges | [clocking.omg](clocking.omg) | PPU dots, APU clocks, cartridge counters and interrupt sampling |
| Video dot | [video/ppu.omg](video/ppu.omg) | [Background fetch](video/background.omg), [OAM](video/oam.omg), [sprite evaluation](video/sprite_eval.omg), [output units](video/sprite.omg) and [scanout](video/scanout.omg) |
| PPU register access | [video/registers.omg](video/registers.omg) | Scroll latches and delayed transfers on the [PPU bus](video/ppu_bus.omg) |
| Audio | [audio/apu.omg](audio/apu.omg) | [Channel state](audio/channel.omg), expansion audio and the [PCM mixer](audio/mixer.omg) |
| Cartridge access | [cartridge/cartridge.omg](cartridge/cartridge.omg) | [Header decoding](cartridge/ines.omg), [banks](cartridge/banks.omg), [work RAM](cartridge/prg_ram.omg), [fixed wiring](cartridge/rom_bus.omg) and the [mapper driver](cartridge/mappers/driver.omg) |

## Video during frame execution

The frame loop asks [clocking.omg](clocking.omg) to start a burst on a settled NTSC visible line. During a burst, `burst_dot` tracks the next CPU access while `s.p.dot` marks the first pending video dot. [cpu_bus.omg](cpu_bus.omg) allows RAM and ordinary PRG reads and RAM writes to continue. It synchronizes video before any access that can observe or change the PPU, including a DMA halt. The last two dots preserve the sprite status sample and the early scroll strobe.

[visible_span](video/ppu.omg) groups aligned tiles through dot 248. [Background fetch](video/background.omg) keeps each A12 timestamp, and [sprite evaluation](video/sprite_eval.omg) runs four OAM pairs per tile. The regular scheduler takes over by dot 255. The frame driver drains pending video before returning. Standalone instruction steps and reference execution never start bursts.

[Tiered execution](tiers.omg) runs straight-line prefixes and direct
transfers once and can repeat a compiled loop across visible lines.
For long hidden intervals, [sprite evaluation](video/idle.omg) indexes
OAM once while the CPU cannot write it. Each row holds up to eight
primary offsets. A full row uses ordinary overflow evaluation. Slots
on intermediate rows retain attributes and mapper edges. Sprite zero
still fetches pattern data whenever a collision could be observed.

[Video intervals](video/idle.omg) bound possible MMC3 edges and preserve
the final interrupt sampling dots. During headless execution, a complete
line with no possible sprite-zero collision can skip background data
until the two prefetch tiles. With another visible line ahead,
the last prefetch and the boundary dots can complete before the next
possible rising A12 edge. Plain RAM and ROM cycles can defer video
across visible lines and batch audio until an IRQ or DMC fetch could
change the bus. [Cartridge RAM](cartridge/prg_ram.omg) keeps its
ordinary permissions and open-bus behavior within these intervals.
Trainer windows and MMC1 retain timed accesses. A device access drains both clocks first.
After the access, a new interval can start during sprite fetch or
prefetch if a full CPU cycle fits before the mapper deadline. Low-table
backgrounds contribute no rising A12 edges. The [APU](audio/apu.omg)
clocks the noise register separately between other channel events and
preserves the mixer phase at each shift. A shift on the last clock of a
PCM sample affects that sample. With the DMC silent and its reader
empty, whole runs of bit clocks can advance together. Muted pulses
still count every reload. Both paths stop for writes and frame events. Visible intervals reuse interrupt
samples only after all pipeline stages agree and until the first
possible device event.

During forced blank with idle sprite shifters, post-render and settled
vertical blank, [clocking](clocking.omg) can advance directly to the
next field, VBlank or pre-render deadline. It samples changing
interrupt lines on each CPU cycle. During a CPU halt,
[DMA arbitration](cpu_bus.omg) can transfer 255 bytes of a RAM sprite
page together if the entire interval is quiet. The [OAM port](video/oam.omg)
applies its usual attribute mask. The final pair uses the ordinary bus
to reproduce data latches and decay. Traces, internal register conflicts,
DMC requests and frame IRQ deadlines retain single-cycle arbitration.

Each tier engine owns its dispatch buffer and a Silicon block cache
for one immutable cartridge. On a miss, the board can lend Silicon's
MOS `run_mapped` the rest of the current immutable PRG page and the
2 KiB CPU RAM. The read map in [tiers.omg](tiers.omg) accepts indexed
reads and RTS only when both bus addresses are in simple PRG space. An asserted IRQ limits the window to one instruction.
A transfer returns to block lookup. Device strobes and unsupported
instructions return to ordinary stepping. The board commits the final
data latch and all elapsed cycles before continuing.
The caller owns the native library. Interactive stepping and ordinary
frame execution leave this headless grouping disabled.

## Following a cartridge write

Start at [cartridge.write](cartridge/cartridge.omg) and follow [driver.write](cartridge/mappers/driver.omg) by mapper number. The same driver owns board limits and power-up. [MMC3](cartridge/mappers/mmc/mmc3.omg) handles bank selection and IRQ registers. [Discrete latches](cartridge/mappers/latches/discrete.omg) handle the fallback. Both update [bank maps](cartridge/banks.omg) used by the next bus read.

Keep chip-specific helpers with their family, such as [VRC IRQs](cartridge/mappers/vrc/vrc_irq.omg) and [Bandai EEPROM](cartridge/mappers/bandai/eeprom.omg). Follow [clocking.omg](clocking.omg) for CPU clocks and [ppu_bus.omg](video/ppu_bus.omg) for PPU address changes.

## State and replay

[board.omg](board.omg) defines the mutable console state. A [checkpoint](../lab/timeline.omg) includes CPU registers, board state and the populated range of pattern RAM. ROM bytes, assembled wiring, trace buffers and presentation output stay outside that snapshot. Put new hardware latches in the saved state and test a seek across the cycle that changes them.

Keep register side effects on the bus path. Debugger inspection uses `peek`. A discarded CPU or PPU read can still affect open bus, a mapper latch or an interrupt counter.

## Tests

[build.omg](build.omg) registers the hardware tests in [tests/](tests). Run `make test` from the repository root for native and Psi comparisons plus host, desktop and kernel checks. [Verification](../../../docs/nes/VERIFICATION.md) covers cartridge diagnostics, movie replay, external comparisons and the remaining uncertainties.
