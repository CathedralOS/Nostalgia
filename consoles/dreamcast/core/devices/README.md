# Dreamcast peripherals

Start at [AICA](aica.omg) for ARM7DI execution and interrupt state.
The ARM, SH-4 and G2 see the same wave memory. When audio differs,
compare the bytes at the same instant before changing the decoder.

- For missing data, inspect [G2](g2.omg) and [wave DMA](https://github.com/CathedralOS/Silicon/blob/main/buses/holly/g2/wave_dma.omg).
- For incorrect samples, follow [voices](voices.omg) to [PCM](aica_pcm.omg), [ADPCM](aica_adpcm.omg) and [DSP processing](aica_dsp.omg).
- For delayed events, check [AICA interrupts](aica_irq.omg). Other peripheral registers live in [RTC](rtc.omg) and [modem](modem.omg).
