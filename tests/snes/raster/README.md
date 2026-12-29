# Raster checks

Use [main.omg](main.omg) to measure the 32 color transitions in NovaSquirrel’s Mode 6 test. The [console comparison](../../../docs/snes/VERIFICATION.md#mode-6-console-comparison) includes input preparation, commands and measured values.

## Comparing two renderers

[scanlines/main.omg](scanlines/main.omg) runs without a cartridge. Each of 128 memory patterns exercises all 256 values of BGMODE. The generator varies scroll, affine registers, mosaic, screen enables, windows, color math and scanline number. It prepares sprites for each line and draws at full brightness. It emits consecutive little-endian BGR555 words without headers, 256 or 512 per row.

Run from the repository root before and after a renderer change, keeping the generator fixed.

```sh
omega build --offline --build-dir build/scanlines tests/snes/raster/scanlines/build.omg
build/scanlines/omega-program >build/before.bin
# After the change
omega build --offline --build-dir build/scanlines tests/snes/raster/scanlines/build.omg
build/scanlines/omega-program >build/after.bin
cmp build/before.bin build/after.bin
shasum -a 256 build/after.bin
```

The renderer at `dbbad3a` produced 27,244,544 bytes with SHA-256 `84dec84a7f2ba3d93941e2d736c82ed6b9067c59d81e2473a0872da6540a35a7`. This tests output stability across implementations. The generated states can include register combinations that never occur in a game. For accuracy changes, investigate the differences against independent evidence.

## Controller tapes

| Tape | Target |
| --- | --- |
| [electronics.sgc](electronics.sgc) | [SNES Test Program](../../../docs/snes/VERIFICATION.md#object-limits-and-electronics-test) |
| [mana.sgc](mana.sgc) | [Secret of Mana name entry and story](../../../docs/snes/VERIFICATION.md#wide-game-pictures) |
| [tutorial.sgc](tutorial.sgc) | [Tetris Attack tutorial](../../../docs/snes/VERIFICATION.md#offset-per-tile) |
| [scenario.sgc](scenario.sgc) | [Romance of the Three Kingdoms II map](../../../docs/snes/VERIFICATION.md#direct-color-and-mode-7) |
