# PowerVR paths

Start at [PVR setup](pvr.omg) for register writes, palette state or DMA.
For bad pixels, compare VRAM at three points.

1. Follow [the board port](../bus/ta_port.omg) into [Silicon's tile accelerator](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/ta/ta.omg). Check [the VRAM aperture](vram.omg) for address differences.
2. Follow [display list rendering](render.omg) into [mesh rendering](mesh/mesh_render.omg), [depth](depth.omg) and [fog](fog.omg).
3. Compare [scanout](display/scanout.omg) against [the display clock](display/scan_clock.omg) and [cable selection](display/cable.omg).
