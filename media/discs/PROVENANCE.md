# Provenance: `media/discs`

- **Source repository:** `CathedralOS/Starlet`
- **Source commit:** `14a1e41`
- **Source path:** `disc/` (`disc.omg`, `iso.omg`, `rvz.omg`, `zstd.omg`, `formats/{nkit,wbfs}.omg`, `rvz/lfg.omg`, `zstd/{tables,fse,huffman,sequences}.omg`, `probe/`, `tests.omg`)
- **Migration notes:**
  - Package renamed from `starlet_disc` to `nostalgia_media_discs`.
  - Standalone probe CLI renamed from `starlet_disc_probe` to `nostalgia_media_disc_probe` and placed at sibling directory `media/disc_probe/` (`Source::Path { location: "../discs" }`) to satisfy Omega's non-overlapping package source-root rule (`OverlappingSourceRoots`).
  - Preserves 100% of ISO, GCM, NKit v1, WBFS, WIA v1, RVZ v1, LFG PRNG, pure-Omega Zstd decompression, and probe functionality with zero `crashes?` and zero `Unsafe` in core codecs.
