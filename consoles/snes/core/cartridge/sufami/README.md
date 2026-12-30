# Sufami Turbo

[driver.omg](driver.omg) connects the base ROM, two game ROMs and two independent SRAMs to [the PT-923 decoder](../../../hardware/sufami.omg). [layout.omg](layout.omg) identifies each image and locates its data. The base supplies the reset and interrupt vectors. The original BIOS checks the sockets, handles its own menu and dispatches into slot A.

The headless input is the 256 KiB BIOS, then zero to two complete game images in socket order, concatenated without padding. Each component may have its own 512-byte copier prefix. The parser also recognizes the older arrangement with BIOS and game areas spaced 1 MiB apart. A game on its own is incomplete even if it contains plausible console vectors.

```sh
cat "$BIOS" "$GAME_A" "$GAME_B" | build/engine/omega-program 800 --verify > build/link.ppm
build/catalog/omega-program "$GAME_ARCHIVE" 1600 "$BIOS_ARCHIVE"
```

The catalog accepts a BIOS archive as the third argument when probing a standalone mini-cartridge. Omit it when testing the base alone or an image that already includes a BIOS. No ROMs are distributed.

## Address decoding

The adapter selects the base in banks $00–1F, A in $20–3F, B in $40–5F and the two save chips in $60–6F and $70–7F. The console supplies /ROMSEL, so system registers, WRAM and the $7E–7F banks still take precedence. A23 and A15 are absent from the adapter connector. A read at $70:0000 reaches the same save byte as $F0:8000. A missing game or unpopulated SRAM leaves the data bus undriven.

The ROM size at header offset $36 counts 128 KiB units. The model uses offset $37 in 2 KiB units for installed save capacity. Each socket owns a 128 KiB range of the checkpoint's save array. The physical chip capacity and partially decoded aliases need measurements. See the [Fullsnes Sufami Turbo hardware and header tables](https://patrickjohnston.org/ASM/ROM%20data/snestek.htm) and [ares PT-923 mapping](https://github.com/ares-emulator/ares/blob/master/mia/Database/Super%20Famicom%20Boards.bml#L9-L21).
