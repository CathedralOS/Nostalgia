# Provenance: `media/cartridges`

Cartridge header detection, parsing, and pure-Omega ZIP32 decompression in `media/cartridges/` draw on battle-tested parsing rules from three sibling CathedralOS repositories:

- **iNES & NES 2.0 header rules (`ines.omg`)**:
  - Source: `CathedralOS/GameCom@5ee1c18` (`core/cartridge/ines.omg`)
  - Preserves legacy `Ni0330` dirty-trailer handling, NES 2.0 exponent-multiplier PRG/CHR size decoding, 12-bit mapper + 4-bit submapper extraction, battery/trainer flags, and PAL timing detection.
- **SNES header scoring & ZIP32/RFC 1951 deflate (`snes_header.omg`, `zip_reader.omg`)**:
  - Source: `CathedralOS/SuperGameCom@cd58b69` (`core/cartridge.omg`, `apps/host/zip.omg`, `apps/host/inflate.omg`, `apps/host/interleave.omg`)
  - Preserves 512-byte SMC copier header detection, LoROM/HiROM/ExHiROM checksum + reset opcode + interrupt handler scoring, IEEE 802.3 CRC-32, and pure-Omega stored + raw deflate ZIP32 extraction generalized to `.nes`/`.sfc`/`.smc`/`.gba` cartridges.
- **GBA header verification (`gba_header.omg`)**:
  - Source: `CathedralOS/Atlantis@df9997b` (`core/cartridge.omg`, `apps/desktop/library_scanner.omg`)
  - Validates the canonical 156-byte Nintendo logo, fixed byte `0x96` at `0xB2`, header complement checksum at `0xBD`, title (`0xA0..0xAB`), 4-byte game code (`0xAC..0xAF`), and 2-byte maker code (`0xB0..0xB1`).
