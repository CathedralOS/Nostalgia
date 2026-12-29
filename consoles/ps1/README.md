# PlayStation 1 (`consoles/ps1`)

Pure, crash-free (`reaches none`, zero `Unsafe`) PlayStation 1 (SCPH-1001 / PU-8) console core, physical peripheral lab, savestate snapshot codec, and Fabrica hardware package migrated from `CathedralOS/Yaroze`.

## Layout

- `console.omg`: Top-level `Ps1Console<'mem>` assembly — MIPS R3000A (`Silicon/processors/mips`) + Tier 1 SMC-guarded fast-chain cache, COP0, COP2 GTE, memory map, physical lid/disc/memcard/controller/link-cable hooks, and `"PS-X EXE"` sideloading.
- `core/`: Cycle-accurate PS1 hardware subsystems (`memory_map`, `gte`, `gpu/{vram,rasterizer}`, `spu/{adpcm,reverb}`, `cdrom/{sector,sbi}`, `mdec`, `dma`, `dma_transfer`, `timers`, `interrupts`, `sio0`, `sio1`, `iso9660`, `bios_hle`, `peripherals`, `bits`).
- `state/`: Full-console savestate snapshot (`savestate.omg` — `QuickSaveRegs` + 3.5 MiB `QuickSaveRam`), multi-console physical lab topology (`world.omg`, `topology.omg`, `peripherals.omg`, `physical_events.omg`), and deterministic `.ytas` TAS engine & binary codec (`tas_engine.omg`, `movie_codec.omg`).
- `bios/`: MIT-licensed OpenBIOS (`openbios.bin` + `LICENSE-OpenBIOS.txt`). Proprietary Sony BIOS images are never committed.
- `tapes/`: Verified deterministic `.ytas` regression tapes covering cold boot, memory card manager, 480i interlaced audio, multi-disc live lid swap, PAL 50 Hz, and physical hot-unplug scenarios.
- `hardware/`: Separate `nostalgia_console_ps1_hardware` package (4-layer PU-8 PCB, KSM-440ACM optical drive, AV Multi-Out cables, `.fab` RTL, Fabrica `#82` STEP AP214 / 3MF / SVG Blueprint / KiCad 8 / JLCPCB Gerbers, and sculpted SCPH-1001 3D PBR CAD meshes).
- `tests/`: Psi + native `--compare-tests` suites (`core_tests.omg`, `lab_tests.omg`).
