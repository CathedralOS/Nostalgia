# Optical Disc Formats (`media/discs/formats/`)

Shared, statically crash-free (`reaches none`) optical container parsers consumed across all disc-based Nostalgia consoles:

- `wbfs.omg` — Wii Backup File System (`.wbfs`) sparse WLBA translation
- `nkit.omg` — GameCube & Wii NKit v1 (`.nkit.iso`) headers, shifted partition tables and plain Wii DATA partition bounds
- `cdrom.omg` — Red Book / Yellow Book / CD-ROM XA raw 2352-byte sector decoding (Mode 1, Mode 2 XA Form 1 & Form 2) and exact MSF ↔ LBA math (PS1, Dreamcast, PS2)
- `cue_bin.omg` — Multi-track `.cue` sheet parser (`FILE`, `TRACK`, `INDEX 00/01`, `PREGAP`) and single-BIN LBA resolver
- `gdi.omg` — Dreamcast GD-ROM `.gdi` track table parser (Low-Density + High-Density Track 3 @ LBA 45000) and LBA resolver
