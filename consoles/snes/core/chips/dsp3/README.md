# Cartridge DSP-3

[driver.omg](driver.omg) selects the 1 MiB LoROM board with mode $30, type $05 and maker $B2. Banks $20–3F and $A0–BF expose data at $8000–BFFF and status at $C000–FFFF. During word transfers the latch alternates low and high bytes even at a fixed address. Status indicates byte mode, a pending upper byte and the direction requested by the decoder.

| Part | Responsibilities |
| --- | --- |
| [Driver](driver.omg) | Command dispatch, port transfers, coordinate records, 8 × 8 bit transpose, diagnostics |
| [Coefficients](coefficients.omg) | $1F readback, shift masks, signed sine values, triangular sector offsets and neighbor vectors |
| [Stream](stream.omg) | $38 delta-coded symbols, Shannon–Fano code lengths, LZ lengths and distances |
| [Grid](grid.omg) | Odd-column hex coordinates, ring traversal and provisional movement costs |
| [Tests](tests.omg) | Board selection, port phases, LZ refills, tiles, neighbors and one terrain ring |
| [Trace comparison](../../../../../tests/snes/dsp3/main.omg) | Apply recorded writes and check data and ready status against [the external recording](../../../../../docs/snes/VERIFICATION.md#dsp-3-interface) |
| [Game comparison](../../../../../tests/snes/dsp3/game.omg) | Boot the original image and compare its data reads against the recording using an [inferred controller tape](../../../../../tests/snes/dsp3/intro.sgc) |

## The two streaming commands

$38 consumes words in little-endian order on the bus and reads bits from the high end of each word. One output symbol can take two reads of the word latch. An LZ length leaves the symbol pending until the distance arrives. Counting the length and distance separately ended the transfer early and left the console polling the idle chip at $84:A998. The host expands the run.

$1E requests an annulus of terrain and cost pairs around the $3E origin. The chip traverses one side of every requested ring before proceeding to the next side. Each cell address is a word, each terrain, cost and weight a byte. After the $FFFF terminator the host supplies the range to read back. The driver retains the earlier rings across an extension. The cost pass currently sweeps both ways and reserves $FF for unreachable cells, including costs above 30. It still disagrees with the log near obstacles. The table describes radii up to 18. Larger requests are clipped.

## Limits and sources

This is a command model. The ready bit asserts immediately, the memory test returns success, and the coordinate stream models the observed zero-origin records. Undocumented commands, the internal instruction sequence, timing and arbitrary sprite transforms remain open. Checkpoints preserve the partial data register, compressed stream and terrain.

The register map, numerical tables and stream format follow [The Dumper and Overload’s measurements](https://www.crazysmart.net.au/dsp/dsp3.html). The [research archive](https://www.crazysmart.net.au/dsp/) credits Overload for the interface log and permits reuse with credit. [Fullsnes](https://problemkaputt.de/fullsnes.htm#snescartdspnst010st011biosfunctions) describes the version response. The [Snes9x command observations](https://github.com/snes9xgit/snes9x/blob/master/dsp3.cpp) helped identify the LZ symbol count and the two range requests. The ring model uses relative sector indices. No cartridge firmware or game images are included.
