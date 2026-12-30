# Genesis cartridge probe

Build from the repository root with the sibling [Silicon dependency](../../consoles/genesis/README.md).

~~~sh
omega build --offline --compare-tests --build-dir build/genesis apps/genesis_probe/build.omg
build/genesis/omega-program game.md 100000
build/genesis/omega-program game.zip 100000
build/genesis/omega-program --batch 100000 game.md second.zip third.bin
build/genesis/omega-program --frame 60 game.zip build/frame-60.ppm
build/genesis/omega-program --frame 2 game.md build/frame-2.ppm 50000
~~~

Batch mode takes an explicit instruction limit followed by one or more paths.
It processes them sequentially in one process. Every cartridge gets a fresh
board and the full per-image budget. Output contains one line per input, in
argument order. Store the ordered path list alongside the results. A file
error prints `error=N` with the same numeric code as single-image mode and
the scan continues. Exit 0 means the batch finished, even if some files
failed. An invalid invocation or unreadable argument exits 2. Split large
lists to fit the host command line.

The [probe](main.omg) runs the export NTSC board with no expansion, no buttons pressed and a cartridge mapped from address zero. For a single report the optional decimal instruction limit is 1 to 10,000,000. The default is 100,000. The report gives the reset vector, retired instruction count, CPU-derived master ticks, stop PC, opcode, access address and reason. Reaching the budget can indicate an idle loop.

Input files are limited to 16 MiB. Linear images must fit the 4 MiB cartridge window. ZIP32 uses the [shared reader](../../media/cartridges/zip_reader.omg) and verifies the member CRC. Existing cartridge suffixes have priority. If no such member exists, a single .md, .gen or .bin member of at least 512 bytes is eligible. Selection alone does not establish a valid cartridge. Raw files are identified from their contents. Interleaved SMD, byte-swapped dumps, banked cartridges and add-on systems are outside this probe. A firmware image with a compatible header can produce a report without its required hardware.

In single-image report mode exit 0 indicates an emulation report, including fault reports. Codes 1 through 5 mean file read failure, invalid arguments, unrecognized or oversized image, allocation failure and ZIP selection or extraction failure, respectively. The probe never modifies the source or writes save files.

## Offscreen frame capture

Use `--frame <field> <image> <new.ppm> [instructions]`. Count fields from
1 through 600 after reset. The optional instruction limit (1 through
10,000,000, default 10,000,000) covers the entire run. The [frame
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
