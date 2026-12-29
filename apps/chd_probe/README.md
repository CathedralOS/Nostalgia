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

- PS2 discs use the root `SYSTEM.CNF` and its `BOOT2` path. The [ELF loader](../../consoles/ps2/README.md) validates the complete file before writing to 32 MiB of fresh RAM. The reported PC is the mapped entry point. The probe executes no PS2 instructions.
- Dreamcast GD-ROMs use the high-density volume at LBA 45016. Read the IP.BIN header at LBA 45000, look up the named file, then enter the [Dreamcast board](../../consoles/dreamcast/README.md) with fresh RAM for up to 100,000 SH-4 instructions. Use [Silicon with SH-4 support](https://github.com/CathedralOS/Silicon/pull/30) beside Nostalgia. Exit 0 reports a successful load. Read the stop reason to distinguish an instruction limit from an unsupported opcode or bus fault.
- Limits include 64 KiB hunks, 2048-byte cooked or 2448-byte CD units, CHGD or CHT2 track metadata, a primary descriptor at session sector 16, 16 MiB directories, 8 KiB configurations and 32 MiB boot files. Only contiguous files are supported. This physical LBA reader does not model CD audio playback, virtual pregaps, subchannel timing, Joliet or UDF.

## Verification

The Windows probe mapped two real PS2 files, SLUS_201.52 at `0x00100008` and SLPS_259.18 at `0x00100134`. It read boot files from the UK 102 Dalmatians disc and US Crazy Taxi and ChuChu Rocket! discs. A disc with audio at the requested volume sector was rejected. Repeated direct-entry runs across eight titles produced identical stop reports with Silicon `8642b50`. At that revision, six stopped on a read from `0xFF00001C` after seven instructions. Crazy Taxi stopped on a write to the same register after 24,200 instructions, and 18 Wheeler reached an unsupported `0x400E`. This diagnostic skips firmware and does not establish gameplay.

See the [libchdr header](https://github.com/rtissera/libchdr/blob/72db197125ab29f1ef3bec4066884ec0e10851c8/include/libchdr/chd.h) for the native API, [MAME's CD track offsets](https://github.com/mamedev/mame/blob/master/src/lib/util/cdrom.cpp) for physical versus stored frame counts and [ECMA-119](https://ecma-international.org/publications-and-standards/standards/ecma-119/) for directory records.
