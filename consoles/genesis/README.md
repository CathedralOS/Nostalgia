# Sega Genesis / Mega Drive

[GenesisConsole](console.omg) executes a bounded number of MC68000 instructions from a linear cartridge. The [probe](../../apps/genesis_probe/README.md) accepts a raw image or ZIP32. The console borrows immutable bytes and keeps registers, RAM and controller lines private to each instance. It has no file or host clock dependencies.

## Run the checks

Use a sibling Silicon checkout with [MC68000 trap and peripheral transfers](https://github.com/CathedralOS/Silicon/tree/423351bc468588a6cb688429c6c6d46aae4e8cfb/processors/m68k).

~~~sh
omega build --offline --compare-tests media/cartridges/build.omg
omega build --offline --compare-tests host/library/build.omg
omega build --offline --compare-tests consoles/genesis/build.omg
omega build --offline --build-dir build/genesis apps/genesis_probe/build.omg
~~~

## Execution contract

Each `step` checks the [video interrupt lines](core/VDP.md#interrupts) against the CPU mask before fetching an instruction. Successful interrupt entry consumes 44 CPU clocks and advances both video and sound before fetching the handler. Only the handler instruction counts toward the instruction budget. Failed entry leaves the request pending.

* `power` clears volatile state, sets the region pins and reads SSP and PC from the first eight bytes in big-endian order. `reset` restarts the processor and its cycle count while retaining board memory. Processor reset currently charges the four vector reads only. The board maps each CPU clock to seven [master ticks](../../runtime/machines/clocks.omg). External reset, prefetch and bus contention timing remain open.
* `run` stops on the first unimplemented instruction, privilege violation, zero divisor, alignment error or failed bus transfer. It returns the CPU result and retains the in-progress board state. Earlier transfers in a failed instruction may already have side effects. Restore a checkpoint before retrying. A zero instruction count does no work.
* The [bus](core/memory.omg) exposes backed ROM bytes in the first 4 MiB and mirrors 64 KiB of work RAM throughout 0xE00000–0xFFFFFF. ROM and work RAM words use the even byte as the high byte. Unbacked addresses and unsupported mapper writes stop.
* [Backup SRAM](core/SRAM.md) supports odd-lane `RA F8 20` declarations and register zero at `$A130F1` for ROM and SRAM selection and write protection on matching 2–4 MiB cartridges. Each `power` initializes a blank device when supported. `sram_size`, `import_sram` and `export_sram` let the caller provide or retrieve a packed save payload. `reset` retains its contents.
* The [cartridge memory mode](PROVENANCE.md#cartridge-memory-mode) port at `$A11000` accepts a word with bit 8 clear or an even-byte write with bit 0 clear. This selects the existing ROM mapping independently of Z80 ownership. Development DRAM mode, reads and odd-byte accesses remain unsupported.
* The two [three-button ports](core/ports.omg) expose active-low inputs. Set bits in `memory.io.ports[n].buttons` for pressed buttons. Bits 0 through 7 mean Up, Down, Left, Right, B, C, A and Start. Direction bits select output lines, including TH. An undriven TH reads high. The expansion port has no peripheral attached. Register reads duplicate the data byte across a word and writes use the lower lane. The [serial registers](core/SERIAL.md) support disconnected operation. Active transmission, six-button phases and electrical settling are unmodeled.
* A copied console plus its original cartridge is an in-memory checkpoint. [Tests](tests/board.omg) fork a guest after a branch, check isolation, resume it as separate steps, compare architectural results and verify a precise stop. A persistent checkpoint codec and whole-session replay remain open.

The [Mode 5 video ports](core/VDP.md) support register and video memory transfers, memory DMA, clocked VRAM fills and approximate beam status. The [background renderer](core/PLANES.md) reads a VDP snapshot and returns one row of plane A, plane B and window pixels with palette and priority information. The [sprite renderer](core/SPRITES.md) composes the linked sprite list over that row and reports per-line limits and collisions. VRAM copy, Z80 execution and FM synthesis remain unimplemented. [Short controller replays](../../apps/genesis_probe/README.md#checking-player-control) demonstrated movement and scoring in Columns and movement in Altered Beast. The [in-process fleet check](../../tests/genesis_fleet/README.md) measures synthetic offscreen and headless work. Sustained real-time throughput remains open.

## Short clock advances

The scalar `step` and `run` paths advance every device after each instruction, interrupt entry and DMA stall. Three common cases use the same clocks with less arithmetic.

* [VDP](core/vdp.omg) runs any active VRAM fill first. An advance ending strictly inside its starting line cannot wrap or clock the horizontal counter. The first blank line always uses the full scheduler because VINT can rise partway through it. [Interrupt tests](tests/interrupts.omg) compare phase, counter and pending lines with the scheduler directly.
* [YM2612](core/ym2612.omg) always counts down busy time. Before the next 1,008-tick prescaler edge, both timers and the DAC hold their state. [Timer tests](tests/ym2612.omg) check busy expiry between edges, the common 16,128-tick wrap and split advances.
* [PSG](core/psg.omg) counts tone toggles between writes. Each channel finishes its current interval before using a new reload. The noise register shifts on fixed divider boundaries or rising tone 2 edges, including when muted. [Sound tests](tests/psg.omg) compare all PSG fields against short advances that cross at most one divider edge.

### Fixed-work measurements

The Windows x86-64 probe ran one worker pinned to logical CPU 6 on a shared host. Each game used eight paired runs of the baseline (`7535038`) and the three clock changes, four pairs in each order. Times cover the whole process, including ZIP loading. The probe ran headless through the previous field and rendered just the target.

| USA/Europe game | Field | Mean CPU ms before / after | Median elapsed ms before / after |
| --- | ---: | ---: | ---: |
| Columns | 1200 | 789.06 / 701.17 | 838.89 / 735.05 |
| Altered Beast | 1140 | 746.09 / 652.34 | 787.43 / 717.42 |

Use `--frame FIELD game.zip new.ppm --tape input.bin` with the [probe tape format](../../apps/genesis_probe/README.md#replay-two-controllers). Hold P1 Start on fields 430–437 in both games. For Columns, also hold Start on 540–547, 650–657 and 760–767, then Left on 1170–1175. For Altered Beast, hold Right on 1110–1122. All ranges include both endpoints. Release all other buttons.

Mean CPU time fell 11.1% and 12.6%, respectively. Final images and retired instruction counts matched. Separate diagnostic runs also matched CPU clocks, RAM and VRAM fingerprints, interrupt requests and selected sound state. These runs do not measure concurrent throughput, sustained rendering or full audio accuracy.

## Frame stepping

Call [raster.run](raster.omg) with a board, its cartridge, an output slice and an instruction limit. Execution stops at the first frame wrap, CPU stop or exhausted budget. Check both `stop.status` and `wrapped`. A successful partial call can resume with the same board and output. The phase overshoot is retained. There is no host clock or sleep.

Pass 240 caller-owned rows for rendering or an empty slice to skip composition. Both paths count completed visible rows in `samples`. Only rows completed during this call are replaced. Start with a fresh buffer at power or after each wrap, especially if the active height can change. Read pixels up to each row's `width` as raw CRAM words. A zero width can indicate an unsupported mode. Inspect `status` to distinguish blank, visible and unsupported rows.

The renderer samples the VDP at the instruction boundary closing a row. A change within a line affects that entire row. Sprite collisions do not feed back into CPU-visible status. This is a scanline approximation, with no dot timing or host presentation.

Both rendered and headless runs use [raster_slice](console.omg) between DMA stalls. The processor still executes every instruction in order. The [bus](core/memory.omg) accumulates clocks while the processor accesses only the cartridge or work RAM. These accesses cannot change an interrupt enable or observe a running device. The first I/O transfer commits earlier clocks before touching the device. The instruction completes with its own clocks, including when it changes a register or starts a transfer.

The slice stops at that instruction, a fault, the caller's limit or the first instruction to reach the next line. An interrupt request at an enabled level, DMA, an active fill or the first blank line selects ordinary instruction stepping. This keeps interrupt acceptance, beam samples and frame wrap at their existing boundaries. The slice retains no clock debt between calls. The [differential tests](tests/raster.omg) compare it with scalar stepping across HBlank, interrupt entry, timer and PSG edges, counter wrap and a fault following valid instructions.

Using the two controller tapes above, the Windows x86-64 probe ran four paired process comparisons per game against `f22aea2`, two pairs in each order. On a shared host pinned to logical CPU 6, mean CPU time fell from 1179.69 to 933.59 ms for Columns and from 1121.09 to 902.34 ms for Altered Beast. Final PPM files and retirement counts matched. Host contention differed from the earlier measurements, so compare builds within each experiment.

[Boundary tests](tests/raster.omg) cover both output paths, a palette change between calls, wrap, a CPU stop and the last PAL row. The [full-frame check](../../tests/genesis_raster/main.omg) compares a split rendered run with uninterrupted headless execution. It verifies every pixel of a synthetic two-color loop against the instruction schedule. A 65,536-word DMA also compares one instruction step with a transfer split across three frame boundaries.

~~~sh
omega build --offline --build-dir build/genesis_raster tests/genesis_raster/build.omg
build/genesis_raster/omega-program
~~~

## Integrated PSG

The MC68000 writes to `$C00011`, `$C00013`, `$C00015` or `$C00017` by byte, or to the corresponding even address by word using its low byte. Reads and even-byte writes stop. The port works independently of the Z80 bus grant.

[The PSG](core/psg.omg) advances with the board. Call `psg_sample(@g)` for the instantaneous unsigned sum of three tone channels and one noise channel, from 0 through 32,764. The output is a raw level without a prescribed sample rate. There is no audio buffer, analog filtering, resampling or playback. The half-wave polarity, register latch, counters, noise state and fractional clocks survive checkpoint copies. A CPU-only reset advances the PSG through the reset cycles and preserves the registers.

[Tests](tests/psg.omg) cover lane selection, the `$175D` guest upload, fractional clock boundaries, stable reloads, attenuation, periodic and white noise and checkpoint replay. See [implementation sources](PROVENANCE.md) for timing and reset assumptions.

## Z80 bus from the MC68000

The [sound bus](core/zbus.omg) stores the YM2612, two control lines and 8 KiB of RAM per console. Power clears the RAM, holds the Z80 in reset and leaves the bus request inactive. A CPU-only `reset` preserves RAM and the control lines and advances the YM2612 when released. At `$A11100` and `$A11200`, the signal is word bit 8 or even-byte bit 0. Unconnected read bits return zero.

| Address | Write 1 | Write 0 | Read |
| --- | --- | --- | --- |
| `$A11100` | Request bus | Cancel request | 0 when granted, 1 otherwise |
| `$A11200` | Release reset | Assert reset | Unsupported |

The MC68000 gains access as soon as both request and reset release are high. Either going low revokes access. No delay, contention, reset pulse duration or extra wait states are modeled. RAM retains its contents across those transitions. Byte addresses `$A00000–$A01FFF` and `$A02000–$A03FFF` select the same storage.

A granted, aligned word write to sound RAM stores only the high byte at the addressed location. A longword write of `$11223344` at `$A00000` stores `$11` at offset 0 and `$33` at offset 2. Both odd bytes keep their previous values. Each word is decoded separately. Transfers without a grant, RAM word reads, odd control addresses, instruction fetches and transfers through the banked window stop at the first unsupported access.

With a grant, each MC68000 byte write to `$A06000–$A060FF` shifts bit 0 into the high end of the nine-bit bank latch. After nine writes, least significant bit first, `memory.sound.bank_base` gives the aligned 32 KiB base for the Z80's upper address space. Partial shifts survive bus handoff, sound reset, CPU reset and checkpoint copies. Power selects page zero. Bank reads and word writes stop.

The [YM2612](core/YM2612.md) exposes byte ports for address and register writes, busy status, two timers and the channel six DAC. Call `dac_sample(@g)` for its last signed stereo output and edge count. Sound reset clears the device. Releasing bus ownership leaves it running. Key-on and CSM stop as unsupported. No FM synthesis, host playback or Z80 timer interrupt delivery is implemented.

Releasing the bus changes ownership only. No Z80 instructions run or update shared memory. A guest waiting on a sound driver can reach its instruction budget. [Tests](tests/zbus.omg) exercise polling, upload, mirror readback, denied writes and checkpoint isolation. See [implementation sources](PROVENANCE.md) for the reset assumption.
