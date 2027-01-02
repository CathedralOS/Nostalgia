# PlayStation 1 (`consoles/ps1`)

Pure, crash-free (`reaches none`, zero `Unsafe`) PlayStation 1 (SCPH-1001 / PU-8) console core, physical peripheral lab, savestate snapshot codec, and Fabrica hardware package migrated from `CathedralOS/Yaroze`.

## CPU scheduling

Start at [console.omg](core/console.omg) for the standard cycle runner,
Tier 2 host dispatch and Chi handoff. They operate on the same
[board state](core/board.omg). Each slice processes due events and BIOS
traps before sampling interrupt lines and choosing a hardware deadline.
Chi flushes its pending state before entering a BIOS trap.

[Deadlines](core/scheduling/deadlines.omg) determine when the board must
synchronize and how long CPU polling can reuse an MMIO value.
The [Tier 1 chain](core/scheduling/chain.omg) runs and lifts cold blocks.
Its caller determines the retry limit, profiling and when a compiled PC
must return control to Tier 2 or Chi. Back in the runner, a hardware
deadline, DMA work, a due event or a newly armed SIO0 forces a sync.

## Geometry and rasterization

Start at [gte.omg](core/io/gte.omg) for COP2 register access and commands. Follow [transform](https://github.com/CathedralOS/Silicon/blob/main/processors/mips/gte/transform.omg) for vertex and lighting operations, [arithmetic](https://github.com/CathedralOS/Silicon/blob/main/processors/mips/gte/arithmetic.omg) for saturation and flags, and [state](https://github.com/CathedralOS/Silicon/blob/main/processors/mips/gte/state.omg) for the precision cache. The [GPU rasterizer](core/gpu/rasterizer.omg) draws triangles, rectangles and lines.

Follow [VRAM](core/gpu/vram.omg) for pixel blending, texture sampling and GP0 fill/copy decoding. [Access](core/gpu/vram/access.omg) wraps coordinates before checking the slice. [Transfers](core/gpu/vram/transfers.omg) stage each 16-word burst separately so overlapping copies see earlier writes.

## Display and video decoding

[Scanout](core/gpu/scanout.omg) walks the display window once per row. Keep the origin in VRAM words until the RGB24 path converts it to bytes. The same module handles frame hashing and EPX scaling.

Start at [MDEC](core/io/mdec.omg) for the command and DMA ports. Follow [coefficients](core/io/mdec/coefficients.omg) for run-length decoding, [transform](core/io/mdec/transform.omg) for zigzag order and IDCT, and [pixels](core/io/mdec/pixels.omg) for output packing. All depths share the same FIFO in [decoder state](core/io/mdec/decoder_state.omg).

## Layout

- `console.omg`: Top-level `Ps1Console<'mem>` assembly — MIPS R3000A (`Silicon/processors/mips`) + Tier 1 SMC-guarded fast-chain cache, COP0, COP2 GTE, memory map, physical lid/disc/memcard/controller/link-cable hooks, and `"PS-X EXE"` sideloading.
- `core/`: Cycle-accurate PS1 hardware subsystems organized by domain:
  - `console.omg` + `loader.omg` + `bios_hle.omg` + `bits.omg`
  - `bus/{memory_map,dma,dma_transfer,timers,interrupts}.omg`
  - `cdrom/{cdrom,commands,drive,disc_stream,iso9660,sbi,sector}.omg`
  - `gpu/{gpu,rasterizer,scanout,vram}.omg`
  - `io/{gte,mdec,sio0,sio1,peripherals}.omg`
  - `spu/{spu,adpcm,reverb}.omg`
- `state/`: Full-console savestate snapshot (`savestate.omg` — `QuickSaveRegs` + 3.5 MiB `QuickSaveRam`), multi-console physical lab topology (`world.omg`, `topology.omg`, `peripherals.omg`, `physical_events.omg`), and unified Nostalgia `NTAS0002` runtime bridge (`ntas_bridge.omg`, `tas_engine.omg`).
- `bios/`: MIT-licensed OpenBIOS (`openbios.bin` + `LICENSE-OpenBIOS.txt`). Proprietary Sony BIOS images are never committed.
- `tapes/`: Verified deterministic `NTAS0002` (`.ntas`) regression tapes covering cold boot, memory card manager, 480i interlaced audio, multi-disc live lid swap, PAL 50 Hz, and physical hot-unplug scenarios.
- `hardware/`: Separate `nostalgia_console_ps1_hardware` package (4-layer PU-8 PCB, KSM-440ACM optical drive, AV Multi-Out cables, `.fab` RTL, Fabrica `#82` STEP AP214 / 3MF / SVG Blueprint / KiCad 8 / bare-board Gerbers, and sculpted SCPH-1001 3D PBR CAD meshes).
- `tests/`: Psi + native `--compare-tests` suites (`core_tests.omg`, `lab_tests.omg`).
