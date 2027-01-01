# Sega Genesis / Mega Drive

Use the [core map](core/README.md) to trace a cartridge read, missing sound, video output or controller input.

[GenesisConsole](console.omg) executes a bounded number of MC68000 instructions from a linear, Sega banked, [Super Fighter](core/SRAM.md#super-fighter-cartridges) or [T-5740 cartridge](core/SRAM.md#t-5740-cartridges). The [probe](../../apps/genesis_probe/README.md) accepts a raw image or ZIP32. The console borrows immutable bytes and keeps registers, RAM and controller lines private to each instance. It has no file or host clock dependencies.

[Cartridge identification](core/linear.omg) selects [Silicon devices](https://github.com/CathedralOS/Silicon/blob/main/cartridge/README.md) at insertion and connects them through the [Genesis slot](core/slot.omg). The 68000, DMA and Z80 use its shared mapping. The board owns open-bus behavior and the interpretation of encoded instruction fetches.

Follow the [bus](core/memory.omg) to the [VDP](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/vdp.omg) for video ports and DMA timing, or the [sound driver](core/audio/sound.omg) for the Z80 and audio devices. The [audio buffer](core/audio/audio.omg) holds the samples for each field.

The [SVP cartridge](core/svp/README.md) adds an SSP1601 and
128 KiB of shared DRAM. Its DSP and memory live in each cartridge
mapping. The extra storage also increases the size of an ordinary
console snapshot, even when the DSP is inactive.

For [Menacer](../../apps/genesis_probe/README.md#replay-a-menacer-receiver)
or [Justifier](../../apps/genesis_probe/README.md#replay-a-justifier)
replays, call `aim` in [ports.omg](core/ports.omg) each field with the
receiver model and put the button mask on port 2. The [external input](core/video/VDP.md#external-input)
can latch the beam and request level 2 independently.

## Run the checks

For the [gameplay replays](../../apps/genesis_probe/README.md#longer-gameplay-checks)
use a sibling Silicon checkout with the following support.

* [Video display processor](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/README.md)
* [Sound chips](https://github.com/CathedralOS/Silicon/blob/main/audio/README.md) and [cartridge wiring](https://github.com/CathedralOS/Silicon/blob/main/cartridge/README.md)

* `memory/two_wire_eeprom.omg` and [`memory/spi_eeprom.omg`](https://github.com/CathedralOS/Silicon/pull/152)
* [`processors/ssp1601`](https://github.com/CathedralOS/Silicon/pull/167)
* `processors/z80` and MC68000 ABCD, SBCD, RESET, STOP and `step_with_tas`
* MC68000 [CHK.W and vector 6](https://github.com/CathedralOS/Silicon/pull/168)
  for [seaQuest DSV](../../apps/genesis_probe/compatibility.md#seaquest-dsv-and-chkw)
* MC68000 [line A and F](https://github.com/CathedralOS/Silicon/pull/155),
  [zero divide](https://github.com/CathedralOS/Silicon/pull/162) and
  [illegal instruction](https://github.com/CathedralOS/Silicon/pull/164) exceptions

The base console has no Mega-CD attached. Data reads of its absent
gate array at `$A12000–$A120FF` use the [bus](core/memory.omg) prefetch
approximation. Writes have no effect. This follows the unconnected
[byte](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L354-L423)
and [word](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L514-L593)
ports in Genesis Plus GX. Instruction fetches still fault there.
Disc media, enhanced CD sound and CD firmware execution require the add-on.

Both execution paths in [console.omg](console.omg) use the original
[Genesis TAS behavior](https://gendev.spritesmind.net/files/md/tech/Genesis%20Software%20Development%20Manual%20%5BVersion%202.0%5D%20%5B1991-07-09%5D.pdf#page=12).
The bus drops the write phase of a memory TAS. Reads, flags, timing and
data register updates still follow the MC68000. Later hardware variants
with a working memory write are outside this board model.

~~~sh
omega build --offline --compare-tests media/cartridges/build.omg
omega build --offline --compare-tests host/library/build.omg
omega build --offline --compare-tests consoles/genesis/build.omg
omega build --offline --build-dir build/genesis apps/genesis_probe/build.omg
~~~

## Execution contract

Each `step` checks the [sampled video interrupt level](core/video/VDP.md#interrupts) against the CPU mask before fetching an instruction. A control port write that enables a pending request can raise the live level after this sample. Successful interrupt entry consumes 44 CPU clocks plus bus waits and advances both video and sound before fetching the handler. Only the handler instruction counts toward the instruction budget. Failed entry leaves the request pending.

The first successful CPU transfer in each new 128-clock interval
costs [two extra clocks](PROVENANCE.md#periodic-bus-waits) unless
it writes a VDP port. A VDP write still observes FIFO backpressure.
The delay adds to any granted sound bus wait and shifts later operands
in the instruction. Reset starts in interval zero. STOP idle time
and DMA stalls advance the interval without carrying a debt forward.
Keep `memory.bus_period` with the CPU clock when forking a board.

Guest `RESET` reports a pulse on VRES and advances 132 processor clocks.
Only power initializes the Sega ROM page registers. A board reset
also reselects the [Realtec startup ROM](core/SRAM.md#realtec-cartridges)
before reading the vectors. During a guest `RESET` the board
keeps the VDP and sound hardware running, following the
[reset wiring observations](https://gendev.spritesmind.net/forum/viewtopic.php?t=1262).
This is separate from calling the board's `reset` function.

Guest `STOP` retires once and waits with its new interrupt mask. The
board advances sound and video in whole CPU clocks to the next line or
VINT. Raster execution samples each row and returns at wrap even if no
instruction retired during that field. Scalar execution checks up to
628 edges (two PAL fields including VINT) or 1026 edges during a
512-line NTSC field, then reports `Stopped` if no
interrupt was accepted. The idle clocks count toward master time only.

* `power` clears volatile state, sets the region pins and reads SSP and PC from the first eight bytes in big-endian order. `reset` restarts the processor and its cycle count while retaining board memory. Processor reset currently charges the four vector reads only. The board maps each CPU clock to seven [master ticks](../../runtime/machines/clocks.omg). External reset, prefetch and bus contention timing remain open.
* `run` stops on the first unimplemented instruction, privilege violation, alignment error or failed bus transfer. It returns the CPU result and retains the in-progress board state. Earlier transfers in a failed instruction may already have side effects. Restore a checkpoint before retrying. A zero instruction count does no work.
* A zero divisor dispatches vector 5 through the cartridge vector table. The 68000 pushes the return PC and status to the supervisor stack. An `RTE` resumes after the complete divide instruction.
* `ILLEGAL` and invalid operands of NEGX, CLR, NEG, NOT, TST and TAS dispatch vector 4. The frame points to the faulting opcode. Stack writes to an empty expansion window are counted and discarded. The cartridge handler can install a new stack before using RAM.
* The [bus](core/memory.omg) exposes backed ROM bytes in the first 4 MiB and mirrors 64 KiB of work RAM throughout 0xE00000–0xFFFFFF. ROM and work RAM words use the even byte as the high byte. For recognized cartridges up to 4 MiB, the [linear decoder](core/slot.omg) pads the image to the next power of two with `$FF`, mirrors it across the cartridge window and ignores ROM writes. The CPU, DMA and Z80 bank share this mapping. This follows [Genesis Plus GX](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L326-L358). A complete headerless image with plausible reset, HINT and VINT vectors uses the same linear mapping. Other raw slices retain exact bounds. [Lock-on boards](core/SRAM.md#lock-on-cartridges) use a separate cartridge select for the upper 2 MiB.
* A complete [extended ROM](core/SRAM.md#extended-linear-rom) can drive the expansion window up to 8 MiB without page switching.
* A linear cartridge can add [16-bit volatile RAM](core/SRAM.md#volatile-cartridge-ram) in the upper 2 MiB. The probe can explicitly select a 128 KiB window for development images with no memory descriptor.
* The [Sega mapper](core/SRAM.md#rom-pages) switches seven 512 KiB banks in that window on cartridges up to 8 MiB. Each board keeps its own page selections.
* [Expansion registers](core/SRAM.md#expansion-registers) on identified boards expose fixed outputs or writable latches above the linear window. The [64 KiB selector](core/SRAM.md#64-kib-page-selector) can repeat one page throughout the first MiB. The Z80 bank and external DMA use the same ROM decoder as the 68000.
* [Cartridge /TIME](core/SRAM.md#cartridge-time-select) selects low-byte registers on some boards. Radica collections instead select 64 KiB ROM banks on reads.
* [Cartridge saves](core/SRAM.md) support odd-lane SRAM, register zero at `$A130F1`, selected parallel EEPROM ranges and [two-wire EEPROM boards](core/SRAM.md#two-wire-eeprom). Each `power` initializes a blank device when supported. `sram_size`, `import_sram` and `export_sram` let the caller provide or retrieve a packed save payload. `reset` retains its contents.
* The [cartridge memory mode](PROVENANCE.md#cartridge-memory-mode) port at `$A11000` accepts a word with bit 8 clear or an even-byte write with bit 0 clear. This selects the existing ROM mapping independently of Z80 ownership. Development DRAM mode, reads and odd-byte accesses remain unsupported.
* Both [controller ports](core/ports.omg) default to three-button pads. Set bits in `memory.io.ports[n].buttons` for pressed buttons. Bits 0 through 7 mean Up, Down, Left, Right, B, C, A and Start. The pins are active low. Direction bits select output lines, including TH. The expansion port has no peripheral attached. Register reads duplicate the data byte across a word and writes use the lower lane. The [serial registers](core/SERIAL.md) support timed transmission with no peer attached. Serial reception is unmodeled.
* When software switches TH from driven low to input, the port reads TH high immediately. The three-button pad still [selects Start and A](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/input_hw/gamepad.c#L99-L119) for [172 master ticks](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/input_hw/gamepad.c#L181-L219) before switching to C and B. Driving TH again cancels the delay. This models an original pad at instruction boundaries. [Pull-up timing varies](https://www.plutiedev.com/hardware-issues) across hardware.
* Call `connect_six_button` once per pad at power-on with the initial extra button mask. Update `extra_buttons` afterwards, with bits 0 through 3 for Z, Y, X and Mode. Holding Mode at connection selects three-button behavior until the pad is reconnected. The [six-button sequence](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/input_hw/gamepad.c#L124-L176) counts TH rising edges. The third low identifies the pad and the next high exposes the four extra buttons. The [idle timeout](https://github.com/jonthysell/SegaController/wiki/How-To-Read-Sega-Controllers) uses about 1.5 ms without a TH transition, measured in master ticks.
* The probe can explicitly select [jEnesisDS cartridge opcodes](../../apps/genesis_probe/README.md#jenesisds-branch-encoding) after power. The bus decodes the first cartridge fetch of each CPU step. Native mode preserves MC68000 line A and F exceptions. Power restores native mode.
* A copied console plus its original cartridge is an in-memory checkpoint. [Tests](tests/board.omg) fork a guest after a branch, check isolation, resume it as separate steps, compare architectural results and verify a precise stop. A persistent checkpoint codec and whole-session replay remain open.

The [video ports](core/video/VDP.md) support initialization before Mode 5, register and video memory transfers, memory DMA, clocked fills, VRAM copy and approximate beam status. The [background renderer](core/video/PLANES.md) reads a VDP snapshot and returns one row of plane A, plane B and window pixels with palette and priority information. The [sprite renderer](core/video/SPRITES.md) composes the linked sprite list over that row and reports per-line limits and collisions. [Short controller replays](../../apps/genesis_probe/README.md#checking-player-control) demonstrated movement and scoring in Columns and movement in Altered Beast. The [in-process fleet check](../../tests/genesis_fleet/README.md) measures synthetic offscreen and headless work. Sustained real-time throughput remains open.

## Short clock advances

The scalar `step` and `run` paths advance every device after each instruction, interrupt entry and DMA stall. Three common cases use the same clocks with less arithmetic.

* [VDP](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/vdp.omg) runs any active internal DMA first. An advance ending strictly inside its starting line cannot wrap or clock the horizontal counter. The first blank line always uses the full scheduler because VINT can rise partway through it. [Interrupt tests](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/tests/interrupts.omg) compare phase, counter and pending lines with the scheduler directly.
* [YM2612](https://github.com/CathedralOS/Silicon/blob/main/audio/ym2612.omg) always counts down busy time. Before the next 1,008-tick prescaler edge, both timers and the DAC hold their state. [Timer tests](https://github.com/CathedralOS/Silicon/blob/main/audio/ym2612_tests.omg) check busy expiry between edges, the common 16,128-tick wrap and split advances.
* [PSG](https://github.com/CathedralOS/Silicon/blob/main/audio/psg.omg) counts tone toggles between writes. Each channel finishes its current interval before using a new reload. The noise register shifts on fixed divider boundaries or rising tone 2 edges, including when muted. [Sound tests](https://github.com/CathedralOS/Silicon/blob/main/audio/psg_tests.omg) compare all PSG fields against short advances that cross at most one divider edge.

### Fixed-work measurements

The Windows x86-64 probe ran one worker pinned to logical CPU 6 on a shared host. Each game used eight paired runs of the baseline (`7535038`) and the three clock changes, four pairs in each order. Times cover the whole process, including ZIP loading. The probe ran headless through the previous field and rendered just the target.

| USA/Europe game | Field | Mean CPU ms before / after | Median elapsed ms before / after |
| --- | ---: | ---: | ---: |
| Columns | 1200 | 789.06 / 701.17 | 838.89 / 735.05 |
| Altered Beast | 1140 | 746.09 / 652.34 | 787.43 / 717.42 |

Use `--frame FIELD game.zip new.ppm --tape input.bin` with the [probe tape format](../../apps/genesis_probe/README.md#replay-two-controllers). Hold P1 Start on fields 430–437 in both games. For Columns, also hold Start on 540–547, 650–657 and 760–767, then Left on 1170–1175. For Altered Beast, hold Right on 1110–1122. All ranges include both endpoints. Release all other buttons.

Mean CPU time fell 11.1% and 12.6%, respectively. Final images and retired instruction counts matched. Separate diagnostic runs also matched CPU clocks, RAM and VRAM fingerprints, interrupt requests and selected sound state. These runs do not measure concurrent throughput, sustained rendering or full audio accuracy.

## Frame stepping

Call [raster.run](raster.omg) with a board, its cartridge, an output slice and an instruction limit. Execution stops at the first frame wrap, CPU fault or exhausted budget. Check both `stop.status` and `wrapped`. A successful partial call can resume with the same board and output. The phase overshoot is retained. There is no host clock or sleep.

Pass 240 caller-owned rows for rendering or an empty slice to skip composition. Both paths count completed visible rows in `samples`. Only rows completed during this call are replaced. Start with a fresh buffer at power or after each wrap, especially if the active height can change. Read pixels up to each row's `width` as BGR nibbles with levels 0–14. Normal colors retain their raw CRAM values. [Shadow/highlight](core/video/SPRITES.md) also uses the intermediate levels. A zero width can indicate an unsupported mode. Inspect `status` to distinguish blank, visible and unsupported rows.

The renderer samples most VDP state at the instruction boundary closing a row. It uses the [whole-plane vertical scroll](core/video/PLANES.md#vertical-scroll-during-raster-execution) fetched earlier for that row. Sprite collisions do not feed back into CPU-visible status. This is a scanline approximation, with no dot timing or host presentation.

Both rendered and headless runs use [raster_slice](console.omg) between DMA stalls. The processor still executes every instruction in order. The [bus](core/memory.omg) accumulates clocks across private memory accesses. The first I/O transfer commits earlier clocks before touching the device. While the Z80 runs, accesses to work RAM and enabled backup memory also synchronize the two processors. The instruction completes with its own clocks, including when it changes a register or starts a transfer.

The slice stops at that instruction, a fault, the caller's limit or the first instruction to reach the next line. An interrupt request at an enabled level, DMA, an active fill or the first blank line selects ordinary instruction stepping. This keeps interrupt acceptance, beam samples and frame wrap at their existing boundaries. The slice retains no clock debt between calls. The [differential tests](tests/raster.omg) compare it with scalar stepping across HBlank, interrupt entry, timer and PSG edges, counter wrap and a fault following valid instructions.

Using the two controller tapes above, the Windows x86-64 probe ran four paired process comparisons per game against `f22aea2`, two pairs in each order. On a shared host pinned to logical CPU 6, mean CPU time fell from 1179.69 to 933.59 ms for Columns and from 1121.09 to 902.34 ms for Altered Beast. Final PPM files and retirement counts matched. Host contention differed from the earlier measurements, so compare builds within each experiment.

[Boundary tests](tests/raster.omg) cover both output paths, a palette change between calls, wrap, a CPU stop and the last PAL row. The [full-frame check](../../tests/genesis_raster/main.omg) compares a split rendered run with uninterrupted headless execution. It verifies every pixel of a synthetic two-color loop against the instruction schedule. A 65,536-word DMA also compares one instruction step with a transfer split across three frame boundaries.

~~~sh
omega build --offline --build-dir build/genesis_raster tests/genesis_raster/build.omg
build/genesis_raster/omega-program
~~~

## Integrated PSG

The MC68000 writes to `$C00011`, `$C00013`, `$C00015` or `$C00017` by byte, or to the corresponding even address by word using its low byte. The same [mirrors](core/video/VDP.md) apply to banked Z80 writes. Even-byte writes complete without changing the PSG. Reads still stop on the MC68000. The port works independently of the Z80 bus grant. See Genesis Plus GX for [MC68000 lanes](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L1449-L1459) and [Z80 lanes](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/membnk.c#L276-L302).

[The PSG](https://github.com/CathedralOS/Silicon/blob/main/audio/psg.omg) advances with the board. Call `psg_sample(@g)` for the instantaneous unsigned sum of three tone channels and one noise channel, from 0 through 32,764. The stereo mixer uses a bipolar signal for each channel after its first volume write. The half-wave polarity, register latch, counters, noise state and fractional clocks survive checkpoint copies. A CPU-only reset advances the PSG through the reset cycles and preserves the registers.

[Board tests](tests/psg.omg) cover lane selection, the `$175D` guest upload and checkpoint replay. [Chip tests](https://github.com/CathedralOS/Silicon/blob/main/audio/psg_tests.omg) cover fractional clock boundaries, stable reloads, attenuation and both noise modes. See [implementation sources](PROVENANCE.md) for timing and reset assumptions.

## Z80 bus from the MC68000

The [sound bus](core/audio/zbus.omg) stores the YM2612, two control lines and 8 KiB of RAM per console. Power clears the RAM, holds the Z80 in reset and leaves the bus request inactive. A CPU-only `reset` preserves RAM and the control lines and advances the YM2612 when released. At `$A11100` and `$A11200`, the signal is word bit 8 or even-byte bit 0. The controls repeat within their 256-byte pages. Only D8 carries the active-low bus grant. All other bits sample the [open bus](PROVENANCE.md#sound-bus).

| Address | Write 1 | Write 0 | Read |
| --- | --- | --- | --- |
| `$A11100` | Request bus | Cancel request | 0 when granted, 1 otherwise |
| `$A11200` | Release reset | Assert reset | Open bus |

The MC68000 gains access as soon as both request and reset release are high. Either going low revokes access. RAM retains its contents across those transitions. Byte addresses `$A00000–$A01FFF` and `$A02000–$A03FFF` select the same storage.

Each successful CPU transfer through the granted `$A0xxxx` window adds one MC68000 clock. A byte or word crosses once and a longword crosses twice. Control registers and accesses without a grant incur no such wait. The [timing model](PROVENANCE.md#sound-bus) still omits arbitration delay, contention and minimum reset pulse duration.

A granted, aligned word write to sound RAM stores only the high byte at the addressed location. A longword write of `$11223344` at `$A00000` stores `$11` at offset 0 and `$33` at offset 2. Both odd bytes keep their previous values. Each word is decoded separately. Granted word reads duplicate the addressed byte. Without a grant, writes to the sound window have no effect and reads sample the open bus. The odd control lanes also ignore writes and read open bus. The [bus model](PROVENANCE.md#sound-bus) approximates prefetch using the word following the latest instruction fetch. Instruction fetches in the sound window and granted accesses to the banked window remain unsupported.

With a grant, each MC68000 byte write to `$A06000–$A060FF` shifts bit 0 into the high end of the nine-bit bank latch. After nine writes, least significant bit first, `memory.sound.bank_base` gives the aligned 32 KiB base for the Z80's upper address space. Partial shifts survive bus handoff, sound reset, CPU reset and checkpoint copies. Power selects page zero. Word writes shift the high byte once. Granted reads of `$A06000–$A07EFF` return `$FF` per lane. Writes beyond the latch in this range have no effect.

The [YM2612](core/audio/YM2612.md) exposes byte ports, busy status, two timers, six FM channels and the channel six DAC. Call `dac_sample(@g)` for the last signed stereo DAC output and edge count. Asserting sound reset resets the Z80 and YM2612. Requesting the bus freezes the Z80 immediately, including any remaining instruction time. The YM2612 continues to run while reset is released.

## Z80 execution and stereo output

The [scheduler](core/audio/sound.omg) runs Silicon's Z80 at one T-state per 15 master ticks when both reset and bus request are inactive. Instruction effects occur at the start. Remaining ticks carry into subsequent advances. VBlank supplies a [short INT pulse](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/system.c#L502-L514) from the video interrupt offset to the end of the first blank line, with acknowledge byte $FF. YM timer flags are polled.

The Z80 sees mirrored RAM at $0000–$3FFF, YM ports at $4000–$5FFF, bank writes at $6000–$60FF, PSG writes at $7F11 and aliases, and the selected page at $8000–$FFFF. Banked transfers cover ROM, SRAM, work RAM and PSG writes. Bank and PSG transfers add [three wait states](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/memz80.c#L106-L211).

[Unused reads](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/memz80.c#L110-L135)
at `$6000–$7EFF` return [high data lines](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/memz80.c#L53-L59)
without shifting the write-only bank latch. They count toward
`unused_reads`. Unmapped memory reads return $FF and writes drop.
Both count toward `unmapped`. Rejected FM writes also record the
first latched register and value. Separate I/O ports read $FF and
discard writes.

The [bank decoder](core/audio/sound.omg) gives the cartridge the
first chance to respond. If the [expansion window](core/slot.omg)
at `$400000–$7FFFFF` is empty, Z80 reads return `$FF` and writes
have no effect. The wait cost is unchanged. This follows the
[default cartridge map](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L361-L371)
and [unused bank handlers](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/membnk.c#L49-L62)
in Genesis Plus GX. The MC68000 uses its own floating bus model.
An unsupported register on a known board can still be a bank miss.
The [probe](../../apps/genesis_probe/README.md#stereo-capture) reports
both kinds of traffic separately.

The [mixer](core/audio/audio.omg) produces a stereo pair every 1,008 master ticks, even during sound reset. Read `memory.sound.output.frames` for the cumulative count. For zero-based frame `n`, left and right start at `2 * (n % 2048)` in `output.pcm` as signed 16-bit samples stored in unsigned words. Drain once per field to avoid overwriting older pairs. The [probe](../../apps/genesis_probe/README.md#stereo-capture) can save a WAV. Analog filtering, resampling and live playback remain open.

[Bus tests](tests/zbus.omg) exercise uploads and grants. [Sound tests](tests/sound.omg) cover execution, timing, shared RAM, interrupts, mixing and checkpoint isolation.
