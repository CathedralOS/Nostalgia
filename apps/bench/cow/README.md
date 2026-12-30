# `apps/bench/cow/` — Shared Read-Only Boot Template & CoW Pool

Room entry point: [`cow_pool.omg`](cow_pool.omg)

Single-pass retail GameCube disc extraction (`.iso`, `.gcm`, `.rvz`, `.wia`) into one immutable `STLCOW01` read-only boot template shared across all 64 concurrent console instances, plus per-instance private MEM1 hydration and architectural FNV-1a checksumming.

| File | Responsibility |
| --- | --- |
| [`cow_pool.omg`](cow_pool.omg) | `STLCOW01` immutable boot template codec, synthetic Gekko DOL builder, sparse MEM1 hydration, FNV-1a checksum, and bounded file I/O. |
| [`disc_template.omg`](disc_template.omg) | Single-pass retail disc loader extracting the `0x440` header, `bi2.bin`, `FST`, and `main.dol` once into the shared template. |
| [Shared disc reader](../../../host/discs/discs.omg) | Random-access virtual disc reader supporting raw ISO/GCM and Zstd-compressed RVZ/WIA images with last-chunk caching. |
