# `disc/zstd` — RFC 8878 Zstandard Decoder Sub-Stages

Zero-allocation, statically crash-free (`reaches none`) Zstandard decoder stages orchestrated by [`../zstd.omg`](../zstd.omg).

| File | Responsibility |
| --- | --- |
| [`tables.omg`](tables.omg) | Static RFC 8878 predefined LL/OF/ML FSE distributions, baseline/extra-bits lookup tables, shared `ZstdDecoderState` / `FseEntry` / `HuffmanEntry`, and XXH64 checksum. |
| [`fse.omg`](fse.omg) | Forward & reverse LSB-first bitstream readers, FSE NCount header parser, FSE DTable builder, and Predefined/RLE/Compressed FSE table loaders. |
| [`huffman.omg`](huffman.omg) | Direct 4-bit & FSE-compressed Huffman weight decoding, canonical Huffman DTable construction, and Raw/RLE/1-stream/4-stream/Treeless literals decompression. |
| [`sequences.omg`](sequences.omg) | Sequence section decoding, FSE mode loading, RFC 8878 repeat-offset `[1, 4, 8]` state machine, and overlapping LZ77 window match copy. |
