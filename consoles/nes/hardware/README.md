# NES-001 Physical Hardware Models

Migrated from `CathedralOS/GameCom` (`physical/` at commit `5ee1c18`), retaining the self-contained electrical, pinout, and NTSC composite signal models with zero host or external Fabrica pin dependencies:

- [cartridge.omg](cartridge.omg) — NES-001 72-pin cartridge edge connector geometry, contact pads, and net map.
- [mask_rom.omg](mask_rom.omg) — JEDEC DIP-28 mask ROM pinout for NROM PRG and CHR chips.
- [motherboard.omg](motherboard.omg) — NES-CPU-07 component footprints and cartridge-contact motherboard endpoints.
- [nrom.omg](nrom.omg) — Pin-level NROM board assembly and socket-table verification against `nostalgia_nes_core`.
- [composite.omg](composite.omg) — RP2C02G 12-phase NTSC composite video millivolt encoder.
- [receiver.omg](receiver.omg) — Independent NTSC composite millivolt sync-lock and YUV-to-RGB decoder.

The current [PCB and CAD package](eda) feeds the [NES-001 workbench](../../../apps/workbench/nes001). The [signal harness](../../../tests/nes/physical) keeps its historical Fabrica pins separate.
