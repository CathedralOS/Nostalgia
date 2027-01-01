# Dreamcast hardware ownership

Start with [the board](console.omg) and [the dependency rules](../../docs/dependency-rules.md). Draw the boundary at the chip pins. Silicon models device registers, pins, bank selection, device-local decoding, edges, fault order and partial writes. Expose the same transitions to the interpreter and a future Chi execution path.

The board chooses the installed devices, memory sizes, connections and physical ranges. It schedules access, arbitrates competing bus masters and routes device signals. Keep firmware substitutes, disc identification, media access and presentation here or in their owning runtime packages. A synthetic service response is evidence about the launch profile, never a chip specification.

## PowerVR2

[Silicon](https://github.com/CathedralOS/Silicon/tree/main/processors/powervr2) owns TA setup, packet and strip state, list validation, parameter and object writes, YUV conversion and the video memory bank permutation. The board supplies memory. Save both the device state and the bytes it has written before continuing a partial list.

- The [polygon port](core/bus/ta_port.omg) and [YUV port](core/bus/yuv_port.omg) route requests after CPU translation. A list or image can complete independently of channel 2. A rejected transfer must leave the DMA channel retryable.
- Silicon owns [display timing](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/display/display.omg) and [scanout](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/display/scanout.omg). The [display bus](core/graphics/display/display_bus.omg) selects the physical register bank, sets the launch profile and connects comparator outputs to Holly. Keep cable wiring and host presentation outside the chip.
- Silicon owns [ISP registers](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/raster/isp.omg), [fog](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/raster/fog.omg), depth comparison, flat rasterization and scaled writeback. [Display list traversal](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/render.omg), [mesh shading](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/mesh/mesh_render.omg) and [palette state](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/pvr.omg) now run in Silicon. The board supplies VRAM and signals render completion to Holly after a successful start.
- Keep the Dreamcast polygon and converter apertures and [video memory windows](core/graphics/vram.omg) here. Once the board selects the texture window, Silicon determines the bank and lane. CPU address translation belongs to the SH-4.

## Holly

[Holly](https://github.com/CathedralOS/Silicon/blob/main/buses/holly/holly.omg) owns interrupt arbitration, status and mask words and sort DMA programming. It validates channel 2 starts and burst counts and signals completion. Save [PVR DMA](https://github.com/CathedralOS/Silicon/blob/main/buses/holly/pvr_dma.omg) with `system.pvr_dma` independently of the PowerVR2 registers. Enabled PVR DMA starts still fault. The [board](core/bus/video_ports.omg) selects the three register windows and supplies the launch profile's revision read overrides.

The [sort engine](https://github.com/CathedralOS/Silicon/blob/main/buses/holly/sort_dma.omg) prepares a link or packet edge. The [board](core/bus/sort_dma.omg) resolves one contiguous RAM window and commits that edge only on acceptance. The [SH-4](https://github.com/CathedralOS/Silicon/blob/main/processors/sh4/store_queue.omg) encodes little-endian queue bursts. [PowerVR2](https://github.com/CathedralOS/Silicon/blob/main/processors/powervr2/vram.omg) writes alternating banks for queues, [direct DMA](core/bus/channel2.omg) and [sector transfers](core/gdrom/gd_read.omg).

[Channel 2](core/bus/channel2.omg) selects the RAM mirror and routes the SH-4 source to direct VRAM, YUV or polygon input. The board acknowledges the SH-4 only after the selected port accepts the complete transfer.

[G1](https://github.com/CathedralOS/Silicon/blob/main/buses/holly/g1/g1.omg) owns register state, address protection, input DMA and completion. Save `gd.controller` alongside the drive. The [board](core/gdrom/gdrom.omg) supplies the current sector window and RAM mapping and acknowledges the packet only on completion.

[G2](https://github.com/CathedralOS/Silicon/blob/main/buses/holly/g2/g2.omg) owns channel state, address protection, suspend, timeout signaling and [wave DMA](https://github.com/CathedralOS/Silicon/blob/main/buses/holly/g2/wave_dma.omg). Save `g2.controller` including the pending edge. The [board](core/devices/g2.omg) selects RAM and wave memory mirrors, provides the 128-tick burst interval and keeps expansion policy, diagnostic counters and the optional zero read of SB_G2APRO.

## AICA

Silicon owns [voice registers](https://github.com/CathedralOS/Silicon/blob/main/audio/aica/voices.omg), [PCM and ADPCM](https://github.com/CathedralOS/Silicon/blob/main/audio/aica/playback.omg), [DSP bus state](https://github.com/CathedralOS/Silicon/blob/main/audio/aica/dsp_bus.omg), [interrupts and timers](https://github.com/CathedralOS/Silicon/blob/main/audio/aica/irq.omg). The [board](core/devices/aica_ports.omg) supplies the 2 MiB wave mask and derives each sample tick from the SH-4 clock. It connects the main interrupt to Holly's external bit 1. Both CPUs see the same register state and [optional reserved-write capture](core/devices/aica_padding.omg). Save the diagnostic capture in `padding` separately from the chip's `output` state.

[Silicon's ARM7DI interface](https://github.com/CathedralOS/Silicon/blob/main/audio/aica/arm/sound_cpu.omg) samples reset and FIQ, issues instructions and tracks pending cycles. The [local ARM bus](https://github.com/CathedralOS/Silicon/blob/main/audio/aica/arm/arm_bus.omg) selects wave memory or registers. The [board](core/devices/aica.omg) supplies the clock ratio, wave address mask and optional capture. The connector sense pins stay with the board. The shared [control latch](https://github.com/CathedralOS/Silicon/blob/main/audio/aica/arm/control.omg) owns the reset and mode lanes. Set `arm_disabled` on the console for the disabled launch profile.

The main bus and sound bus use the same [little-endian RAM accesses](https://github.com/CathedralOS/Silicon/blob/main/memory/little_endian.omg). Keep the decoded offsets, mirrors and physical windows in the board. The board checks quadword permissions and guest alignment before requesting a two-word transfer.

## GD-ROM

The [Sega Packet Interface](https://github.com/CathedralOS/Silicon/blob/main/storage/gdrom/gd_spi.omg) owns task registers, PIO and DMA phases, the six packet words and the interrupt latch and mask. Save the pending packet and PIO cursor in `gd.drive`. The [port](core/gdrom/drive_port.omg) maps Holly external bit zero and supplies the existing ready-medium status for a complete window. [Sector windows](core/gdrom/gd_stream.omg) and [firmware calls](core/gdrom/gd_service.omg) remain board services.

## Maple

The [Maple controller](https://github.com/CathedralOS/Silicon/blob/main/buses/holly/maple/maple.omg) owns register decoding and manual and vertical-out triggers. Its [descriptor engine](https://github.com/CathedralOS/Silicon/blob/main/buses/holly/maple/maple_dma.omg) stages replies before publishing any bytes. The [pad](https://github.com/CathedralOS/Silicon/blob/main/buses/holly/maple/controller.omg) encodes device identification and active-low input. Save the ports, retry flag and clear latch with `dc.maple`.

The [board](core/maple/maple.omg) selects the register window, neutral port A pad and synthetic identification text. The [bus](core/bus/memory_map.omg) supplies the RAM mirror and the vertical-out edge and retries failed lists at the same tick.

## Clock and modem

The [AICA RTC](https://github.com/CathedralOS/Silicon/blob/main/audio/aica/rtc/rtc.omg) counts seconds, carries fractional ticks across wrap and controls the write latch. The [board](core/devices/rtc.omg) supplies the initial date, 200 MHz guest rate and physical mirrors. A new timeline resets the tick origin and write latch while retaining seconds and phase.

The [Rockwell startup model](https://github.com/CathedralOS/Silicon/blob/main/communications/rockwell/startup.omg) implements reset transitions, diagnostic result pairs and soft restart. The [slot](core/devices/modem.omg) owns regional identification, byte lanes, reset port mapping and the 50 ms stage interval in guest ticks. There is no line or data transfer model.

## Board and service audit

The [SH-4 core](https://github.com/CathedralOS/Silicon/tree/main/processors/sh4) owns instruction retirement, translation, exceptions, store queue contents and DMAC state. The [console](console.omg) orders grants, passes external interrupt levels, commits accepted channel 2 output and chooses when an unhandled service marker raises an illegal instruction. Zero-filled queues are an optional direct-entry assumption. The [memory map](core/bus/memory_map.omg) selects aliases, backing slices, device reset gates and launch-specific reads.

The [flash service](core/services/flash.omg) intercepts a firmware call. It checks guest pages and partition permissions and updates a private image with one-way programming and whole-partition erase. There is no guest flash command port, busy state or physical erase timing in this path. The [existing flash devices](https://github.com/CathedralOS/Silicon/blob/main/memory/flash_nand.omg) have other command sets and geometry. A future physical flash model belongs in Silicon. Keep firmware partition policy and synthetic image contents here.

Boot entry, [system initialization](core/services/system_init.omg), font and identity services, sector selection and capture options remain board or application policy. The physical enclosure and connector layout use the hardware workbench. These do not provide additional processor or device implementations.

For each move, test device state and backing bytes independently, then test the board's mapping, timing, interrupt order and retry path. Compare native and Psi execution and replay the full previously verified disc set through normal composed scanout. Keep disc identities, captures and replay rows local.
