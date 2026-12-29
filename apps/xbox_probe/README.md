# Original Xbox preload and reset probe

Build from the repository root with sibling Silicon available. Pass one extracted XISO whose game partition begins at offset zero.

```powershell
omega build --offline --compare-tests --build-dir build/xbox-probe apps/xbox_probe/build.omg
build/xbox-probe/omega-program.exe 'path/to/game.iso'
```

The probe opens the image read-only. It reads one volume descriptor, up to 4 MiB of root directory data and up to 64 MiB for `default.xbe`. It frees the directory buffer before reading the payload. The [shared reader](../../media/probe_io/xiso.omg) uses 64-bit offsets and reads in chunks of at most 64 KiB. It also powers the [header-only inspector](../../media/xbox/README.md).

The [board](../../consoles/xbox/README.md) validates every section before writing to the 64 MiB guest RAM window. It copies the headers and preloaded sections, clears their uninitialized tails and leaves deferred regions untouched. Both byte counts exclude the headers. XISO mode releases RAM after mapping and never runs guest code.

## Firmware reset

```powershell
build/xbox-probe/omega-program.exe --reset 'path/to/flash.bin' 'path/to/boot.bin'
```

The reset mode opens just these two files for reading. The board expects a 256, 512 or 1024 KiB flash followed by a 512-byte boot ROM. Size checks cannot verify the contents. The interpreter starts at the [reset mapping](../../consoles/xbox/README.md) with 64 MiB of fresh zeroed guest RAM. It has a fixed budget of 100,000 instruction steps and stops on the first CPU exit. The output reports the retired count and stop reason. For PCI configuration data exits, the report also identifies the selected bus, device, function and byte offset, including the port lane. Numbers are decimal.

This path ignores disks and does not attach a host port device. A successful exit means the probe generated a report. No firmware, hard drive or game files are part of this application.

## XISO output

The following output was observed on Windows x86-64 for a local 007 – Everything or Nothing partition.

```text
default.xbe offset=542720 size=3268608
preload loaded=10 deferred=4 copied_bytes=3214224 zeroed_bytes=3474436
```

Successful runs write these two lines to standard output. Failures write a diagnostic to standard error. All values are decimal.

| Exit | Meaning |
| ---: | --- |
| 0 | Preload mapping completed or reset produced a report |
| 1 | Open, metadata or read failure |
| 2 | Expected one input path |
| 3 | Invalid or truncated volume |
| 4 | Malformed or oversized root, directory in place of a file, or invalid extent |
| 5 | No root `default.xbe` |
| 6 | Executable exceeds 64 MiB |
| 7 | Host allocation failed |
| 8 | Invalid header or section table |
| 9 | Invalid section range |
| 10 | Virtual byte ranges overlap |
| 11 | Image falls outside guest RAM |
| 12 | More than 256 sections |
| 13 | Reset ROM size mismatch |

## Regression checks

The app build above compares native and Psi results on [a synthetic game partition](tests.omg), malformed mappings and input limits. Its 516-byte executable ends exactly at the partition boundary. It loads one section, defers one, copies four bytes and clears twelve. Check the shared reader separately for large file offsets, truncated tables and invalid directory entries.

```powershell
omega build --offline --compare-tests --build-dir build/probe-io media/probe_io/build.omg
```
