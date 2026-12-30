# Scanline renderer

Start at [raster.omg](raster.omg). Each visible line uses the main screen and, for high resolution or color math, the sub screen. The output stage applies brightness and stores 256 or 512 samples. This design samples register state at one time per line. It cannot resolve a change partway across the display.

| File | Responsibility |
| --- | --- |
| [objects.omg](objects.omg) | Select objects, fetch up to 34 tile rows and compose the next line in priority order |
| [tilemap.omg](tilemap.omg) | Address map pages and resolve per-column scroll |
| [tiles.omg](tiles.omg) | Fetch one background character row and apply tile attributes and priority |
| [indexed.omg](indexed.omg) | Compose unmasked indexed backgrounds one character row at a time |
| [planes.omg](planes.omg) | Unpack two, four or eight bitplanes for backgrounds and sprites |
| [scroll_tests.omg](scroll_tests.omg) | Check bitplanes, offset tables, screen masks and row boundaries |
| [affine.omg](affine.omg) | Transform Mode 7 coordinates and select either background |
| [windows.omg](windows.omg) | Decide layer masking and color window membership |
| [color.omg](color.omg) | Decode direct color, look up indexed color and combine the screens |
| [output.omg](output.omg) | Emit the two screen phases and keep a consistent row width across mode changes |
| [tests.omg](tests.omg) | Check sprite limits, tile priority, direct color and Mode 7 composition |

## Background rows

The [compositor](raster.omg) starts each screen with its enabled sprites. It visits each enabled background once and compares its samples against each screen’s existing priority. Main and sub use independent window enables. High resolution selects adjacent samples from the same character. Mode 7 uses its own affine lookup.

The [row decoder](planes.omg) expands one bit per pixel into the low bit of each byte of a 64-bit word. Shifting and combining these words produces eight color indices with the leftmost pixel in the low byte. A background row expires at the next eight-sample boundary in scrolled coordinates. Horizontal tile offsets preserve the fine scroll, and a flip changes the index within a row without moving its boundary.

For a narrow indexed layer with one-dot sampling and no effective mask, [indexed.omg](indexed.omg) clips each row to the remaining dots and paints its nonzero indices on the enabled screens. A disabled window or a constant window that hides nothing can use this path even when the screen mask bit is set. The decision is local to this scanline. Partial windows, mosaic blocks spanning multiple dots, direct color, Mode 7 and true high resolution use the dot compositor.

Narrow lines can skip sub-screen composition when color math has no enabled layers, the color window always suppresses math, or the second operand is fixed color. High resolution and pseudo-hires still need both screens. Sprite evaluation and STAT77 are independent of this decision.

At full brightness, [output.omg](output.omg) can store the narrow main screen directly when clipping is disabled and no dot can use color math. This includes a layer mask of zero, math suppressed everywhere and math confined to an empty color window. The [window check](windows.omg) keeps partial intervals on the mixer path, including a single dot at either end. Palette zero supplies the backdrop and direct-color samples keep their embedded RGB.

When color window effects are disabled and only the backdrop can participate in math, the output stage handles transparent samples separately. Opaque main samples use palette or direct color. The mixer computes the fallback for a transparent main and missing sub pixel once per row, preserving the different half-color rules for an explicit fixed operand and an absent sub pixel. A visible sub operand still uses the usual per-channel saturation and halving.

