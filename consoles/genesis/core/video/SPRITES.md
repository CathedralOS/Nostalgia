# Mode 5 sprite composition

[The sprite renderer](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/sprites.omg) accepts the same immutable VDP snapshot,
PAL flag and zero-based display row as the [plane renderer](PLANES.md).
The plane renderer writes the winning background pixels directly into the
sprite line through a compile-time output binding. Each active pixel starts
with sprite entry 255 before sprite evaluation. Neither API advances the
guest or changes VDP status. Reuse the output buffer across rows.

```omega
use {silicon_vdp16}/planes.omg;
use {silicon_vdp16}/sprites.omg;

mutable row: |sprites|::Line;
let status: |planes|::Status = |sprites|::scanline(@g.memory.vdp, g.memory.io.pal, y, @mutable row);
```

The return value uses the plane renderer's `Status`. Only `Ready` evaluates
the sprite table. A `Blank` row contains backdrop pixels. `Outside` and
`Unsupported` return width zero. This includes the same limits on interlace
and plane dimensions as the background.

## Comparing a row

For each x below `row.width`, the final `pixels[x].index`, `color` and
`high` correspond to the fields of a plane-only row. The `background`
field always records the underlying plane's `source`. The `sprite` flag
identifies a visible sprite color.

In shadow/highlight mode a low-priority sprite inherits the background
shadow except for color 14 in palettes 0–2. High-priority sprites use
normal brightness. Two [sprite operators](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_render.c#L783-L909)
change the underlying color while retaining its index and priority.
Index 62 lifts shadow to normal or adds seven to each half-level for a
highlight. Index 63 forces shadow. Both still claim the sprite position
and respect the plane priority test. The `shadow` flag records half intensity.

The `entry` field records the earliest opaque sprite in link order, with
255 for no owner. A low-priority sprite behind a high-priority tile can
therefore own a position where `sprite` is false. A later sprite cannot
displace it even if that later sprite has higher background priority.
Transparent color zero never claims a position. A sprite wins a priority
tie with a plane.

## Bounds and diagnostics

Register 5 selects the sprite attribute table. Traversal starts at entry 0.
A zero link ends the list. The nine-bit X and Y fields place the screen
origin at (128,128). Within a sprite the pattern numbers run down each
column first. Flips act across the entire rectangle. The left-column blank
and display edges clip pixels after selection.

| Per-row bound | H32 | H40 |
| --- | ---: | ---: |
| Table entries visited | 64 | 80 |
| Vertically intersecting sprites selected | 16 | 20 |
| Nominal pixel positions fetched | 256 | 320 |

* `visited` counts table reads. A link outside the table or a nonzero link
  at the traversal bound sets `truncated`. A cycle can visit the same entry
  repeatedly within the bound.
* `selected` includes horizontally off-screen sprites. An additional vertical
  match after the selection limit sets `overflow` and stops traversal.
* `fetched` charges each selected sprite's full width up to the limit,
  including clipped and transparent pixels. The last sprite may contribute
  only its left portion. A width that does not fit sets `pixel_limit`.
* `masked` means raw X zero followed a selected nonzero X. That hides the
  rest of the row. A leading zero alone does not mask the list.
* `collision` reports overlapping opaque sprite pixels within the visible,
  unblanked area. Background priority cannot suppress this diagnostic.

These diagnostics describe one snapshot. They do not latch hardware status,
generate interrupts or reproduce the exact time of overflow. The renderer
reads all four words of each entry directly from VRAM. A physical VDP
caches Y, size and link fields, and can evaluate them earlier than the other
fields. Mid-frame table changes, cache desynchronization and mask carry from
a prior row that exhausted its pixel budget remain outside this model.

## Evidence

Sega's [sprite table description](https://nemesis.hacking-cult.org/MegaDrive/Documentation/GenesisSoftwareManual.pdf#page=62)
and [link priority rules](https://nemesis.hacking-cult.org/MegaDrive/Documentation/GenesisSoftwareManual.pdf#page=65)
define the table and display ordering. Plutiedev documents the
[entry encoding](https://plutiedev.com/sprite-table). Genesis Plus GX provides
a secondary reference for [vertical selection and cache behavior](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_render.c#L4402-L4484)
and [masking and pixel limits](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/vdp_render.c#L3786-L3879).
The [synthetic tests](https://github.com/CathedralOS/Silicon/blob/main/video/vdp16/tests/sprites.omg) use generated tile words and
attribute entries. Hardware capture comparison remains open.
