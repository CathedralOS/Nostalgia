# Genesis cartridge probe

Build from the repository root with the sibling [Silicon dependency](../../consoles/genesis/README.md).

~~~sh
omega build --offline --build-dir build/genesis apps/genesis_probe/build.omg
build/genesis/omega-program game.md 100000
build/genesis/omega-program game.zip 100000
build/genesis/omega-program --batch 100000 game.md second.zip third.bin
~~~

Batch mode takes an explicit instruction limit followed by one or more paths.
It processes them sequentially in one process. Every cartridge gets a fresh
board and the full per-image budget. Output contains one line per input, in
argument order. Store the ordered path list alongside the results. A file
error prints `error=N` with the same numeric code as single-image mode and
the scan continues. Exit 0 means the batch finished, even if some files
failed. An invalid invocation or unreadable argument exits 2. Split large
lists to fit the host command line.

The [probe](main.omg) runs the export NTSC board with no expansion, no buttons pressed and a cartridge mapped from address zero. The optional decimal instruction limit is 1 to 10,000,000. The default is 100,000. The report gives the reset vector, retired instruction count, CPU-derived master ticks, stop PC, opcode, access address and reason. Reaching the budget can indicate an idle loop.

Input files are limited to 16 MiB. Linear images must fit the 4 MiB cartridge window. ZIP32 uses the [shared reader](../../media/cartridges/zip_reader.omg) and verifies the member CRC. Existing cartridge suffixes have priority. If no such member exists, a single .md, .gen or .bin member of at least 512 bytes is eligible. Selection alone does not establish a valid cartridge. Raw files are identified from their contents. Interleaved SMD, byte-swapped dumps, banked cartridges and add-on systems are outside this probe. A firmware image with a compatible header can produce a report without its required hardware.

Exit 0 indicates an emulation report, including fault reports. Codes 1 through 5 mean file read failure, invalid arguments, unrecognized or oversized image, allocation failure and ZIP selection or extraction failure, respectively. The probe never modifies the source or writes save files.
