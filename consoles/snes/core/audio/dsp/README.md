# S-DSP

Start in [driver.omg](driver.omg). The sound CPU bus in [memory.omg](../smp/memory.omg) clocks the DSP once per bus cycle. Each 32-clock pass produces one stereo pair. The phase order matters because software can change a register or read a result between stages.

- [state.omg](state.omg) holds pipeline latches, voice histories, echo state and the 1,024-pair output ring. The DSP borrows the sound CPU's 64 KiB RAM. A checkpoint saves both.
- [voice.omg](voice.omg) fetches source pointers and BRR data, handles key transitions, pitch modulation and noise, then mixes left and right. [brr.omg](brr.omg) reconstructs samples and [gaussian.omg](gaussian.omg) interpolates them.
- [envelope.omg](envelope.omg) implements the rate counter, ADSR, release and gain.
- [echo.omg](echo.omg) reads and filters echo RAM, combines the dry and wet paths and writes feedback. The two channels sample the write inhibit signal separately.
- [tests.omg](tests.omg) exercises individual behaviors. The [reference comparison](../../../../../docs/snes/VERIFICATION.md#s-dsp-comparison) drives the full pipeline.

The [headless digest](../../../lab/audio.omg) and [desktop queue](driver.omg) keep independent read positions outside the chip. The host cannot delay the DSP or disable echo writes by muting playback.

## Catching up to the sound CPU

The [streaming bus](../smp/memory.omg) passes the exact number of unobserved clocks to `driver.pending`. Phases 0–20 can run in aligned three-clock voice groups. At phase 22, six uninterrupted clocks let the driver run the filter, feedback and stereo output in sequence. Both paths call the same stage routines as `driver.cycle`. Voice zero and the delayed voice register writes still overlap filtering.

A shorter deadline leaves the group to individual cycles. Phase 28 samples the left write enable, phase 29 writes left and samples the right enable, and phase 30 writes right. Keep those stores visible to the sound CPU on their own clocks. [DSP tests](tests.omg) split the filter at each boundary and [bus tests](../smp/tests.omg) check simultaneous RAM access.

## References

The register map and envelope behavior follow the [SNESdev register table](https://snes.nesdev.org/wiki/APU_register_table) and [envelope notes](https://snes.nesdev.org/wiki/DSP_envelopes). See [Fullsnes](https://problemkaputt.de/fullsnes.htm) for BRR and Gaussian interpolation. Phase timing and the 512 hardware coefficients were checked against [snes_spc 0.9.0](https://github.com/blarggs-audio-libraries/snes_spc/blob/ec8ee2bbe30451614c1d02a83f7af1c97d497d45/snes_spc/SPC_DSP.cpp) by Shay Green, copyright 2007, LGPL-2.1-or-later. Only the optional comparison executable loads that library.
