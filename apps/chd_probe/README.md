# Reading PS2 and Dreamcast CHDs

With a GD-ROM profile that enables [revision bytes](../../consoles/dreamcast/README.md#optional-revision-byte-reads), add `--pvr-low-byte` after the flash, queue and font switches and before `--ip-bin` or field capture. This assumes a byte read of PVR REVISION returns `0x11`. Existing revision profiles still assume `0x00`. The probe prints the assumption in either case.

For [GD-ROM disc bootstrap](../../consoles/dreamcast/README.md#optional-disc-bootstrap), append `--ip-bin` after the GD-ROM profile and optional flash, queue and font switches, before tracing or field capture. For example, `340000000 --gdrom-g2apro-zero-pad-extended --with-flash --ip-bin --dump-field` executes the on-disc IP.BIN with synthetic system initialization. The default remains direct executable entry. The licensing screen comes from the platform bootstrap and does not establish a game boot.

This opt-in Windows x86-64 probe reads CHD v5 media using a native [libchdr](https://github.com/rtissera/libchdr/tree/72db197125ab29f1ef3bec4066884ec0e10851c8) build. The native dependency is confined to [host/chd](../../host/chd). No external DLL is required for the pure [track](../../media/discs/formats/chd_tracks.omg) and [ISO 9660](../../media/discs/formats/iso9660.omg) tests.

## Initial store queue contents

To probe a missing [ROM font vector](../../consoles/dreamcast/README.md#optional-rom-font-vector), append `--with-romfont` after any flash and queue options and before tracing or field capture. For example, `65000000 --gdrom-g2apro-zero-pad-extended --with-flash --with-romfont --dump-field` enables address lookup and locking. No font data is supplied. The sweep runner accepts the same flag and records it in the launch profile. Use a fresh output directory when changing it.

For a GD-ROM direct launch, append `--with-zero-sq` after the profile and optional `--with-flash`, before any `--with-romfont`, field capture or tracing. For example, `65000000 --gdrom-g2apro-zero-pad-extended --with-flash --with-zero-sq --dump-field` starts both SH-4 queues with eight zero words each. The report names this assumption. The default still stops if a first transfer depends on unwritten words. Both modes perform the usual MMU checks and submit all 32 bytes to the destination.

## Build and run

For a private 128 KiB [Dreamcast flash device](../../consoles/dreamcast/README.md#optional-flash-service) alongside SYSINFO and GD-ROM, use `--gdrom-flash` in place of `--gdrom`. To add the same device to any other GD-ROM profile, supply the instruction count and append `--with-flash` after the profile, before an optional field dump or `--trace-window`. For example, `150000000 --gdrom-g2apro-zero-pad-extended --with-flash` retains the selected AICA diagnostic behavior and installs the FLASHROM vector at `0x8C0000B8`. Both forms opt in explicitly. Duplicate requests are rejected. The call count includes handled requests that return errors. Changes last for the current run. No flash file is read or written.

Use PowerShell from the Nostalgia root with Git, CMake, MSVC and Omega on PATH. Build the pinned release locally. The host reads the decoded Win64 header layout from that revision.

```powershell
git clone https://github.com/rtissera/libchdr.git build/libchdr
git -C build/libchdr checkout --detach 72db197125ab29f1ef3bec4066884ec0e10851c8
cmake -S build/libchdr -B build/chd-native -A x64 -DCHDR_WANT_TESTS=OFF -DBUILD_SHARED_LIBS=ON
cmake --build build/chd-native --config Release --target chdr --parallel 1
omega build --offline --compare-tests --build-dir build/disc-tests media/discs/build.omg
omega build --offline --compare-tests --build-dir build/chd-probe apps/chd_probe/build.omg
Copy-Item build/chd-native/Release/chdr.dll build/chd-probe/
./build/chd-probe/omega-program.exe 'D:\Games\title.chd'
./build/chd-probe/omega-program.exe 'D:\Games\title.chd' 2000000
./build/chd-probe/omega-program.exe 'D:\Games\dreamcast.chd' 10000000 --sysinfo
./build/chd-probe/omega-program.exe 'D:\Games\ps2.chd' 10000000 --kernel
./build/chd-probe/omega-program.exe 'D:\Games\ps2.chd' 10000000 --kernel-rom 'D:\Firmware\ROM0.bin'
```

The optional second argument sets a per-run instruction limit. Ordinary runs accept one to nine decimal digits in the range 1–100,000,000. Dreamcast runs with `--gdrom` or any of its variants accept up to 200,000,000. Field dumps and trace windows also accept ten-digit budgets up to 4,294,967,295. The default is 100,000. Invalid values and extra arguments return exit 1. Each invocation starts with fresh state. To check a possible startup wait, compare a short run with the same disc and flags at a higher limit. Compare completed transfers, interrupts and service calls alongside the PC. A limit alone cannot distinguish loading, waiting or rendering. PS2 kernel runs above 10,000,000 also print SIF commands, flags and both channel controls. Direct entry leaves the IOP idle by default.

For PS2, append `--kernel` after the optional limit to opt into [direct-entry startup services](../../consoles/ps2/README.md). The default runner stops at the first syscall. In service mode an accepted syscall consumes one budget unit. Positive guest handlers installed by SetSyscall execute under the remaining budget. The probe prints the number of completed services and the last completed selector. If a guest handler is still running or faulted, `active` and `target` identify its selector and entry address. The PC and address below identify the current instruction and access. A rejected or unimplemented syscall remains at its original PC. In service mode, the syscall stop line shows the low 32 bits of a0 through a3. A nonzero `handler` field on a syscall exception identifies a registered target whose invocation was refused. Passing the flag for a Dreamcast image is an error.

The probe uses one read-only handle and one cached hunk per reader. Close the reader before reusing its storage. A missing track, unreadable sector, malformed directory record or unsupported image causes a failed read. Discard the destination buffer after failure. Diagnostics identify the failed stage, including opening or decoding track metadata, finding the expected ISO root, reading the boot path and locating the executable. A missing root can indicate a different track layout. It does not establish image corruption.

- PS2 discs use the root `SYSTEM.CNF` and its `BOOT2` path. For the final executable file, the probe uses the little-endian length as [PS2SDK CDVDMAN](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/cdvd/cdvdman/src/cdvdman.c#L2932-L2946) does. Directory lengths and both sector-address copies must still agree. Multi-extent files, interleaved records and extents exceeding the disc remain unsupported. The [ELF loader](../../consoles/ps2/README.md) validates the complete file before writing to 32 MiB of fresh RAM. The first PC is the mapped entry point. The board then attempts the requested number of R5900 instructions. Inspect the separate stop PC, opcode, branch slot, exception fields and syscall register when present. This requires a sibling [Silicon checkout with quadword support](https://github.com/CathedralOS/Silicon/pull/34).
- Dreamcast GD-ROMs use the high-density volume at LBA 45016. Read the IP.BIN header at LBA 45000, look up the named file, then enter the [Dreamcast board](../../consoles/dreamcast/README.md) with 16 MiB of fresh RAM, 8 MiB of video RAM and 2 MiB of wave memory for the requested SH-4 instruction limit. The [sector adapter](gd_media.omg) stages a 16 MiB window outside the console. It starts with the boot sector at FAD 45150. When an incomplete PIO packet or G1 DMA request needs additional data, it subtracts the 150-frame lead-in and fetches whole 2048-byte sectors from the mounted data tracks. Each retry resumes the pending access under the original retirement limit. A failed read, unsupported track, out-of-range request or repeated fault with the same resident data returns the guest stop without posting completion. Use current [Silicon](https://github.com/CathedralOS/Silicon) beside Nostalgia.
- For a raw CHT2 image, [disc selection](gd_media.omg) checks the final track at INDEX 01 for a valid Dreamcast header and a Mode 2 Form 1 sector. The [reader](../../host/chd/reader.omg) uses its absolute MSF address to locate the final session. Its primary volume descriptor is 16 sectors later. ISO extents can refer to earlier data tracks. The original CHD frame offsets remain intact, including four-frame alignment. The probe checks the complete named file extent and reports a separate unsupported CD bootstrap stop. Reading that file is not sufficient for direct SH-4 execution. The probe does not run the system boot ROM.
- Limits include 64 KiB hunks, 2048-byte cooked or 2448-byte CD units, CHGD or CHT2 track metadata, a primary descriptor at session sector 16, 16 MiB directories, 8 KiB configurations and 32 MiB boot files. Only contiguous files are supported. This physical LBA reader does not model CD audio playback, virtual pregaps, subchannel timing, Joliet or UDF.

When the Dreamcast IP.BIN peripheral field identifies Windows CE, the probe reports the separate leading sector at `0x8CE01000` and enters the following code at `0x8C010000`. The raw file name does not select this layout.

Dreamcast reports include the number of accepted external interrupts, the currently asserted IRL mask, SH-4 INTEVT and SR, the raw pending normal sources and the union of enabled normal sources at levels 2, 4 and 6. An accepted interrupt counts even if fetching its handler faults. INTEVT can also reflect an internal interrupt or a guest write. These diagnostics identify interrupt activity without treating a budget stop as a failure.

For both systems, exit 0 reports a successful load. Read the stop reason to distinguish an instruction limit from an unsupported opcode, exception or bus fault. These are direct-entry diagnostics that skip firmware. Reaching the instruction limit can also mean the CPU is looping.

For Dreamcast, append `--sysinfo` to install an optional [system information routine](../../consoles/dreamcast/README.md#optional-system-information) with a fixed synthetic console ID (`TEST0001`) and property bytes (`00000`, ASCII). The probe places the ID and properties in the system information record at `0x8C000068` before the first instruction. This makes them available to programs that read the record directly. The probe prints when this profile is active. The default leaves the vector empty. The flag cannot be combined with `--kernel` or used on PS2 images. The routine supplies only SYSINFO initialization and ID lookup. Reaching a later instruction still does not demonstrate gameplay.

For Dreamcast, `--gdrom` enables the same synthetic system information profile and [GD-ROM services](../../consoles/dreamcast/README.md#optional-gd-rom-services). It reports the number of accepted calls. At an unsupported request the probe also prints R4 through R7 and PR. Use this flag alone after the optional instruction limit. The ordinary and `--sysinfo` modes leave GD-ROM service vectors untouched.

To compare [revision-byte behavior](../../consoles/dreamcast/README.md#optional-revision-byte-reads), replace `--gdrom` with `--gdrom-revisions`. The probe prints the two assumed values when active. Ordinary `--gdrom` keeps the documented register widths. Neither profile establishes the response of a physical console to undocumented reads.

The Dreamcast [ARM7DI sound CPU](../../consoles/dreamcast/README.md#aica-sound-cpu) starts after a guest reset and release sequence. When active the probe prints its steps, cycles and PC. On an ARM fault the direct-entry line gives the SH-4 resume PC followed by the ARM opcode, fault address and ARM PC. For a baseline with the same revision and SB_G2APRO assumptions but no ARM execution, use `--gdrom-g2apro-zero-noarm`.

When a DSP program runs, the report shows the number of completed [AICA effect samples](../../consoles/dreamcast/README.md#aica-dsp-execution). On a DSP stop the probe reports the slot and, for missing wave RAM, the byte offset. These counters describe arithmetic execution only. The board still lacks active channel synthesis and final audio mixing.

Use `--gdrom-g2apro-zero` to add [assumed zero reads of SB_G2APRO](../../consoles/dreamcast/README.md#optional-g2-protection-register-reads) to the revision-byte profile. The `-noarm`, `-pad` and `-pad-extended` variants share this assumption. The remaining profiles reject reads of this write-only register.

Use `--gdrom-g2apro-zero-pad` to add [diagnostic AICA write capture](../../consoles/dreamcast/README.md#aica-ring-setup-and-diagnostic-writes). It records writes to the two DSP padding ranges and both EXTS slots without exposing readback. The report includes total and nonzero captured writes, the last captured offset and the raw ring control. This profile can pass unsupported writes. Report the profile with any resulting trace and compare against `--gdrom-g2apro-zero` at the same budget.

The experimental `--gdrom-g2apro-zero-pad-extended` profile also records writes to the undocumented AICA slot at `0x45C8`. The trailing write count is a subset of the total. Captured data never reaches the guest or audio pipeline. Compare against `--gdrom-g2apro-zero-pad` at the same budget to identify progress that depends on this assumption.

```powershell
./build/chd-probe/omega-program.exe 'D:\Games\dreamcast.chd' 135000000 --gdrom-revisions
./build/chd-probe/omega-program.exe 'D:\Games\dreamcast.chd' 135000000 --gdrom-g2apro-zero
```

The latter command [samples the final field](dc_field.omg) once without advancing the emulated clock. It reports inactive or unavailable output separately. For a valid field it prints the width, height, first ARGB pixel and number of pixels differing from the first, all in hexadecimal. A count of zero indicates a uniform field at that instant. A nonzero count alone cannot establish gameplay.

The default [empty G2 expansion profile](../../consoles/dreamcast/README.md#empty-expansion-bus) raises the CPU timeout error and assumes zero read data for an unconnected Area 0 expansion target. Writes have no recipient. If this occurs, the probe prints total timeouts, write timeouts, the first and last bus addresses, the final width in bytes and ISTERR at the stop. For a direct comparison use `--gdrom-strict-g2` in place of `--gdrom`. This keeps the same service vectors and stops on the first unmapped expansion access.

The profile mounts a table of contents from CHD track metadata for GETTOC2 and drive status. It requires two low-density tracks starting at FAD 150 for the first, followed by a high-density data track at FAD 45150. Stored pregaps advance the track start and trailing PAD reduces its exclusive end. Alignment frames in CHD storage have no effect on the reported positions. The adapter rejects overlapping tracks, nonzero postgaps and nonzero pregaps without stored frames.

DMAREAD uses the same CHD sector window as the packet interface. A missing window pauses the high-level request at the server call. The probe refills it while preserving the guest instruction budget. If the refill fails, the report identifies the missing sectors. Diagnostics show cumulative bytes copied and the latest DMA request's FAD, count and physical RAM destination. A reported transfer verifies neither firmware boot nor gameplay.

PIOREAD_STREAM_EX also uses the window and may request only part of a sector. The probe reports total PIO bytes separately from the current stream's starting FAD, length in sectors, consumed bytes and pending transfer bytes. A stream in progress can be waiting on the guest's own SH-4 exception handler to install a mapping.

When Dreamcast execution stops on an unsupported `0xFxxx` instruction, the probe prints the SH-4 floating-point control register (FPSCR), communication register (FPUL) and exception event register (EXPEVT). Use FPSCR to distinguish single and double precision. EXPEVT can describe an earlier exception. The probe reads these registers without retrying the instruction.

### Dreamcast sweep and replay

Run `nostalgia_chd_probe --sweep <disc-directory> <plan> [first-row]`. Each row starts a fresh direct-entry session with a new console, memory and private flash. Keep plans and output local. The probe prints the row, the usual device diagnostics and a final verdict for each attempt. It continues after a failed row and exits with a failure if any attempted row failed.

The [plan reader](sweep/plan.omg) accepts a nonempty UTF-8 file up to 4 MiB, without a BOM or header. Use LF or CRLF and one space between fields. The rest of the line is a single CHD filename, including any spaces or commas. Choose one of these forms per line.

```text
steps profile chd_sha1 - filename.chd
steps profile chd_sha1 pc width height argb_sha256 filename.chd
```

- Use a decimal budget from 1 through 4294967295. The probe checks the 40 hexadecimal digits of the SHA-1 stored in the CHD v5 header before opening the disc. This checks identity only. It does not verify the entire image.
- All profiles use `--gdrom-g2apro-zero-pad-extended --with-flash`. For direct entry use `base` for those options alone, `sq` for zero-filled store queues, `font` for the synthetic ROM font vector, `both` for both additions or `pvr` for `--pvr-low-byte`.
- To run the disc bootstrap, use `ip` for `--ip-bin` or `ip-sq` for `--with-zero-sq --ip-bin`. The latter seeds the SH-4 store queues before the bootstrap starts. Both use [synthetic system initialization](../../consoles/dreamcast/README.md#optional-disc-bootstrap). The platform licensing screen alone does not establish a game boot.
- A dash requests discovery. `Sweep observed` includes early guest faults and blank fields. A nonuniform field produces an ARGB SHA-256. Inspect the [field capture](#dreamcast-field-capture) for recognizable game content before using it as a reference.
- For regression checks enter the stop PC as eight hexadecimal digits without a prefix, the width and height in decimal and the digest as 64 hexadecimal digits. `Sweep matched` requires a budget stop at that exact tick and PC, matching dimensions and identical nonuniform composed pixels. Opaque replay is unavailable in this mode.

To resume, supply the one-based number of the first row to rerun, including an interrupted row. Earlier rows are skipped without a verdict. Keep the plan and binaries unchanged when combining partial logs. Use disjoint plan files for concurrent runs.

### Dreamcast field capture

Append `--dump-field` to an explicit GD-ROM budget and profile to sample the displayed field at the stop. Use `--dump-opaque` separately to replay the current PowerVR list without the translucent layer. Both support up to 4,294,967,295 steps and are mutually exclusive with tracing. Replay copies VRAM into the now idle sector workspace after execution. It requires matching RGB565 display and render targets and a valid list. It reports the scene as an opaque replay because the current list may differ from the last completed draw.

Each dump includes up to 32 hexadecimal ARGB words per `ARGB` line. The checksums below cover the unpadded A,R,G,B bytes in row order. Use your own CHD path.

To inspect a field, redirect one run to a plain text file, then use the probe's [bitmap converter](field_file.omg). Keep both files local. This example uses PowerShell 7.

```powershell
$disc = 'D:\Games\Sekai Fushigi Hakken! Troia (Japan).chd'
$probe = './build/chd-probe/omega-program.exe'
& $probe $disc 700000000 --gdrom-g2apro-zero-pad-extended --with-flash --dump-field > build/field.txt
& $probe --field-bmp build/field.txt build/field.bmp
```

The converter requires one complete field in an ASCII or UTF-8 report of at most 64 MiB, with at most 4,194,304 pixels. It creates a new top-down RGB bitmap and refuses to overwrite an existing file. The printed digest covers the original ARGB bytes, including alpha. The output identifies whether the source was a composed scanout or a diagnostic opaque replay.

To inspect the earlier opaque replay, run the probe again with a shorter budget.

```powershell
& $probe $disc 165000000 --gdrom-g2apro-zero-pad-extended --with-flash --dump-opaque > build/opaque.txt
& $probe --field-bmp build/opaque.txt build/opaque.bmp
```

The two commands capture different points in startup. They require Silicon's SH-4 FIPR support. With a local disc, synthetic flash and the experimental AICA profile, these were the observations.

| Steps | Capture | Result | ARGB SHA-256 |
| --- | --- | --- | --- |
| 700,000,000 | Displayed field | 640×480 Japanese memory-card warning at PC `0x8C01793A`, 53,925 nonblack pixels | `af180baac0cd6c364629f3cc665c94e6c4bb57dad8ac7fa4a0077d522702bef5` |
| 165,000,000 | Opaque replay | Textured character at PC `0x8C01792C`, 50,836 nonblack pixels. The displayed field is black here. | `3b0a19118c9d94030c13417d72092108ca6d580af6b087ad80a3a22c211facc7` |

The first command reads the displayed framebuffer after the guest draws [all layers](../../consoles/dreamcast/README.md#textured-meshes-and-translucent-overlay). No controller input or firmware image is needed. The warning asks for a memory card with at least 15 free blocks. This direct-entry run does not establish firmware boot or gameplay.

### Dreamcast GD trace window

Append `--trace-window <start> <count>` after an explicit GD-ROM profile and instruction budget. For example, this run logs ticks 50000 through 50015 and continues to the original stop or budget.

```powershell
./build/chd-probe/omega-program.exe 'D:\Games\dreamcast.chd' 100000 --gdrom --trace-window 50000 16
```

Trace and field dump options extend the GD-ROM budget ceiling to 4,294,967,295. Start is a zero-based decimal tick. Use `0` for the first tick. Count is 1–4096. The requested window must fit inside the budget. Early stops can produce a partial or empty trace. The probe keeps the current sector window and retries media fetches without emitting duplicate ticks.

Each `SH4` row uses hexadecimal fields. The tick and PC identify the start of a functional board step. All other fields describe its result, including the next PC, SR, stack pointer, procedure register, R0–R7 and exception registers. SR bit 30 selects privileged execution. Exception registers can retain previous values. Check the actual control transfer before attributing a fault. The trace includes both privilege levels and counts accepted interrupt and service steps under the same rules as the uninterrupted probe. Keep logs with guest state in an ignored local build directory.

### PS2 drawing diagnostics

Every PS2 direct-entry run supplies 4 MiB of initially zero GS local memory to the [flat sprite path](../../consoles/ps2/README.md#flat-sprites-and-local-memory). When rendering starts, the probe reports completed sprites and covered pixels since the last GS reset. Pixels include any partial sprite and can include clears of already-zero memory. These counters do not measure distinct framebuffer changes or prove that a game displayed a frame. The probe releases the GS memory after reporting.

### Optional PS2 kernel data

Use an explicit instruction limit followed by `--kernel-rom <ROM0>` to run the same services with a local 4 MiB PS2 boot ROM. The probe opens the file read-only and extracts the raw KERNEL module using its ROMDIR. A missing or malformed module fails the load. The reported byte count excludes alignment padding. The probe never loads the module from the network or writes it out.

This is still direct ELF entry. The board copies kernel data to low EE RAM and mirrors SetSyscall into a recognized table. With a recognized table the board zeroes reserved data up to the first patch page and can execute the supplied [SIF register routines](../../consoles/ps2/README.md#sif-register-routines-in-a-supplied-kernel). With this flag the EE skips firmware reset and the IOP stays idle. A bus fault inside a routine identifies the unresolved hardware access. ELF segments must start at or above physical `0x000FC000` to leave the seeded kernel and callback stack intact. Keep ROMs and reports local.

To execute an IOP from reset alongside the ELF, use one of these commands with an explicit limit.

```powershell
./build/chd-probe/omega-program.exe 'D:\Games\ps2.chd' 10000000 --kernel-rom-paired 'D:\Firmware\ROM0.bin' --nvm 'D:\Firmware\ROM0.NVM'
./build/chd-probe/omega-program.exe 'D:\Games\ps2.chd' 10000000 --kernel-rom-paired-offline 'D:\Firmware\ROM0.bin' --nvm 'D:\Firmware\ROM0.NVM'
```

Both [paired direct-entry profiles](../../consoles/ps2/README.md#direct-entry-with-a-reset-iop) retain the complete ROM0 and a separate 2 MiB of zeroed IOP RAM. Use the first command for strict kernel dispatch and the second for the disconnected DECI2 service. The optional `--nvm` works only after the ROM0 path on paired runs. The [shared reader](../ps2_probe_io/nvm.omg) takes a matching, read-only 1,024-byte image and reads three configuration banks using ROMVER. The caller must verify the match. Without it the IOP can fault on CD/DVD configuration.

Paired reports always include IOP cycles, PC, DMA channel controls, SIF mailbox values and EE channel controls. For an IOP fault inspect the IOP opcode and address separately from the EE stop PC. Starting the EE at the ELF skips its firmware setup, which can leave the processors waiting for different SIF flags. Neither profile seeds a handshake or supplies an IOP DMA response. Use the [ROM probe](../ps2_rom_probe/README.md) to run both processors from reset.

For a disconnected debug service use `<image.chd> <instructions> --kernel-rom-deci2-offline <ROM0>`. This opts into [one local DECI2 socket](../../consoles/ps2/README.md#disconnected-deci2) when the supplied Deci2Call slot shares a handler with unused slots. The extra report gives the number of local calls, their most recent request and the current socket and protocol. Zero calls means the local service handled nothing. Use `--kernel-rom` for a strict comparison with the supplied routines.

## Verification

Ten Windows CE discs in a 150-disc Dreamcast sample previously faulted at address `0x18` on the first instruction, interpreting data as opcode `0x1AD6`. With split loading and Silicon `8aafb61`, two runs of these ten discs with `10000000 --sysinfo` produced identical stop reports and exit codes. Nine reached an unsupported translation-enable write at `0xFF000010` after 16,026–22,187 instructions. One reached an unsupported zero instruction at `0xAC0010F0` after 15 instructions. An ordinary GD-ROM control retained its previous stop. This covers initial instruction execution only.

With [guest syscall registration](https://github.com/CathedralOS/Nostalgia/pull/35), a 10,000,000-step `--kernel` probe stopped at selector `0x83` for Ape Escape 2, Area 51 and Contra: Shattered Soldier. The registered targets were `0x003A54C8`, `0x003B12B0` and `0x005EF520` respectively. Crash Twinsanity stopped earlier at SetupThread with the automatic stack address and zero size. The rejection preserves the original syscall state.

A 100,000-instruction check of 152 US Dreamcast images with Nostalgia `8f94493` and Silicon `26a9e84` recorded 115 budget stops, 22 earlier execution stops and 15 inspection failures. Seventeen images faulted before retiring any instruction. The new stage diagnostics localized all 15 inspection failures to reading the expected ISO root. These counts describe a specific local sample and instruction budget.

### Previous runs

With Silicon `4cd7ca0` and Nostalgia's [initial startup services](https://github.com/CathedralOS/Nostalgia/pull/25), a local sample of 20 PS2 images at the ten-million-step limit yielded 15 stops at syscall `0x3C` in raw mode. The same 15 reached `0x40` after two serviced calls with `--kernel`. Both Nexus discs and both Burnout discs reached the step limit. Champions of Norrath failed the ELF overlap check. Two independent service runs produced identical stop reports and exit codes.

The [PS2 quadword runner](https://github.com/CathedralOS/Nostalgia/pull/21) with [Silicon c47b31b](https://github.com/CathedralOS/Silicon/commit/c47b31b81b438b9b098d27954ef51af869438a32) produced identical console output and exit codes on two runs of 13 PS2 and 11 Dreamcast game images at both the default and 2,000,000-instruction limits. An audio-only negative control failed inspection in both runs. This checks repeatability of the stop reports only.

| System | Default limit | 2,000,000 instructions |
| --- | --- | --- |
| PS2 | Three reached the limit. Ten stopped at `0x00000011`. | Ace Combat 04, Ape Escape 2 and Area 51 reached syscall `0x3C` at PC `0x00100064`. Ten had the same instruction stop. |
| Dreamcast | Nine reached the limit. Two hit bus faults. | Eight reached the limit. 18 Wheeler, Crazy Taxi and Ikaruga hit bus faults at `0xA30100C0`, `0xFFA00008` and `0xFFD8000C` respectively. |

The [PS2SDK syscall table](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/syscallnr.h) identifies `0x3C` as SetupThread. The processor reports the exception and leaves the service unhandled.

### Earlier baselines

The Windows probe mapped two real PS2 files, SLUS_201.52 at `0x00100008` and SLPS_259.18 at `0x00100134`. It read boot files from the UK 102 Dalmatians disc and US Crazy Taxi and ChuChu Rocket! discs. A disc with audio at the requested volume sector was rejected. Repeated direct-entry runs across eight titles produced identical stop reports with Silicon `8642b50`. At that revision, six stopped on a read from `0xFF00001C` after seven instructions. Crazy Taxi stopped on a write to the same register after 24,200 instructions, and 18 Wheeler reached an unsupported `0x400E`. With [Silicon fec149b](https://github.com/CathedralOS/Silicon/commit/fec149b61973a99bbcef3ae6a9b2e55a6b11c24f), six of those discs reached the 100,000-instruction limit. Crazy Taxi reached address `0xFF000010` and 18 Wheeler stopped on `0x406A`.

At the same revision, two runs of eleven PS2 discs gave identical reports. Three stopped at `0x7C400000`, six at `0x70000C28`, and both Armored Core Nexus discs failed the overlap check. These observations describe the initial scalar runner. They do not establish gameplay.

## References

See the [libchdr header](https://github.com/rtissera/libchdr/blob/72db197125ab29f1ef3bec4066884ec0e10851c8/include/libchdr/chd.h) for the native API, [MAME's CD track offsets](https://github.com/mamedev/mame/blob/master/src/lib/util/cdrom.cpp) for physical versus stored frame counts and [ECMA-119](https://ecma-international.org/publications-and-standards/standards/ecma-119/) for directory records.
