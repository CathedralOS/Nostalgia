# Original Xbox direct-entry board

For a file-backed XISO, run the [Xbox preload probe](../../apps/xbox_probe/README.md).

Use `boot/loader.omg` to map a complete XBE into an independent RAM slice. Guest addresses index RAM directly up to 64 MiB. Pass `Policy::Preload` to install only sections with the preload flag or `Policy::All` to inspect all payloads. A successful load also copies the headers at the image base. Reported byte totals exclude the headers.

The board validates the entire image, including deferred records, before writing any bytes. It accepts shared source data and adjacent sections sharing virtual pages. It rejects intersecting virtual byte ranges, sections crossing the headers, raw data exceeding the virtual size, images outside RAM and tables larger than 256 entries. Section tails are zeroed exactly through the virtual end. Gaps and deferred bytes retain their previous contents.

For synthetic x86 code, use `console.omg` to create a console and call `start` with a caller-supplied PC inside an executable preloaded payload. On success, call `run` with the same RAM and an instruction budget. This flat 32-bit setup starts with ESP just past the highest RAM byte. Reserve stack space when constructing fixtures. Silicon executes instructions and reports the stop reason. The board provides RAM only. It lacks firmware startup, kernel services, MMIO, graphics, input and audio.

## Verification

Run `omega build --compare-tests consoles/xbox/build.omg` from the repository root with sibling Silicon available. The tests cover synthetic XBE mapping, bounds and failure handling, split versus uninterrupted x86 execution, and an out-of-range store that must leave RAM unchanged.

A local read-only check of the 3,268,608-byte default.xbe in 007 – Everything or Nothing mapped 10 preload sections and deferred four. The loader reported 3,214,224 copied bytes and 3,474,436 zero-filled bytes, matching independent totals from the section table. This check stopped at mapping. Game execution remains unverified.
