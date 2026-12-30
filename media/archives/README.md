# `media/archives/` (`nostalgia_media_archives`)

Pure-Omega (`reaches none`), zero-dependency archive decompression and ZIP32 container inspection package shared across Nostalgia media loaders and host tools.

## Modules

- `deflate.omg` — Canonical RFC 1951 raw DEFLATE inflater (`inflate_raw`, `inflate_raw_exact`) with 9-bit fast Huffman lookup + canonical 10..15-bit fallback, plus RFC 1950 Zlib framing (`inflate_zlib`, `compute_adler32`). Supports both exact-size ZIP payloads and CHD raw deflate blocks with trailing bytes.
- `zip.omg` — Canonical single-disk ZIP32 archive scanner and extractor (`parse_eocd`, `read_central_entry`, `find_member_exact`, `find_member_by_extension`, `find_member_by_extensions`, `extract_entry`, `extract_member_exact`, `extract_member_by_extension`), IEEE 802.3 CRC-32 (`update_crc32`, `compute_crc32`), and static header slice domains (`ZipEocdSlice`, `ZipLocalHeaderSlice`, `ZipCentralHeaderSlice`).
- `tests.omg` — `Psi == Native` compare-test suite (`MediaArchivesTests::run`) covering stored/fixed/dynamic DEFLATE, LZ77 overlapping back-references, Zlib headers & Adler-32 verification, stored & deflated ZIP32 archives, ambiguity handling, and malformed/truncated input rejection.

## Verification

```sh
$OMEGA --compare-tests media/archives/build.omg
```
