# DSP-4

[driver.omg](driver.omg) selects the 1 MiB fast LoROM board and routes commands. The data register occupies $30–3F and $B0–BF at $8000–BFFF. Any data address shifts the next byte of a little-endian word. The status register at $C000–FFFF reports which half is next. The reset test reads 257 idle words before the game issues a command.

[State](state.omg) lives on the cartridge side of the board checkpoint. Each input phase specifies the number of words required. A zero length returns control to the command decoder once replies drain. At most 16 words of output are materialized at once. Two fixed-point spans describe the remaining rows, so an in-progress reply survives save and restore without a frame-sized buffer.

| Commands | Responsibility |
| --- | --- |
| $00, $0A, $11 | Signed product, expansion and packing of course nibbles in the driver |
| $01, $07, $0D, $0F, $10 | [Road](road.omg) projects world coordinates or a supplied path, clips the visible span and emits pointer, vertical scroll and horizontal scroll. Lit sections wait for four RGB555 samples. |
| $08 | [Windows](windows.omg) interpolates two pairs of edges for the PPU window registers. Each polygon has its own bounds, pointer and previous plane. |
| $03, $05, $06, $09, $0B, $0E | [Sprites](sprites.omg) projects objects, counts occupied rows and collects the two high OAM bits per object. |

The model draws on [Overload’s interface notes](https://www.crazysmart.net.au/dsp/dsp4.html), the [Snes9x DSP team’s command research](https://github.com/snes9xgit/snes9x/blob/master/dsp4.cpp) and [The Dumper’s recorded reads](https://www.crazysmart.net.au/dsp/). The $11 nibble order is inferred from the first course. Its repeating inputs cannot distinguish the order of the two packed bytes.

The driver runs commands synchronously. It does not execute the NEC firmware or model busy latency. Unknown commands have no payload. See [verification](../../../../../docs/snes/VERIFICATION.md#top-gear-3000) for the independent trace differences and [tests.omg](tests.omg) for synthetic port transactions.
