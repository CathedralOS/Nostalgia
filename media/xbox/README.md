# Xbox disc media

## Original Xbox hard disk

[QCOW2](qcow2.omg) maps sectors in an immutable [version 3 image](https://www.qemu.org/docs/master/interop/qcow2.html#cluster-mapping). The active L1 table supplies standard L2 descriptors. Unallocated and zero clusters read as zeros. The parser validates the header and 28-bit LBA capacity at attachment, then checks each referenced table and data cluster on demand. It rejects backing chains, encryption and incompatible features. Compressed clusters are unsupported. The [board](../../consoles/xbox/README.md#ide-storage) owns the guest write journal.

## Xbox 360

The existing disc probe accepts a full XGD2 or XGD3 image or an extracted
game partition. Run `omega build --offline --build-dir build/disc-probe apps/disc_probe/build.omg`
and pass the image path to the resulting program.

Start at [xbox_probe](../../apps/disc_probe/xbox_probe.omg). An extracted XBE
takes precedence. The [XGD reader](../../host/probe_io/xgd.omg) shared with the
[Xbox 360 runner](../../apps/xbox360_probe/README.md)
checks XDVDFS at the appropriate partition base. The shared
[reader](../../host/probe_io/xiso.omg) returns absolute byte extents even beyond
4 GiB. Directory names use XDVDFS case folding.

[xex2.omg](xex2.omg) inspects the big-endian XEX2 title fields using a
24-byte prefix and a bounded header retry. It requires unique entry point,
image base and execution info records. It skips unrelated metadata. The
probe reports declared addresses, title ID, version and disc number. The
[launch inspector](xex/launch.omg) checks image sizing, stack size, library
and import record counts and reports the first unsupported launch feature.
Successful disc inspection never implies execution.

The Xbox 360 board calls `prepare` separately on a complete file. It accepts
plaintext application images up to 256 MiB with raw or [basic](xex/segments.omg)
storage. A final 32 KiB of zero padding is allowed for a 64 KiB-aligned image,
as observed in two local disc headers. The [layout](xex/layout.omg) checks
each import library's size, name index and record addresses. Encrypted
and compressed-stream images stop before payload expansion. The `expand`
wrapper stops on imports too. With linking enabled, `prepare` can expand
an image into scratch and report Imports for the board to resolve. The
[record reader](xex/imports.omg) checks paired xboxkrnl slots and executable
thunks. The [board](../../consoles/xbox360/core/video.omg) selects ordinals.
The [PE check](xex/pe.omg) expects an image-order Xbox PowerPC PE32 with an
executable section containing the declared entry. These are structural
checks only. This path provides no authentication or permission enforcement.

For field layouts see [XEX2 headers](https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/util/xex2_info.h)
and [PE constants](https://github.com/xenia-project/xenia/blob/master/third_party/pe/pe_image.h).
Run the [launch tests](xex/tests.omg) with the media package.

See the [XEX format notes](https://github.com/EthanMeep/xboxwiki/blob/master/XEX.md)
and [XDVDFS layout](https://xboxdevwiki.net/XDVDFS).

## Original Xbox

[inspect_xiso](xbox.omg) accepts a byte slice starting at the original Xbox game partition of an extracted XISO. On success it returns the location of `default.xbe`, its image layout, and the count of sections marked executable. Failures identify the volume, root lookup or executable stage.

For a file-backed image, a host can read just the following regions.

1. Read one 2,048-byte sector at byte 65,536. Pass it and the full image length to [parse_volume](xdvdfs.omg).
2. Read the returned root extent and pass that exact slice and the full image length to `lookup_default_xbe`. Require a `File` result. For other assets use `lookup` once per path component, passing the contents of each returned directory. Names use ASCII case folding. The lookup validates the traversed nodes and the selected extent.
3. Pass at least the first 376 bytes of the XBE and its directory entry's file size to [inspect](xbe.omg). If it returns `NeedBytes`, extend the prefix to the requested size within host resource limits and retry. `parse_section` exposes each record by zero-based index. It distinguishes the virtual address and size from the file offset and raw length.

The parsers use 64-bit partition offsets and reuse the shared [little-endian readers](../discs/iso.omg). They perform structural checks only. Extraction, complete filesystem validation, executable authentication, memory loading and execution are outside this package.

## File-backed probe

From the repository root, build and run the streaming inspector on an extracted game partition.

```powershell
omega build --offline --build-dir build/disc-probe apps/disc_probe/build.omg
build/disc-probe/omega-program.exe 'path/to/game.iso'
```

After Nintendo format detection, the Xbox reader reuses 4 MiB of scratch space for the root and executable prefix. It starts with at most 4 KiB of the executable and reads a larger prefix only if the section table requires it. Exit codes are 0 for successful inspection, 1 for a file or format failure and 2 for incorrect usage.

A local check of a 2,680,553,472-byte 007 Everything or Nothing partition found `default.xbe` at byte 542720 with length 3268608. An independent read of the section table confirmed 14 sections including 10 marked executable. This is evidence of layout parsing only.

## Verification

From the repository root run `omega build --offline --build-dir build/xbox --compare-tests media/xbox/build.omg`. [Synthetic tests](tests.omg) cover a complete memory-backed image, a root beyond 4 GiB, case-insensitive lookup, branch ordering, directory cycles, out-of-range extents, malformed section tables, exact end boundaries and uninitialized data. Retail compatibility has not been verified.

## Format references

- [XboxDevWiki volume descriptor](https://xboxdevwiki.net/XDVDFS)
- [XboxDev extract-xiso directory layout and link interpretation](https://github.com/XboxDev/extract-xiso/blob/master/extract-xiso.c)
- [XboxDev nxdk image and section structures](https://github.com/XboxDev/nxdk/blob/master/tools/cxbe/Xbe.h)
