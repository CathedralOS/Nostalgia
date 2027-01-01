# PowerVR paths

Start at [the board chip selects](../bus/video_ports.omg) for [PVR setup](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/pvr.omg), [render requests](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/render.omg) and [Holly PVR DMA](https://github.com/CathedralOS/Silicon/blob/main/buses/holly/pvr_dma.omg).
For bad pixels, compare VRAM at three points.

1. Follow [the board port](../bus/ta_port.omg) into [Silicon's tile accelerator](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/ta/ta.omg). Check [the VRAM aperture](vram.omg) for address differences.
2. Follow [display list rendering](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/render.omg) into [mesh rendering](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/mesh/mesh_render.omg), [depth](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/raster/depth.omg) and [fog](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/raster/fog.omg).
3. Compare [scanout](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/display/scanout.omg) against [the display clock](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/display/scan_clock.omg), [board timing and interrupt wiring](display/display_bus.omg) and [cable selection](display/cable.omg).
