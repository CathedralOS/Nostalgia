# Board map

Open the board's `console.omg` first. Follow the failing bus transaction
or clock grant into the device. When the same chip fails across machines,
check the [Silicon processor map](https://github.com/CathedralOS/Silicon/blob/main/processors/README.md)
and the device contract before adding a board workaround.

| Family | Board entry | Useful next step |
| --- | --- | --- |
| Nintendo cartridges | [NES](nes/console.omg), [SNES](snes/console.omg), [N64](n64/console.omg) | [NES mappers](nes/core/cartridge/mappers/README.md), [SNES core](snes/core/README.md), [N64 frame scheduling](n64/core/console.omg) |
| Nintendo handhelds | [GBC](gbc/console.omg), [GBA](gba/console.omg) | [Handheld benchmarks](../tools/handheld_bench/README.md) |
| Nintendo discs | [GameCube](gamecube/console.omg), [Wii](wii/console.omg) | [GameCube snapshot order](gamecube/state/savestate.omg) |
| Sega | [Genesis](genesis/console.omg), [Dreamcast](dreamcast/console.omg) | [Genesis buses](genesis/core/README.md), [Dreamcast graphics](dreamcast/core/graphics/README.md) |
| Sony | [PlayStation](ps1/console.omg), [PlayStation 2](ps2/console.omg) | [PS1 execution](ps1/core/console.omg), [PS2 graphics](ps2/core/graphics/README.md) |
| Microsoft | [Xbox](xbox/console.omg), [Xbox 360](xbox360/console.omg) | [Xbox address decoding](xbox/core/README.md), [Xbox 360 kernel](xbox360/core/kernel/README.md) |

See [adding a console](../docs/adding-a-console.md) and the
[dependency rules](../docs/dependency-rules.md) for package boundaries.
