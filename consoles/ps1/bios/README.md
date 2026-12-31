# PlayStation 1 Clean-Room BIOS (`NostalgiaBIOS 3.0`)

`consoles/ps1/bios/openbios.bin` is **NostalgiaBIOS 3.0**, a clean-room PlayStation 1 BIOS based on MIT-licensed [PCSX-Redux OpenBIOS](https://github.com/pcsx-redux/nugget/tree/7d5ee48/openbios) with Nostalgia's region-adaptive boot, KROM font layout and System Shell.

## Key Features
1. **Universal Region-Adaptive Auto-Switching (`SCEA` / `SCEE` / `SCEI`)**:
   - Queries real CD-ROM hardware (`Getstat` + `GetID`) at boot to detect `SCEA` (NTSC-U 60 Hz), `SCEE` (PAL 50 Hz), or `SCEI` (NTSC-J 60 Hz) and configures `GP1(08h)` video mode + horizontal/vertical display ranges automatically.
   - Publishes `"System ROM Version 3.0 Nostalgia"` at `0xBFC7_FF32` and a universal region byte at `0xBFC7_FF52` dynamically reflected by `consoles/ps1/core` to `'A'`/`'E'`/`'J'` matching the inserted disc.
2. **Fast-Boot (~8 frames) + Clean-Room Nostalgia System Shell**:
   - When a licensed game disc is seated (and `SELECT` is not held), skips the multi-second intro animation, hands off exact post-shell hardware state (SPU reverb preset, GTE `CTC2` projection regs, `GP1(03h)` display on, clean DMA/SIO0/CD-ROM IRQs), and boots `SYSTEM.CNF` immediately.
   - When booted with **no disc**, **lid open**, an **Audio CD**, or **`SELECT` held**, launches the original clean-room MIPS R3000A **Nostalgia System Shell** (`nostalgiabios/nostalgia_shell/`) on real PS1 GPU/SPU/SIO0 hardware:
     - **Memory Card Manager** (Slot 1 & Slot 2 hardware SIO0 browser, Delete, Format)
     - **CD-DA Audio Player** (TOC browser, Play/Pause/Stop/Skip, live `GetlocP` timecode, real SPU CD-DA output)
     - **Hot-Insert Auto-Boot** when a game disc is inserted and the lid is closed.
3. **Shift-JIS `KROM` + ASCII Font Atlas**:
   - `0xBFC6_4000..0xBFC6_5FFF`: Clean-room CC0 8×15 ASCII KROM table.
   - `0xBFC6_6000..0xBFC7_F8DC`: Public-Domain Shinonome 15×15 JIS X 0208 KROM atlas with `Krom2RawAdd` (`A0:AB`) / `Krom2Offset` (`A0:AC`).
4. **Low-RAM Kernel ABI Pinning**:
   - `exceptionHandler` pinned at `0x0000_0C80`, null-pointer zero bands (`0x6EC..0xC80`, `0x140C`), exception stack covering `0x79F8..0x7C00`, kernel heap at `0xA000_E000` (`ExCB`/`PCB`/`TCB`/`EvCB`/`FCB`), and `getConfiguration` instruction layout.

## Firmware image

The repository ships the [BIOS image](openbios.bin) and the
[System Shell sources](nostalgiabios/nostalgia_shell/). The shell Makefile
builds only the shell. The full BIOS generator has been removed.

The image uses OpenBIOS revision `7d5ee48`. Its SHA-256 is
`e008ad7be2662f51ece486deea9ca32c0d842ab1cc0f0e693803498ed79a4051`.

## Licensing & Provenance
- **OpenBIOS Kernel Base**: MIT License — see [LICENSE-OpenBIOS.txt](LICENSE-OpenBIOS.txt).
- **Shinonome 15×15 JIS X 0208 Font**: Public Domain — see [LICENSE-Shinonome.txt](LICENSE-Shinonome.txt).
- **Nostalgia System Shell & 8×8/8×15 ASCII Font**: MIT / CC0 (CathedralOS/Nostalgia).
- **Zero proprietary Sony BIOS code, assets, or trademarks are included.**
