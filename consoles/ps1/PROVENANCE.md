# Provenance: `consoles/ps1`

- **Source repository:** `CathedralOS/Yaroze`
- **Source commit:** `342ab89`
- **Source paths:**
  - `core/` (`console.omg`, `memory_map.omg`, `bits.omg`, `bios_hle.omg`, `gte.omg`, `gpu.omg`, `gpu/`, `spu.omg`, `spu/`, `cdrom.omg`, `cdrom/`, `dma.omg`, `dma_transfer.omg`, `mdec.omg`, `timers.omg`, `interrupts.omg`, `sio0.omg`, `sio1.omg`, `iso9660.omg`, `peripherals.omg`, `tests.omg`)
  - `lab/` (`world.omg`, `topology.omg`, `peripherals.omg`, `physical_events.omg`, `tas_engine.omg`, `movie_codec.omg`, `tests.omg`, `tapes/*.ytas`)
  - `tas/` (`*.ytas`, `README.md`)
  - `apps/desktop/savestate.omg` (freestanding `QuickSaveRegs`/`QuickSaveRam` full-console snapshot moved into `consoles/ps1/state/savestate.omg`)
  - `bios/` (`openbios.bin`, `LICENSE-OpenBIOS.txt` — MIT-licensed OpenBIOS)
  - `fabrica/` (migrated into `consoles/ps1/hardware/` and `apps/workbench/scph1001/`)
- **Migration notes:**
  - Core console package renamed from `yaroze_core` + `yaroze_lab` into unified `nostalgia_console_ps1` (`consoles/ps1/build.omg`), honoring Nostalgia's uniform console exterior (`console.omg`, `core/`, `state/`, `hardware/`, `tests/`).
  - `Silicon` dependencies re-anchored to `../../../Silicon/{core, memory, execution, interconnects, processors/mips}` — pure MIPS I COP2 GTE silicon (`gte.omg`, `gte/{state,arithmetic,transform}.omg`) and `MipsTier2GtePack` live in `Silicon/processors/mips/`, while `consoles/ps1/core/io/gte.omg` wraps it strictly for the non-canonical HD-only PGXP presentation cache, and PS1 MMIO snapshots/watchpoints are configured on the board side in `consoles/ps1/core/console.omg`.
  - Strictly freestanding (`reaches none`, zero `crashes?`, zero `Unsafe`), passing 100% Psi == native `--compare-tests`.
