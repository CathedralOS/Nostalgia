# Genesis cartridge probe

Build from the repository root with the sibling [Silicon dependency](../../consoles/genesis/README.md).

~~~sh
omega build --offline --compare-tests --build-dir build/genesis apps/genesis_probe/build.omg
build/genesis/omega-program game.md 100000
build/genesis/omega-program game.zip 100000
build/genesis/omega-program --batch 100000 game.md second.zip third.bin
build/genesis/omega-program --frame 60 game.zip build/frame-60.ppm
build/genesis/omega-program --frame 2 game.md build/frame-2.ppm 50000
build/genesis/omega-program --frame 900 game.zip build/start.ppm --tape build/start.pad
build/genesis/omega-program --frame 3 game.md build/release.ppm 100000 --tape build/start.pad
~~~

Batch mode takes an explicit instruction limit followed by one or more paths.
It processes them sequentially in one process. Every cartridge gets a fresh
board and the full per-image budget. Output contains one line per input, in
argument order. Store the ordered path list alongside the results. A file
error prints `error=N` with the same numeric code as single-image mode and
the scan continues. Exit 0 means the batch finished, even if some files
failed. An invalid invocation or unreadable argument exits 2. Split large
lists to fit the host command line.

The [probe](main.omg) runs the export NTSC board with no expansion, both controllers released by default and a cartridge mapped from address zero. For a single report the optional decimal instruction limit is 1 to 10,000,000. The default is 100,000. The report gives the reset vector, retired instruction count, CPU-derived master ticks, stop PC, opcode, access address and reason. Reaching the budget can indicate an idle loop.

Input files are limited to 16 MiB. Linear images must fit the 4 MiB cartridge window. ZIP32 uses the [shared reader](../../media/cartridges/zip_reader.omg) and verifies the member CRC. Existing cartridge suffixes have priority. If no such member exists, a single .md, .gen or .bin member of at least 512 bytes is eligible. Selection alone does not establish a valid cartridge. Raw files are identified from their contents. Interleaved SMD, byte-swapped dumps, banked cartridges and add-on systems are outside this probe. A firmware image with a compatible header can produce a report without its required hardware.

In single-image report mode exit 0 indicates an emulation report, including fault reports. Codes 1 through 5 mean file read failure, invalid arguments, unrecognized or oversized image, allocation failure and ZIP selection or extraction failure, respectively. The probe never modifies the source or writes save files.

## Offscreen frame capture

Use `--frame <field> <image> <new.ppm> [instructions] [--tape <file>]`.
Count fields from 1 through 1,800 after reset. Frame mode allows 1 through
40,000,000 instructions for the entire run, defaulting to 40,000,000. The [frame
driver](frame.omg) advances one native [raster](../../consoles/genesis/raster.omg)
at a time. Earlier fields advance with no row buffer. The target must wrap
and supply 224 visible NTSC rows at a uniform width of 256 (H32) or 320 (H40).
Blank rows retain the sampled backdrop. The board samples by scanline and
a complete field can be entirely blank. Inspect captures alongside CPU
reports before drawing conclusions about progress.

The [writer](picture.omg) creates the requested file exclusively after
validation. Use an existing directory and a new name. Binary PPM (P6)
stores RGB triples from the top left, expanding each 3-bit CRAM component
linearly to the nearest 8-bit value. This is a digital color reference
without aspect correction or analog filtering.

Frame mode exits 0 after closing the image successfully. Codes 1–5 retain
the meanings above. Code 6 indicates an early CPU stop and 7 an exhausted
instruction budget. Code 8 indicates incomplete, unsupported or mixed-width
rows, with a zero-based row diagnostic. Those failures create no image.
Code 9 indicates a create, write or close failure. A failed write or close
can leave a partial new file.

## Replay two controllers

Pass `--tape` followed by a local file path in frame mode. The [reader](tape.omg)
loads a headerless binary file containing two bytes per NTSC field, P1 then
P2. Pair one applies after power-on, before the first CPU instruction. Each
following pair takes effect at the start of the next raster call, including
fields skipped for drawing. All polls within the same field see the same
buttons. The guest controls TH selection and port direction as usual.

Each byte matches the [three-button port](../../consoles/genesis/core/ports.omg)
with a set bit indicating a press. Bits 0 through 7 are Up, Down, Left, Right,
B, C, A and Start. For example, the six bytes `00 00 80 10 00 00` (hex)
release both pads in field 1, press P1 Start and P2 B in field 2, then
release both in field 3. Store the bytes themselves without separators.
Omitting the option leaves both controllers released throughout.

The file must contain whole pairs through the target field. Extra complete
pairs are allowed up to 1,800 fields (3,600 bytes) so the same replay can
be inspected at several points. Exit 10 indicates an unreadable, empty,
incomplete or oversized tape and creates no output. Use identical cartridge
bytes and tape when comparing runs.

## Checking player control

A title screen can start a demo on its own. Compare the same field after
the same menu inputs, varying one action during play. Inspect the position,
score and next piece as well as the report. In the left and right cases
below the instruction counts were identical despite the different moves.

These are short local observations on the NTSC export board with the
[controller replay change](https://github.com/CathedralOS/Nostalgia/pull/287)
and the [sound bank latch](https://github.com/CathedralOS/Nostalgia/pull/289).
Use a matching cartridge revision. A different revision or a timing fix
can change when the game accepts input. No cartridge or capture is included.

For each run start with 3,600 zero bytes. Set the P1 byte at zero-based
offset `2 * (field - 1)` for every field in each inclusive interval. Keep
P2 released. Use a fresh output path for each run. For example, to check
the drop case after preparing its input file, run

~~~sh
build/genesis/omega-program --frame 1320 game.zip build/drop.ppm 40000000 --tape build/drop.pad
~~~

For Columns (USA, Europe), press Start (hex 80) on fields 430–437,
540–547, 650–657 and 760–767 in **every** run. The control releases
everything afterward. Each row starts again from power.

| Extra P1 input, hex | Field | Observation on the left playfield |
| --- | ---: | --- |
| None | 1200 | Blue, purple, yellow from top to bottom at x=64 |
| Left (04) on 1170–1175 | 1200 | Same stack one column left at x=48 |
| Right (08) on 1170–1175 | 1200 | Same stack one column right at x=80 |
| B (10) on 1170–1175 | 1200 | Yellow, blue, purple at x=64 |
| Left on 1170–1175, Down (02) on 1190–1310 | 1320 | Two stacks placed, score 49. Control still at zero |
| Left on 1170–1175, Down on 1190–1580 | 1640 | Game Over at 82. Control still playing at zero |

For Altered Beast (USA, Europe), press Start **only** on fields 430–437.
Compare field 1140 with and without Right on fields 1110–1122. The player
moves closer to the first enemy while the background stays fixed.

Repeat from power with the same inputs and compare the entire PPM and
report. This checks repeatability at selected fields. It leaves physical
hardware accuracy, audio, later levels and sustained play unverified.