An empty row can skip directly to the boundary unless mosaic holds the source coordinate. Rows are local to a layer on one scanline. No decoded data survives to hide later VRAM writes. The [scanline comparison](../../../../../tests/snes/raster/README.md#comparing-two-renderers) exercises the entire path without a ROM.

## Object pipeline

[HBlank](raster.omg) finishes the current row, then [objects.omg](objects.omg) builds the next one. Line zero prepares the first visible row. Both screens use the same object pixels, each with its own enable and window. Brightness, transparent tile data and the screen masks cannot free fetch slots.

1. Walk OAM starting at zero, or at the object selected by OAMADD when rotation is enabled. Keep the first 32 matching objects. The next match sets STAT77 bit 6. An early status read checks only entries reached at two dots per object.
2. Fetch the selected objects in reverse order. Each consumes one slot per eight-pixel column that intersects the screen, up to 34. X = −256 consumes all its columns even though none display. A further request sets bit 7 at the next line boundary.
3. Fetch columns from screen left to right even with horizontal flip. Each opaque pixel replaces the previous one. This gives earlier OAM entries priority over later objects regardless of their background priority.

The two flags accumulate until the end of VBlank, when they clear if forced blank is off. STAT77 bit 4 retains the previous PPU1 bus value. See [Anomie's object rules](https://wiki.superfamicom.org/sprites), the [register descriptions](https://wiki.superfamicom.org/registers), [Fullsnes STAT77 timing](https://problemkaputt.de/fullsnes.htm) and the [diagnostic results](../../../../../docs/snes/VERIFICATION.md#object-limits-and-electronics-test). The scanline model samples OAM and VRAM together. It cannot yet reproduce writes between individual fetches or interrupted evaluation.

### Interlaced objects

[SETINI bit 1](https://wiki.superfamicom.org/registers#SETINI) selects alternate sprite rows in every background mode. At HBlank, wrap the distance from OAM Y modulo 256. With OBJ interlace enabled, double that distance and add the low bit of the field count, the same bit reported through [STAT78](../../clock/counters.omg). Thus an 8×8 object occupies four lines per field. Its first line fetches source row 0 or 1, or row 7 or 6 with vertical flip. Partial STAT77 reads and full selection use the same height test even with the display disconnected.

For OBSEL sizes 6 and 7, the small object uses a 16×16 source under OBJ interlace, giving eight lines per field. The large 32×64 object in size 6 still flips its two square halves separately. The small-object behavior follows [ares OAM](https://github.com/ares-emulator/ares/blob/master/ares/sfc/ppu/oam.cpp#L51-L69) and [bsnes](https://github.com/bsnes-emu/bsnes/blob/master/bsnes/sfc/ppu-fast/object.cpp#L15-L57). The [ares fetch path](https://github.com/ares-emulator/ares/blob/master/ares/sfc/ppu/object.cpp#L99-L115) and [SNESdev errata](https://snes.nesdev.org/wiki/Errata) describe the mirror boundaries. These are implementation comparisons and documentation. The [row tests](tests.omg) and [mid-line restore test](../../../tests/tests.omg) use synthetic patterns.

Screen interlace (SETINI bit 0) is independent. Output remains one field at a time. Interlaced video timing, high-resolution background row selection and mid-line SETINI changes still need work.

## Overscan

[SETINI bit 2](https://wiki.superfamicom.org/registers#SETINI) extends active display through line 239. [Timing](../../clock/timing.omg) tests it at each line boundary from 225 to 240 until VBlank starts. That edge sets HVBJOY bit 7, raises RDNMI, schedules the automatic pad reader and stops line HDMA. A write after blanking begins cannot generate a second edge in the same field.

The raster holds up to 239 rows. [Replay](../../../lab/replay.omg) compares the active height and every active pixel. [The monitor view](../../board.omg) keeps 224 rows centered, starting at line 9 for a full overscan field. The cable model still uses its 224-line sync timing. Changes within the first clocks of a line and analog sync during mode changes need measurement.

## Offset per tile

Modes 2 and 4 use the BG3 map for scroll words. Each layer keeps its normal scroll through its first, possibly partial, eight-pixel column. The next column uses the first word at BG3's own scroll position. Bits 13 and 14 enable replacement for BG1 and BG2 independently. Horizontal words preserve the layer's fine scroll.

Mode 2 reads horizontal and vertical words eight rows of pixels apart. The second address can fall on a different screen or share the first word with 16-pixel tiles. Mode 4 uses one word with bit 15 selecting the vertical axis. See the [Mesen hardware test follow-up](https://github.com/nesdev-org/MesenCE/pull/56), [bsnes address calculation](https://github.com/bsnes-emu/bsnes/blob/master/bsnes/sfc/ppu-fast/background.cpp) and [verification](../../../../../docs/snes/VERIFICATION.md#offset-per-tile).

## High resolution

Modes 5 and 6 use pairs of adjacent characters per map entry. Tile widths are always 16 samples, with height selected independently. Horizontal scroll counts pairs of samples. Mode 5 supports four-plane BG1 and two-plane BG2. Mode 6 has just four-plane BG1, with offsets from BG3. It skips the first 16-sample column and advances the BG3 map once per column even with tall BG3 tiles. See [the hardware report](https://github.com/bsnes-emu/bsnes/issues/384) and [the measured edges](../../../../../docs/snes/VERIFICATION.md#mode-6-console-comparison).

Each pair contains a sub-screen sample followed by a main-screen sample. SETINI bit 3 enables this sequence for ordinary backgrounds too, using one source coordinate for both screens. Object and window coordinates still count pairs. The [color stage](color.omg) uses the previous main pixel's math controls for the even sample, following the [ares DAC model](https://github.com/ares-emulator/ares/blob/master/ares/sfc/ppu/dac.cpp). Black at the first even sample is a working assumption. Precise color window timing, mosaic and interlace need hardware checks.

If the first wide scanline occurs partway through the field, [output.omg](output.omg) duplicates earlier pixels in place from right to left and bottom to top. Later narrow scanlines emit pairs of identical colors until the next field. [Replay](../../../lab/replay.omg) checks the width and all samples, including overscan.

## Mode 1 priority

The compositor starts with sprites, then replaces a pixel only when a background has strictly higher priority. Sprite ranks are 3, 6, 9 and 12. Low BG3 tiles stay behind every sprite. High BG3 tiles normally beat only the lowest sprite priority. Setting [BGMODE bit 3](https://wiki.superfamicom.org/registers#BGMODE) raises the high tiles to rank 13, above all four sprite priorities. Transparent pixels never replace a sprite.

## Pixel format

A zero sample is transparent. Bits 0–7 hold the color number, 8–15 the priority and 16–20 the one-hot layer. Priority comparisons mask out all other bits. Bits 21–35 carry the resolved RGB555 value for direct color. This value is nonzero whenever the original eight-bit color number is nonzero. Transparency must be decided before inserting the tile palette bits.

With CGWSEL bit 0 set, BG1 in Modes 3 and 4 combines the eight planes with three tile attributes. Mode 7 BG1 uses the eight-bit pixel with no extra attributes. Color math accepts direct or indexed samples on either screen. See [Fullsnes, direct color mode](https://patrickjohnston.org/ASM/ROM%20data/snestek.htm) and the [bsnes color conversion](https://github.com/bsnes-emu/bsnes/blob/master/bsnes/sfc/ppu-fast/line.cpp#L124-L131).

## Mode 7 extension

The [Mode 7 loop](raster.omg) prepares the two [affine axes](affine.omg) for each enabled layer at its vertically mosaiced source row. Each origin term retains its separate product truncation. Horizontal flip shifts the origin to dot 255 and negates both steps. The sampler applies horizontal mosaic before multiplying by the steps and keeps eight fractional bits until the final shift. Each screen still evaluates its window and priority at the output dot. No transform survives a scanline boundary.

SETINI bit 6 enables BG2. It shares BG1's transform and interprets the top bit of each texel as priority. Both $00 and $80 are transparent for BG2. Its low priority sits below all objects and its high priority sits between object priorities 1 and 2. BG1 stays between object priorities 0 and 1. The [bsnes priority table](https://github.com/bsnes-emu/bsnes/blob/master/bsnes/sfc/ppu-fast/io.cpp#L631-L647) and [Mode 7 implementation](https://github.com/bsnes-emu/bsnes/blob/master/bsnes/sfc/ppu-fast/mode7.cpp#L40-L55) give a second implementation to compare. See [verification](../../../../../docs/snes/VERIFICATION.md#direct-color-and-mode-7) for a hardware diagnostic and two game observations.
