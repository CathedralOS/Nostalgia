# Dreamcast implementation sources

Original Omega integration for Nostalgia. The CPU implementation lives in [Silicon](https://github.com/CathedralOS/Silicon/pull/30).

- [IP.BIN layout](https://dreamcast.wiki/IP.BIN) gives the hardware identifier and bootstrap filename fields.
- [Boot process](https://dreamcast.wiki/Boot_process) describes RAM placement and execution of the initial program.
- [System memory map](https://mc.pp.se/dc/memory.html) lists Area 3 and the 16 MiB main RAM size.
- [KallistiOS address space](https://kos-docs.dreamcast.wiki/group__memory.html) describes SH7750 region aliases.

Tests use synthetic instruction bytes and metadata. No game code or system firmware is included.