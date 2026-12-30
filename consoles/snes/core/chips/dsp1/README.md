# Cartridge DSP-1

This package models the fixed-point geometry used by DSP-1 cartridges. The console [audio processor](../../audio/dsp/README.md) has a separate clock and register space.

| Module | Responsibility |
| --- | --- |
| [driver.omg](driver.omg) | Select the board, service the host latch, advance commands and stream raster lines |
| [command.omg](command.omg) | Decode aliases and route parameters to the camera, matrices and scalar operations |
| [timing.omg](timing.omg) | Convert per-word processing delays to the PAL or NTSC master clock |
| [coefficients.omg](coefficients.omg) | Generate the two 1,024-word readback tables for command $1F |
| [fixed.omg](fixed.omg) | Signed 16-bit values, 31-bit products, coefficient and exponent pairs, Newton reciprocal and angle interpolation |
| [vectors.omg](vectors.omg) | Attitude matrices, coordinate transforms, dot products, length and rotation |
| [camera.omg](camera.omg) | Projection setup, screen and ground transforms and raster coefficients |
| [tests.omg](tests.omg) | Host transfers, register mirrors, coefficient readback, signed extremes and projection limits |
| [Reference runner](../../../../../tests/snes/dsp1/main.omg) | Optional numerical comparison on macOS ARM64 |
| [Trace runner](../../../../../tests/snes/dsp1/trace/main.omg) | Boot a PAL demo or run an NTSC tape and compare each DSP result byte with an external log |

## Board and host interface

On small LoROM boards banks $30–3F select $8000–FFFF. Large LoROM boards use $60–6F at $0000–7FFF. Address bit 14 selects status. HiROM uses $6000–7FFF in banks $00–1F, or $00–0F and $20–2F for the larger boards, with bit 12 selecting status. All four maps mirror across bit 23. The cartridge header alone cannot distinguish every revision. The players default to $0100 on LoROM and $0101 on HiROM. The trace runner selects $0100 to reproduce the original distance interpolation.

The command is one byte. Parameters and results use a shared little-endian latch. The status byte indicates a pending high byte, command mode and host readiness. Command $0A generates another raster line after the fourth word. The host can end the stream by writing $8000 or $8080 over that word. These two values come from polling the ready bit twice and writing back the successful pair. Other termination values need hardware tests.

The [development manual, Book II, section 3-5](https://floating.muncher.se/bot/manual/book2_text.pdf#page=288) gives processing times. The model uses a [7.6 MHz cartridge clock](https://github.com/ares-emulator/ares/blob/master/mia/Database/Super%20Famicom.bml) and includes estimates for undocumented and inter-word delays. The [bsnes implementation](https://github.com/bsnes-emu/bsnes/blob/master/bsnes/sfc/coprocessor/dsp1/dsp1emu.cpp#L85-L163) also describes the command phases and freeze opcodes. The driver computes a result on parameter completion and delays the ready bit. An early host access can still consume that result. The RAM self-test reports success without testing internal memory. There is no instruction-level DSP core.

## Geometry

A scale represents a signed coefficient times two raised to an exponent. Normalization shifts the coefficient toward the sign bit and decreases the exponent. Narrowing the product at each specified step matters. For instance, the low half of a product normalized by four places uses coefficient one at $003C. Using a uniform shift instead changed 3,077 output words in the vector comparison. The setup command keeps separate secants before and after horizon correction. Raster and ground coordinates use different secants.

## Credits and evidence

The fixed-point equations, coefficient values and test reference come from [DSP-1 research](https://www.crazysmart.net.au/dsp/dsp1.html) and the [fixed-point math library](https://www.crazysmart.net.au/dsp/files/dsp1.cpp), copyright 2003–2011 Snes9x DSP Team, The Dumper, Neviksti, Overload and Andreas Naive. The [authors permit use and adaptation with credit](https://www.crazysmart.net.au/dsp/). The numerical comparison uses the original library as a separate test dependency. The players use Omega exclusively for geometry.

The library omits object projection. Its alignment, dot products and depth scaling here follow the [Snes9x description of command $06](https://github.com/snes9xgit/snes9x/blob/master/dsp1.cpp#L690-L757). The camera-plane case uses the reciprocal of zero to saturate projected coordinates. See the [numerical comparison](../../../../../docs/snes/VERIFICATION.md#cartridge-dsp-1) and [in-game trace](../../../../../docs/snes/VERIFICATION.md#dsp-1-port-trace).
