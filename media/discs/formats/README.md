# `disc/formats` — Container Format Parsers

Specialized optical container parsers consumed by [`../disc.omg`](../disc.omg) and [`../probe/`](../probe/README.md).

| File | Responsibility |
| --- | --- |
| [`wbfs.omg`](wbfs.omg) | Wii Backup File System (`.wbfs`) header geometry, disc slot table, big-endian `u16` WLBA table lookup, and sparse virtual-to-physical cluster translation. |
| [`nkit.omg`](nkit.omg) | NKit v1 (`.nkit.iso`) metadata block (`0x0200` `NKIT` magic, CRC32, original disc size), Wii Partition Info Table (`0x0004_0000`) with compacted offset detection, and Wii partition header (`0x02C0`) summary. |
