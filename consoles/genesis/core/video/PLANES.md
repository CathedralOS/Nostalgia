# Mode 5 background scanlines

[planes.omg](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/planes.omg) renders a row from an immutable VDP snapshot into
caller-owned storage. It does not advance a clock, read a VDP port, update
a latch or request an interrupt. A host or diagnostic can reuse the same
line buffer for every visible row.

```omega
use {silicon_vdp16}/planes.omg;

mutable row: |planes|::Line;
let status: |planes|::Status = |planes|::scanline(@g.memory.vdp, g.memory.io.pal, y, @mutable row);
```

| Status | Meaning |
| --- | --- |
| `Ready` | The visible width is 256 pixels in H32 or 320 in H40. |
| `Blank` | Display disabled in Mode 5 or before mode selection. Pixels contain the backdrop or startup black, respectively. |
| `Outside` | The requested row lies outside the visible height of 224 lines or 240 in 30-row mode. |
| `Unsupported` | The registers select a different video mode, an unsupported interlace setting or an invalid plane size. |

With the display off and both M4 (register 0 bit 2) and M5
(register 1 bit 2) clear, return black even if CRAM holds color.
This follows the Mega Drive [palette selection](https://github.com/ekeeke/Genesis-Plus-GX/blob/5d0164bc3f6795c84bc1f0035554743d14604acc/core/vdp_render.c#L1057-L1087)
and [disabled display](https://github.com/ekeeke/Genesis-Plus-GX/blob/5d0164bc3f6795c84bc1f0035554743d14604acc/core/vdp_render.c#L4902-L4921)
in Genesis Plus GX. It leaves Mode 4 and an enabled display without
Mode 5 unsupported.

Use `row.pixels[0..row.width]` for the visible results. Unused entries are
cleared on every call. Outside and unsupported rows have width zero.
The pixel's `index` selects a 6-bit CRAM address, `color` contains the
display word, `source` identifies A, B, Window or Backdrop, and `high` records
the winning tile's priority for later sprite composition. No RGB conversion,
analog color response or palette output reduction is applied.

Register 12 bit 3 enables shadow/highlight. Each BGR nibble normally
retains the even CRAM level from 0 to 14. On active pixels with both
tile priorities low, halve each level. A transparent high-priority tile
still suppresses shadow. The [sprite compositor](SPRITES.md) can change
the result. See [Genesis Plus GX plane priorities](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_render.c#L711-L733)
and [component levels](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_render.c#L960-L974).

## Addressing and composition

Register 12 bit 0 (RS1) selects 32 or 40 columns independently of
the [dot clock source](https://gendev.spritesmind.net/forum/viewtopic.php?start=75&t=1357)
in bit 7 (RS0). The digital row uses the selected tile and sprite
budgets even with a nonstandard clock combination. The board uses
[3360 master ticks per line](VDP.md#timing-and-limits) for internal
H40 and approximates external H32 at 3420.

Each draw step decodes one row from each contributing tile. These rows
are valid until the earlier of the two tile edges or the right window
boundary. The window on the left ends on an unscrolled tile edge.
The 16-pixel vertical scroll and repeat boundaries also fall on tile
edges in the corresponding plane. Within this span each pixel still
resolves transparency, priority and color independently. No decoded
data is retained across scanlines.

* Register 16 selects the common dimensions of the two planes. Each axis
  supports 32, 64 or 128 tiles. After wrapping each coordinate, the VDP
  limits the table offset to 4,096 words before adding the base, following
  [BlastEm's scroll table addressing](https://github.com/libretro/blastem/blob/master/vdp.c#L1108-L1125).
  A 64×128 layout repeats after 64 tile rows. Both 128×64 and 128×128
  repeat after 32 rows. Horizontal encoding 2 remains unsupported.
  Vertically, bits 5 and 4 of register 16 control bits 9 and 8 of
  the scrolled Y coordinate independently. This gives the
  [pixel masks](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L132-L135)
  `$0FF`, `$1FF`, `$2FF` and `$3FF`. Code 2 therefore maps Y=256
  to zero and Y=768 to 512 before the name table limit applies.
  With 64 columns, that limit aliases the latter to row zero as well.
* Registers 2 and 4 select the A and B name tables. An entry selects one of
  2,048 patterns, horizontal and vertical flips, one of four palettes and
  priority. Pattern rows contain two big-endian words. The leftmost pixel
  occupies the high nibble of the first word.
* Horizontal scroll comes from the register 13 table, alternating A and B
  words. Register 11 selects one pair per screen, eight repeating pairs,
  one pair per eight-line group or one pair per line. Increasing the value
  moves the picture right. Increasing vertical scroll moves it up.
* In two-cell vertical mode, VSRAM selects a pair for every 16 pixels after
  the fine horizontal offset. The partial pair on the left uses zero in H32
  or the AND of the final two VSRAM words in H40.
* The window uses register 3 and a fixed 32-cell or 64-cell stride in H32
  or H40. The horizontal and vertical splits in registers 17 and 18 select
  the window if either matches. The window replaces A, including transparent
  pixels. At a left window edge, fine scrolling can repeat part of the
  first visible A pair.
* Color nibble zero is transparent before priority comparison. Among opaque
  pixels, high priority wins and A or Window wins ties with B. Register 7
  supplies the backdrop. Register 0 bit 5 blanks the first eight pixels.

This snapshot excludes sprites, borders, raster changes during a line and
video output timing. Rendering every row from an end-of-frame snapshot
cannot recover earlier register or memory changes. The [synthetic tests](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/tests/planes.omg)
verify digital pixel values without a cartridge or display.

## Vertical scroll during raster execution

In whole-plane mode the [VDP](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/vdp.omg) latches the first two VSRAM
words before active display. This lets a horizontal interrupt prepare
the next line while the current line still uses its original offsets.
The CPU sees the live VSRAM words. At the line boundary the VDP keeps
the completed pair for the [raster](../../raster.omg), even if the
next fetch occurs on the same tick. Both pairs survive a pause in
execution, including a pause between a write and the line boundary.
The headless path advances the same state.

The timing estimate follows BlastEm's [H40 slot 165](https://github.com/libretro/blastem/blob/master/vdp.c#L2690-L2698)
and [H32 slot 243](https://github.com/libretro/blastem/blob/master/vdp.c#L2966-L2976).
With our [H counter origin](VDP.md#timing-and-limits) these are ticks
0 and 500 respectively. The exact hardware fetch edge still needs
measurement. VSRAM fills advance up to a fetch before the latch is
sampled. For CPU writes the display observes the [FIFO](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/fifo.omg)
transfer slot. The first change due after the fetch preserves both
earlier words. Later queued changes cannot overtake that word.
For example, if a long write on an active H32 line uses slots 230
and 510, only the first word has arrived by tick 500. See the
[FIFO test](../../tests/fifo.omg) and the [OutRun and Top Gear 2
captures](../../../../apps/genesis_probe/compatibility.md#outrun-and-top-gear-2).

The standalone plane and sprite snapshot APIs still use current
VSRAM. Two-cell scrolling still reads individual columns from the
row snapshot. Mid-line changes to that mode and per-column fetch
timing are outside this approximation.

## References

Sega's [Genesis Software Manual](https://nemesis.hacking-cult.org/MegaDrive/Documentation/GenesisSoftwareManual.pdf#page=49)
describes the scrolling planes and [window priority and edge artifact](https://nemesis.hacking-cult.org/MegaDrive/Documentation/GenesisSoftwareManual.pdf#page=57).
Plutiedev documents the [register layout and supported plane sizes](https://plutiedev.com/vdp-registers)
and [tile and palette encoding](https://plutiedev.com/tiles-and-palettes).
The unusual [scroll row masks](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_ctrl.c#L132)
and [partial two-cell columns](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_render.c#L1682-L1810)
follow Genesis Plus GX as secondary implementation evidence. These tests
do not constitute a comparison with hardware captures.
