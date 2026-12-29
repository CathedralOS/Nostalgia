# Dreamcast implementation sources

Original Omega integration for Nostalgia. The CPU implementation lives in [Silicon](https://github.com/CathedralOS/Silicon/pull/30).

- [IP.BIN layout](https://dreamcast.wiki/IP.BIN) gives the hardware identifier and bootstrap filename fields.
- [Boot process](https://dreamcast.wiki/Boot_process) describes RAM placement and execution of the initial program.
- [System memory map](https://mc.pp.se/dc/memory.html) lists Area 3 and the 16 MiB main RAM size.
- [KallistiOS address space](https://kos-docs.dreamcast.wiki/group__memory.html) describes SH7750 region aliases.
- [Dreamcast/Dev.Box System Architecture](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=135) gives the Holly address map on pages 99–101 and the display timings and framebuffer controls on pages 135–136.
- [Holly register bit fields](https://git.idk.st/bilbo/dreamcast/commit/0d8bda28fec36bccead1049937d32b7688cde75f?show-outdated=&style=unified&whitespace=ignore-eol) identify SPG_STATUS bits and framebuffer masks.
- [DreamHAL display clock notes](https://github.com/sega-dreamcast/dreamhal/blob/master/startup/startup_support.c) describe the FB_R_CTRL pixel clock selection. [KallistiOS video mode setup](https://github.com/KallistiOS/KallistiOS/blob/master/kernel/arch/dreamcast/hardware/video.c) illustrates the read dimensions and per-field pitch.
- [Sega system bus programming](https://segaretro.org/images/7/78/DreamcastDevBoxSystemArchitecture.pdf#page=49) describes channel 2 and sort DMA. Flycast's [bus model](https://github.com/flyinghead/flycast/blob/master/core/hw/holly/sb.cpp) and [interrupt controller](https://github.com/flyinghead/flycast/blob/master/core/hw/holly/holly_intc.cpp) provide cross-checks for write masks, idle status, interrupt summaries and priorities. The same bus model identifies the two zero-initialization ports and the PVR and G2 startup masks. Zero-only behavior is an emulator assumption. The constant idle FIFO readings and revision 11 are model assumptions.
- [DreamHAL connector detection](https://github.com/sega-dreamcast/dreamhal/blob/master/startup/startup_support.c) identifies port A pins 8 and 9 and the software copy into the video mode latch. [Flycast's AICA interface](https://github.com/flyinghead/flycast/blob/master/core/hw/aica/aica_if.cpp) provides a cross-check for the two register lanes, reset bit and word access behavior.
- [Dreamcast VRAM](https://www.dreamcast.wiki/VRAM) describes bank interleaving and mirrors. [KallistiOS PVR addresses](https://kos-docs.dreamcast.wiki/group__pvr__addresses.html) identify the two apertures. The [PowerVR register definitions](https://github.com/flyinghead/flycast/blob/master/core/hw/pvr/pvr_regs.h) and [framebuffer conversion](https://github.com/flyinghead/flycast/blob/master/core/rend/TexCache.cpp) in Flycast provide cross-checks for depth codes, channel order and concatenation bits.

Tests use synthetic instruction bytes and metadata. No game code or system firmware is included.
