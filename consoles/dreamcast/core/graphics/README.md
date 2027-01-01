# PowerVR paths

Start at [PVR setup](pvr.omg) for register writes, palette state or DMA.
For bad pixels, compare VRAM at three points.

1. Follow [the board port](../bus/ta_port.omg) into [Silicon's tile accelerator](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/ta/ta.omg). Check [the VRAM aperture](vram.omg) for address differences.
2. Follow [display list rendering](render.omg) into [mesh rendering](mesh/mesh_render.omg), [depth](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/raster/depth.omg) and [fog](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/raster/fog.omg).
3. Compare [scanout](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/display/scanout.omg) against [the display clock](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/display/scan_clock.omg), [board timing and interrupt wiring](display/display_bus.omg) and [cable selection](display/cable.omg).
