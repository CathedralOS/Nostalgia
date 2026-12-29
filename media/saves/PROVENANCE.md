# Provenance: `media/saves`

- **GameCube Memory Card `.raw` / `.gci` codec (`memcard.omg`)**:
  - Source: `CathedralOS/Starlet@14a1e41` (`apps/desktop/memcard/codec.omg` and `apps/desktop/memcard/memcard.omg`)
  - Extracted into a pure `reaches none` media package free of host/desktop dependencies while preserving 100% binary compatibility with authentic Nintendo `MC_CHECKSUM`, mirrored directory/FAT blocks, `.raw` formatting, `.gci` header/block layouts, and FAT chain validation.
- **Battery save integrity envelope (`battery.omg`)**:
  - Original Nostalgia Phase 0 implementation providing deterministic 64-bit FNV-1a digests, SRAM/EEPROM/Flash/FRAM metadata, and power-loss-safe A/B atomic `NSAV` envelopes.
