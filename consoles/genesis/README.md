# Sega Genesis / Mega Drive

[GenesisConsole](console.omg) executes a bounded number of MC68000 instructions from a linear cartridge. The [probe](../../apps/genesis_probe/README.md) accepts a raw image or ZIP32. The console borrows immutable bytes and keeps registers, RAM and controller lines private to each instance. It has no file or host clock dependencies.

## Run the checks

Use a sibling Silicon checkout with [the MC68000 interpreter and MOVEM](https://github.com/CathedralOS/Silicon/tree/f43737e6f2f841e691bf3d28c947fdecad8ca21c/processors/m68k).

~~~sh
omega build --offline --compare-tests media/cartridges/build.omg
omega build --offline --compare-tests host/library/build.omg
omega build --offline --compare-tests consoles/genesis/build.omg
omega build --offline --build-dir build/genesis apps/genesis_probe/build.omg
~~~

## Execution contract

* `power` clears volatile state, sets the region pins and reads SSP and PC from the first eight bytes in big-endian order. `reset` restarts the processor and its cycle count while retaining board memory. Processor reset currently charges the four vector reads only. The board maps each CPU clock to seven [master ticks](../../runtime/machines/clocks.omg). External reset, prefetch and bus contention timing remain open.
* `run` stops on the first unimplemented instruction, privilege violation, alignment error or failed bus transfer. It returns the CPU result and retains the in-progress board state. Earlier transfers in a failed instruction may already have side effects. Restore a checkpoint before retrying. A zero instruction count does no work.
* The [bus](core/memory.omg) exposes backed ROM bytes in the first 4 MiB and mirrors 64 KiB of work RAM throughout 0xE00000–0xFFFFFF. Word transfers use the even byte as the high byte. Unbacked addresses stop. The board implements no speculative cartridge mirroring, mapper writes or save RAM.
* The two [three-button ports](core/ports.omg) expose active-low inputs. Set bits in `memory.io.ports[n].buttons` for pressed buttons. Bits 0 through 7 mean Up, Down, Left, Right, B, C, A and Start. Direction bits select output lines, including TH. An undriven TH reads high. The expansion port has no peripheral attached. Register reads duplicate the data byte across a word and writes use the lower lane. Serial I/O, six-button phases and electrical settling are unmodeled.
* A copied console plus its original cartridge is an in-memory checkpoint. [Tests](tests/board.omg) fork a guest after a branch, check isolation, resume it as separate steps, compare architectural results and verify a precise stop. A persistent save codec and whole-session replay remain open.

The [Mode 5 video ports](core/VDP.md) support register and video memory transfers and approximate beam status. Rendering, video DMA, Z80 and sound devices remain unimplemented. No gameplay or real-time throughput has been verified.
