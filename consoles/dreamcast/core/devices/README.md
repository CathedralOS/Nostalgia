# Dreamcast peripherals

Start at [AICA](aica.omg) for ARM7DI execution and interrupt state.
The ARM, SH-4 and G2 see the same wave memory. When audio differs,
compare the bytes at the same instant before changing the decoder.

- For missing data, inspect [G2](g2.omg) and [wave DMA](https://github.com/CathedralOS/Silicon/blob/main/buses/holly/g2/wave_dma.omg).
- For incorrect samples, follow [voices](https://github.com/CathedralOS/Silicon/blob/main/audio/aica/voices.omg) to [PCM](https://github.com/CathedralOS/Silicon/blob/main/audio/aica/playback.omg), [ADPCM](https://github.com/CathedralOS/Silicon/blob/main/audio/aica/adpcm.omg) and [DSP processing](https://github.com/CathedralOS/Silicon/blob/main/audio/aica/dsp_bus.omg).
- For delayed events, check [AICA interrupts](https://github.com/CathedralOS/Silicon/blob/main/audio/aica/irq.omg). Other peripheral registers live in [RTC](rtc.omg) and [modem](modem.omg).
