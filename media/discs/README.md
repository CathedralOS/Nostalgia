# `starlet_disc` — GameCube & Wii Optical Disc Container Package

Pure-Omega, statically crash-free (`reaches none`), zero-heap-allocation parser and decompressor for Nintendo GameCube and Wii disc images.

## Directory Layout & Entry Points

| Path | Responsibility |
| --- | --- |
| [`disc.omg`](disc.omg) | **Package entry point**: container magic detection (`detect_disc_format`, `detect_disc_container`), unified header inspection (`inspect_disc_header`), `DiscFormat`, `DiscContainerKind`, and `DiscHeaderInfo`. |
| [`iso.omg`](iso.omg) | Raw `.gcm` / `.iso` boot header (`0x0000..0x0440`), `bi2.bin` (`0x0440..0x2440`), `apploader` header (`0x2440..0x2460`), proved-bounds integer readers, and FST path lookup (`find_fst_path`). |
| [`formats/`](formats/README.md) | Optical container format parsers: [`wbfs.omg`](formats/wbfs.omg) (Wii Backup File System sparse LBA) and [`nkit.omg`](formats/nkit.omg) (NKit v1 header & Wii partition table). |
| [`rvz.omg`](rvz.omg) | **RVZ/WIA entry point**: Dolphin RVZ v1 / WIA v1 container headers, random-access chunk lookup, and None/Purge/Zstd chunk decode. |
| [`rvz/`](rvz/README.md) | RVZ/WIA cryptographic & PRNG helpers: [`lfg.omg`](rvz/lfg.omg) (SHA-1, Lagged Fibonacci PRNG `k=521, j=32`, RVZ chunk unpacking, WIA Purge). |
| [`zstd.omg`](zstd.omg) | **Zstandard entry point**: RFC 8878 frame header parser (`0xFD2F_B528` + skippable frames), block loop, XXH64 verification, and `zstd_decompress_frame` / `zstd_decompress`. |
| [`zstd/`](zstd/README.md) | RFC 8878 Zstandard decoder rooms: [`tables.omg`](zstd/tables.omg), [`fse.omg`](zstd/fse.omg), [`huffman.omg`](zstd/huffman.omg), and [`sequences.omg`](zstd/sequences.omg). |
| [`probe/`](../../apps/disc_probe/README.md) | Standalone `starlet_disc_probe` CLI utility for inspecting real `.iso` / `.gcm` / `.nkit.iso` / `.wbfs` / `.rvz` / `.wia` images on disk. |
| [`tests.omg`](tests.omg) | Comprehensive Psi + Native (`omega build --compare-tests disc/build.omg`) verification suite. |
| [`build.omg`](build.omg) | Package build and test plan (`StarletDiscTests::run`). |

## Verification

```powershell
omega build --compare-tests disc/build.omg
omega build disc/probe/build.omg
```
