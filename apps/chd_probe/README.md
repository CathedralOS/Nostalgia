# Reading PS2 and Dreamcast CHDs

This opt-in Windows x86-64 probe reads CHD v5 media using a native [libchdr](https://github.com/rtissera/libchdr/tree/72db197125ab29f1ef3bec4066884ec0e10851c8) build. The native dependency is confined to [host/chd](../../host/chd). No external DLL is required for the pure [track](../../media/discs/formats/chd_tracks.omg) and [ISO 9660](../../media/discs/formats/iso9660.omg) tests.

## Build and run

Use PowerShell from the Nostalgia root with Git, CMake, MSVC and Omega on PATH. Build the pinned release locally. The host reads the decoded Win64 header layout from that revision.

```powershell
git clone https://github.com/rtissera/libchdr.git build/libchdr
git -C build/libchdr checkout --detach 72db197125ab29f1ef3bec4066884ec0e10851c8
cmake -S build/libchdr -B build/chd-native -A x64 -DCHDR_WANT_TESTS=OFF -DBUILD_SHARED_LIBS=ON
cmake --build build/chd-native --config Release --target chdr --parallel 1
omega build --offline --compare-tests --build-dir build/disc-tests media/discs/build.omg
omega build --offline --build-dir build/chd-probe apps/chd_probe/build.omg
Copy-Item build/chd-native/Release/chdr.dll build/chd-probe/
./build/chd-probe/omega-program.exe 'D:\Games\title.chd'
```

The probe uses one read-only handle and one cached hunk per reader. Close the reader before reusing its storage. A missing track, unreadable sector, malformed directory record or unsupported image causes a failed read. Discard the destination buffer after failure.

- PS2 discs use the root `SYSTEM.CNF` and its `BOOT2` path. The [ELF loader](../../consoles/ps2/README.md) validates the complete file before writing to 32 MiB of fresh RAM. The first PC is the mapped entry point. The board then attempts up to 100,000 R5900 instructions. Inspect the separate stop PC, opcode, branch slot, exception fields and syscall register when present. This requires a sibling [Silicon checkout with R5900 support](https://github.com/CathedralOS/Silicon/pull/32).
- Dreamcast GD-ROMs use the high-density volume at LBA 45016. Read the IP.BIN header at LBA 45000, look up the named file, then enter the [Dreamcast board](../../consoles/dreamcast/README.md) with fresh RAM for up to 100,000 SH-4 instructions. Use [Silicon with SH-4 support](https://github.com/CathedralOS/Silicon/pull/30) beside Nostalgia.
- Limits include 64 KiB hunks, 2048-byte cooked or 2448-byte CD units, CHGD or CHT2 track metadata, a primary descriptor at session sector 16, 16 MiB directories, 8 KiB configurations and 32 MiB boot files. Only contiguous files are supported. This physical LBA reader does not model CD audio playback, virtual pregaps, subchannel timing, Joliet or UDF.

For both systems, exit 0 reports a successful load. Read the stop reason to distinguish an instruction limit from an unsupported opcode, exception or bus fault. These are direct-entry diagnostics that skip firmware. Reaching the instruction limit can also mean the CPU is looping.

## Verification

The Windows probe mapped two real PS2 files, SLUS_201.52 at `0x00100008` and SLPS_259.18 at `0x00100134`. It read boot files from the UK 102 Dalmatians disc and US Crazy Taxi and ChuChu Rocket! discs. A disc with audio at the requested volume sector was rejected. Repeated direct-entry runs across eight titles produced identical stop reports with Silicon `8642b50`. At that revision, six stopped on a read from `0xFF00001C` after seven instructions. Crazy Taxi stopped on a write to the same register after 24,200 instructions, and 18 Wheeler reached an unsupported `0x400E`. With [Silicon fec149b](https://github.com/CathedralOS/Silicon/commit/fec149b61973a99bbcef3ae6a9b2e55a6b11c24f), six of those discs reached the 100,000-instruction limit. Crazy Taxi reached address `0xFF000010` and 18 Wheeler stopped on `0x406A`.

At the same revision, two runs of eleven PS2 discs gave identical reports. Three stopped at `0x7C400000`, six at `0x70000C28`, and both Armored Core Nexus discs failed the overlap check. These observations describe the initial scalar runner. They do not establish gameplay.

See the [libchdr header](https://github.com/rtissera/libchdr/blob/72db197125ab29f1ef3bec4066884ec0e10851c8/include/libchdr/chd.h) for the native API, [MAME's CD track offsets](https://github.com/mamedev/mame/blob/master/src/lib/util/cdrom.cpp) for physical versus stored frame counts and [ECMA-119](https://ecma-international.org/publications-and-standards/standards/ecma-119/) for directory records.
