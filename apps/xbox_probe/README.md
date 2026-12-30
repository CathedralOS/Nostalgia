# Original Xbox preload, homebrew and reset probe

Use a development build of Omega that supports `--compare-tests`. Run these commands from the repository root with sibling Silicon available. Pass an extracted XISO whose game partition begins at offset zero.

```powershell
omega build --offline --compare-tests --build-dir build/xbox-probe apps/xbox_probe/build.omg
build/xbox-probe/nostalgia_xbox_probe.exe 'path/to/game.iso'
build/xbox-probe/nostalgia_xbox_probe.exe --split 'path/to/game.1.iso' 'path/to/game.2.iso'
```

For local 7z collections, the [disc sweep](../../tools/xbox/README.md) records a preload result for each disc and separates incomplete downloads.

Use `--split` for exactly two nonempty parts of the same partition in order. The reader uses the first file's length as the boundary and resolves descriptor, root table and executable reads across it. It neither scans for siblings nor joins the files on disk. Preloading validates only the ranges read. It cannot establish that the remaining assets are intact.

The probe opens the image read-only. It reads one volume descriptor, up to 4 MiB of root directory data and up to 64 MiB for `default.xbe`. It frees the directory buffer before reading the payload. The [shared reader](../../host/probe_io/xiso.omg) uses 64-bit offsets and reads in chunks of at most 64 KiB. It also powers the [header-only inspector](../../media/xbox/README.md).

The [board](../../consoles/xbox/README.md) validates every section before writing to the 64 MiB guest RAM window. It copies the headers and preloaded sections, clears their uninitialized tails and leaves deferred regions untouched. Both byte counts exclude the headers. XISO mode releases RAM after mapping and never runs guest code.

## Standalone homebrew

Run the [built-in two-section sample](sample.omg) without a disc or firmware. For your own standalone XBE, use the virtual entry address from your linker map or symbols. Substitute your own address for the example below.

~~~powershell
build/xbox-probe/nostalgia_xbox_probe.exe --demo 12
build/xbox-probe/nostalgia_xbox_probe.exe --homebrew 'path/to/program.xbe' 0x11010 100000
~~~

The file-backed command requires both an explicit entry and a positive step limit up to 10,000,000. Each number accepts decimal or a `0x` prefix with at most ten characters total. The probe never recovers or guesses an entry from the XBE. It opens the file read-only with a 64 MiB cap. [Guest startup](../../consoles/xbox/console.omg) requires a file-backed executable byte in a preloaded section. It validates the complete image including deferred reservations against the space below the stack.

The guest runs in Silicon’s x86 interpreter with a fresh 64 MiB RAM allocation, flat 32-bit addressing and a zeroed 64 KiB stack at the top of RAM. ESP starts at `0x04000000`. The guest receives no arguments or return address. There is no host native launch, Xbox kernel service, import binding, TLS initialization, on-demand loading or attached disc. Use a freestanding program with an explicit HLT endpoint. Ordinary SDK applications requiring kernel startup will encounter missing services. The stack reservation prevents image overlap on load. Runtime memory accesses use the ordinary board map without page guards.

The sample pushes a color, calls a drawing routine, writes two pixels into zero-fill memory, updates PCRTC_START, returns, restores ESP and reads back the display address. The probe checks the stack and two A8R8G8B8 scanout values after HLT. Expected output at 12 steps is

~~~text
Xbox guest entry=69648 stack_top=67108864 loaded=2 deferred=0 copied_bytes=74 zeroed_bytes=8118
limit=12 retired=12 pc=69668 esp=67108864 eax=73744 display_start=73744 halted
pixel0=4294934528 pixel1=4278223103
~~~

At 11 steps the same sample stops immediately before HLT with PC 69667 and exit 16. Each budget unit is one Silicon step. A repeated string instruction may take several steps to retire. Diagnostics show the final PC, ESP, EAX, display start and retirement count. For faults they include the address, vector, port or opcode when Silicon provides it. A halt alone makes no claim about gameplay, successful initialization or picture accuracy.

## Guest-programmed scanout

Use binary stdout redirection, for example in PowerShell 7.4 or later. The commands through `--swizzle` use built-in guests. The final command accepts a freestanding program with an entry from its own build, under the same rules as `--homebrew`.

~~~powershell
build/xbox-probe/nostalgia_xbox_probe.exe --bars 400000 > build/xbox-bars.ppm
build/xbox-probe/nostalgia_xbox_probe.exe --blit 642317 > build/xbox-blit.ppm
build/xbox-probe/nostalgia_xbox_probe.exe --clear 561307 > build/xbox-clear.ppm
build/xbox-probe/nostalgia_xbox_probe.exe --triangle 614473 > build/xbox-triangle.ppm
build/xbox-probe/nostalgia_xbox_probe.exe --depth 614494 > build/xbox-depth.ppm
build/xbox-probe/nostalgia_xbox_probe.exe --texture 614512 > build/xbox-texture.ppm
build/xbox-probe/nostalgia_xbox_probe.exe --blend 614506 > build/xbox-blend.ppm
build/xbox-probe/nostalgia_xbox_probe.exe --zclear 691303 > build/xbox-zclear.ppm
build/xbox-probe/nostalgia_xbox_probe.exe --arrays 614492 > build/xbox-arrays.ppm
build/xbox-probe/nostalgia_xbox_probe.exe --indexed 614492 > build/xbox-indexed.ppm
build/xbox-probe/nostalgia_xbox_probe.exe --uv 614516 > build/xbox-uv.ppm
build/xbox-probe/nostalgia_xbox_probe.exe --swizzle 614516 > build/xbox-swizzle.ppm
build/xbox-probe/nostalgia_xbox_probe.exe --frame 'path/to/program.xbe' 0x11010 400000 > build/xbox-frame.ppm
~~~

The [CPU color bars guest](bars.omg) programs the [CRTC, pixel format and framebuffer address](../../consoles/xbox/README.md#linear-display-reads). It uses repeated x86 stores into the high RAM alias to draw eight fading bars at 640×480 with 16 bytes of padding per row. The host verifies the mode and all 307,200 pixels against an independent RGB calculation before emitting the picture. The app tests also replay the same instructions on an 8×4 image and check the pixels, padding, step count and display phase.

The full CPU guest reaches HLT at 335,064 steps and 31,704 retired instructions. Each repeated store takes one step per pixel. At one fewer step the probe exits with code 16 and writes no pixels. The complete PPM is 921,615 bytes including its header.

The [blit guest](blit_guest.omg) draws the same pattern off-screen, submits 19 words to PFIFO, then polls CACHE1 GET until NV09F finishes copying all 307,200 pixels to the display. The guest uses the [linear image copy](../../consoles/xbox/README.md#linear-image-copy) path and waits for all 13 methods. At 642,317 steps the PPM matches the CPU result byte for byte. At 642,316 steps the probe returns 16 with no frame. An 8×4 replay test checkpoints RAM and the console three pixels into the copy.

The [clear guest](clear_guest.omg) programs a 640×480 display with 64 padding bytes per row. The x86 code issues 28 push-buffer words and polls for 19 completed methods. Only [NV097 color clears](../../consoles/xbox/README.md#nv097-color-clears) write framebuffer pixels. A full background is followed by an orange rectangle extending past the right and bottom edges. The last rectangle changes red and blue across both earlier colors, preserving green and alpha. The host independently checks all 307,200 scanout pixels. At 561,307 steps the probe emits the complete frame. At one step less it returns 16 with no output. A compact test restores four pixels into the clipped clear and checks the final pixels, raw alpha, padding and timing.

The [triangle guest](triangle_guest.omg) reuses the background clear, sends a red apex and green and blue base vertices through [NV097 immediate methods](../../consoles/xbox/README.md#nv097-immediate-triangles), then polls for 21 completed methods. The GPU writes every framebuffer pixel. The test assumes screen-space positions and direct diffuse output. It does not execute shaders. The host checks all 307,200 scanout values using the triangle’s horizontal spans and color gradients. The guest halts after 614,473 steps. One fewer step returns 16 and emits no image. An 8×4 regression restores during the third row and checks shared state, edge samples, raw alpha, row padding and timing.

The [depth guest](depth_guest.omg) submits 56 push words and polls for 33 completed methods. Two oversized triangles cover the 640×480 frame with opposite winding. The first writes orange and Z = 1000 + 2x with ALWAYS. The second offers cyan at Z = 1320 + y with LESS. The independent probe checks every displayed color and every little-endian depth value against these planes, including orange on the line of equality. Color and Z16 occupy separate ranges of a shared read/write DMA object at pitches 2,624 and 1,344 bytes. The guest halts at 614,494 steps. At 614,493 the probe returns 16 with no frame. The 8×4 fixture scales the second plane to Z = 1004 + y and restores both RAM and console during the second draw. See the [Z16 assumptions](../../consoles/xbox/README.md#nv097-z16-and-z24s8-depth-tests).

The `--texture` variant submits 90 words and waits for 50 methods. It sets up a [linear texture](../../consoles/xbox/README.md#nv097-linear-textures) for the second triangle. Four rows of four ARGB texels sit at DMA A offset 512, with 64 bytes between rows. The oversized triangle spans U from −3 to 13 and V from 0 to 8. Transparent checkerboard texels discard before LESS. The probe calculates the expected colors using eight horizontal intervals and four rows, including repeated edge columns. It checks every pixel and Z16 value before emitting a 640×480 frame at 614,512 steps. One fewer step returns 16 without output. The compact replay restores mid-triangle, varies a pending texel in RAM and checks padding. An overlapping color target stalls before the first textured write.

The `--blend` variant programs [alpha testing and blending](../../consoles/xbox/README.md#nv097-alpha-test-and-blending) in 76 push words and polls for 43 completed methods. The cyan triangle’s alpha rises from 0 at the top to 240 at twice the frame height. Samples at or below 30 leave orange and Z untouched even where LESS would pass. For higher alpha, passing samples blend cyan over orange with source alpha and its complement. The host checks all 307,200 colors and depths using a direct row gradient and the difference between the two colors. At 614,506 steps the guest emits the verified image. One fewer step returns 16 without output. The 8×4 replay also checks the masked framebuffer alpha byte and pitch padding.

The `--zclear` variant inserts a [Z16-only clear](../../consoles/xbox/README.md#nv097-z16-and-z24s8-clears) between those same draws, for 72 push words and 41 completed methods. It disables depth testing and the draw write mask, clears x = 160–479 and y = 120–359 to Z = 23 using `0xABCD0017`, then reenables both controls. The cyan triangle now fails LESS throughout this rectangle, leaving the orange pixels intact. The probe verifies every color and depth value including the unchanged area outside. The 8×4 test checkpoints after the first of two cleared rows, checks the untouched next row and padding, then replays through the second triangle. At 691,303 steps the full guest emits the verified image. One fewer step returns 16 without an image.

The [array guest](array_guest.omg) uses [NV097 DRAW_ARRAYS](../../consoles/xbox/README.md#nv097-vertex-arrays) to fill the frame with two triangles. It starts at index 1 and fetches six records with 12-byte stride, taking XY from DMA A and BGRA from DMA B. Only rasterization writes framebuffer pixels. The host checks the mirrored gradient using distances along each screen axis. Red falls with the larger distance, blue rises with the smaller and green tracks their absolute difference. The guest halts at 614,492 steps. At 614,491 it returns 16 without an image. An 8×4 test restores during triangle one, splits execution across the next fetch and also changes a pending vertex to verify a live RAM read.

The indexed guest draws the same two triangles as a strip with four distinct vertices. It submits indices 2, 1, 3 and 6 through a non-increasing ARRAY_ELEMENT16 packet. The two records skipped between indices 3 and 6 hold off-screen coordinates. After 19 methods the guest halts at 614,492 steps with the same 307,200 independently checked pixels as `--arrays`. One step less emits no frame. The compact test checkpoints in the middle of the second index pair while the first triangle is rasterizing, then restores and splits execution at the last vertex fetch.

The `--uv` guest sends the same strip through [texture coordinate array 9](../../consoles/xbox/README.md#nv097-vertex-arrays) in DMA B, using the 4×4 pitched texture from `--texture` in DMA A. The guest submits 56 words and waits for 31 completed methods. Each of 16 texels covers a 160×120 block. The host verifies every RGB value directly from the block coordinates. At 614,516 steps the guest halts and emits a frame. One step less returns 16 with no image. The 8×4 replay checks raw alpha, padding and display phase and changes the pending fourth UV pair to confirm that the GPU reads the coordinates at fetch time.

The `--swizzle` guest reuses the strip with normalized UVs and an [8×4 Morton-ordered texture](../../consoles/xbox/README.md#nv097-swizzled-textures). The texture occupies the last 128 bytes of DMA A. The guest leaves a mismatched linear rectangle and pitch programmed. The host checks all 307,200 pixels against 32 independently calculated 80×120 color blocks. At 614,516 steps it emits the frame. One step earlier it returns 16 with no image. The compact replay changes the pending bottom-left texel after the checkpoint. A separate guest shortens the DMA range by one byte and stalls before the first textured store.

Each frame command emits one binary PPM (P6) on stdout only after HLT and successful scanout. All built-in frame guests apply independent pattern checks. A short budget or invalid guest display emits no frame. Use `--homebrew` for text diagnostics on a file-backed guest. The built-in tests require no kernel or firmware.

### Controller S to NV097 replay

The [controller regression](controller_tests.omg) runs with the normal probe `--compare-tests` build. It combines the [board USB fixture](../../consoles/xbox/tests/usb.omg) with the compact clear guest. The fixture preloads endpoint 0 descriptors and a short x86 extension in low RAM. The guest assigns address 5, sets configuration 1 and schedules endpoint 1 IN in frame 4. The test advances emulated time to one tick before polling, saves the console and RAM, and injects Controller S pressures. It requires no physical controller, firmware or game.

The next guest instruction crosses the poll deadline. The guest reads the 20-byte report’s A/B/X/Y pressure word from `0xC04` into EAX and writes it to the second clear color in the push buffer at `0x12050`. Only NV097 writes the framebuffer. With A at 122, B at 45 produces `0xFF002D7A` inside the rectangle. Substituting X at 211 produces `0xFFD3007A`. The test checks DMA completion, the guest register, packet and cached operand, framebuffer bytes and all 32 pixels. Restoring before the poll and splitting the draw mid-row must reproduce the image and CPU, USB and display timing.

## Firmware reset

Pass the flash image first and the 512-byte MCPX boot ROM second. The probe opens both read-only and allocates fresh zeroed guest RAM. It accepts 256, 512 and 1024 KiB flash images. Size checks alone cannot identify the firmware.

```powershell
$probe = 'build/xbox-probe/nostalgia_xbox_probe.exe'
& $probe --reset 'path/to/flash.bin' 'path/to/boot.bin'
& $probe --reset-nv2a 'path/to/flash.bin' 'path/to/boot.bin' 40000000
& $probe --reset-nv2a-128 'path/to/flash.bin' 'path/to/boot.bin' 40000000
& $probe --reset-nv2a 'path/to/flash.bin' 'path/to/boot.bin' 40000000 'path/to/eeprom.bin'
```

The optional argument after the boot ROM sets the step budget from 1 through 100,000,000 in decimal or hexadecimal. The default is 100,000. Execution stops on the first unhandled CPU exit. A repeated string instruction can consume multiple steps per retirement.

An optional filename after an explicit budget supplies a [serial EEPROM](../../consoles/xbox/README.md#mcpx-smbus). Only an exact 256-byte image is accepted. The probe opens it read-only and uses an in-memory copy. The diagnostic reports the transfer count as `eeprom_reads` and omits the SMBus payload and general protection register dump when the EEPROM is attached. Treat EEPROM files and traces as private. Without the file the board still stops on the first EEPROM transaction.

To attach a hard disk, supply its filename after the EEPROM.

```powershell
& $probe --reset-nv2a 'path/to/flash.bin' 'path/to/boot.bin' 40000000 'path/to/eeprom.bin' 'path/to/hdd.qcow2'
```

The probe reads a standalone [QCOW2 v3 image](../../media/xbox/README.md#original-xbox-hard-disk) up to 4 GiB into memory. The virtual disk can be larger. Each run starts with a fresh [IDE journal](../../consoles/xbox/README.md#ide-storage) for up to 32,768 sector writes. The probe discards it at exit. `ata_reads` and `ata_writes` count disk sectors. Identification data does not increase those counters.

Append one XISO or two consecutive parts to mount a DVD. The probe opens each part read-only and loads the combined image in memory. Supply a nonempty multiple of 2,048 bytes, up to 9 GiB. No image conversion or guest file injection occurs.

```powershell
& $probe --reset-nv2a 'flash.bin' 'boot.bin' 40000000 'eeprom.bin' 'hdd.qcow2' 'game.iso'
& $probe --reset-nv2a 'flash.bin' 'boot.bin' 40000000 'eeprom.bin' 'hdd.qcow2' 'game.1.iso' 'game.2.iso'
```

`dvd_packets` counts complete command packets. `dvd_opcode` identifies the latest command and `dvd_unknown` records the latest unsupported operation. `dvd_sectors` counts completed read blocks. `dvd_lba` is the first block of the most recent completed read. A readiness command alone gives no evidence of a sector transfer or game execution.

### Observed reset progress

The local Complex 4627 and MCPX 1.0 pair produced these results with a 40-million-step budget.

| Mode | RAM | Instructions retired | First stop |
| --- | ---: | ---: | --- |
| `--reset` | 64 MiB | 482 | NV2A BAR0 store at offset `0x10B0` |
| `--reset-nv2a` without EEPROM | 64 MiB | 25,110,272 | First EEPROM read |
| `--reset-nv2a-128` without EEPROM | 128 MiB | 25,110,707 | First EEPROM read |
| `--reset-nv2a` with reference EEPROM | 64 MiB | 25,216,594 | ATA control port `0x3F6` |
| `--reset-nv2a-128` with reference EEPROM | 128 MiB | 25,217,029 | ATA control port `0x3F6` |
| `--reset-nv2a` with reference EEPROM, HDD and empty tray | 64 MiB | 25,330,907 | APU control register |
| `--reset-nv2a` with reference EEPROM, HDD and XISO | 64 MiB | 25,330,445 | APU control register |
| `--reset-nv2a-128` with reference EEPROM, HDD and XISO | 128 MiB | 25,330,880 | APU control register |

For the [PIC watchdog](../../consoles/xbox/README.md#pic-boot-watchdog), run `--reset-nv2a` with step budgets `361862`, `362155` and `362195`. The expected `pic_boot` states are `waiting`, `partial` and `verified`. These checkpoints cover the first challenge read, the first reply write and the completed exchange. The BIOS supplies both reply bytes.

Both [startup diagnostics](../../consoles/xbox/README.md#nv2a-startup-diagnostic) record the GPU setup, use zero strap pins and capture the auxiliary SMBus port. The 64 MiB diagnostic recorded eight writes and four reads to the absent bank and PIC reports 15 and 240. The expanded profile used actual backed RAM for these accesses and reported 255 and 0. Neither profile changes the XBE loader.

Both runs disabled the MCPX overlay and completed 48 memory setup writes. The [kernel image check](diagnostics.omg) reads the PE32 header at physical `0x10000` after execution, using the [early kernel mapping](https://xboxdevwiki.net/Boot_Process). It checks the signatures, architecture, expected base, extent and entry RVA. A matching header adds `kernel_entry`, `kernel_bytes` and `pc_in_kernel`. The last field compares the linear PC with the image range. It does not walk page tables or confirm that initialization finished.

Both profiles found the same 636,160-byte image with entry point `0x8005504C`. A far jump at `0x80055736` installs a code segment with inclusive `cs_limit` of `0xBFFFFFFF`. The kernel loads a bounded FS descriptor at `0x8005574A`, probes for an optional Super I/O board, writes system port B and accesses the [CMOS clock](../../consoles/xbox/README.md#legacy-lpc-ports). The kernel programs [PIT channel 0](../../consoles/xbox/README.md#legacy-interrupts) for 1 kHz (`pit_reload=1125`). Both profiles read and write back PCI configuration space, enable the host AGP command and program the NV2A request queue. They enable [PM1 control and timer events](../../consoles/xbox/README.md#lpc-power-management), read the NV2A revision and request the standard A/V cable code. Both record one PIT pulse before the first EEPROM request.

The reference EEPROM was a local 256-byte image from an xemu profile with the same ROM pair. The kernel read 128 words and wrote zero to [ATA device control](https://wiki.osdev.org/ATA_PIO_Mode#Device_Control_Register). The next linear PC was `0x80024F32`. This is the stopping point without an attached disk.

With an 8 GiB virtual HDD the kernel selected UDMA mode 2 on both devices, read one disk sector and wrote one sector to the in-memory journal. It then issued ATAPI PACKET (`0xA0`) to port `0x1F7` with the DVD drive selected. The kernel sends TEST UNIT READY. An empty tray causes a second packet, REQUEST SENSE. With the Capcom vs. SNK 2 EO XISO mounted it checks readiness, writes to port `0x72` and PIC register `0x0B`, and takes a device-not-available exception at `0x80052E1C`. The guest handles that exception and reaches the [APU front-end control register](https://github.com/xemu-project/xemu/blob/master/hw/xbox/mcpx/apu/apu_regs.h#L30) at `0xFE801100` before reading any DVD sectors. Kernel initialization is incomplete.

The result depends on the EEPROM. A second generated image also received 128 reads but selected PIC LED sequence `0xA0` and reached the step budget. No specific cause is established. Neither EEPROM is bundled.

Numbers in the report are decimal. For a PCI port exit, the report includes the selected bus, device, function and byte offset including the port lane. A stopped output includes the operand in `value`. Unsupported instructions report the opcode. General protection faults include ECX, EAX and EDX to diagnose register accesses.

Reset reports also include the CPU’s saved code selector (`cs`), hidden segment base (`cs_base`), instruction offset (`ip`), linear instruction address before paging (`linear_pc`) and default code width (`code_bits`). The hidden base matters at reset, where `F000:FFF0` starts at linear `0xFFFFFFF0`. A restartable bus fault retains the faulting instruction’s position. A completed port instruction leaves the next position. The report reads CPU state without fetching instructions or accessing devices.

For reset and direct guest runs, a bus fault on an unmapped NV2A data transfer through a live BAR0 adds `nv2a=load` or `nv2a=store`, `bar0_offset` and `width` in bytes. Only a store includes the width-limited CPU operand in `value`. Instruction fetches, disabled or unforwarded windows, BAR sizing probes and unrelated memory faults retain the ordinary address report. The diagnostic never completes a transfer.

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
| 0 | Preload mapping completed, reset produced a report or guest reached HLT |
| 1 | Open, metadata or read failure |
| 2 | Missing or invalid arguments |
| 3 | Invalid or truncated volume |
| 4 | Malformed or oversized root, directory in place of a file, or invalid extent |
| 5 | No root `default.xbe` |
| 6 | Executable exceeds 64 MiB |
| 7 | Host allocation failed |
| 8 | Invalid header or section table |
| 9 | Invalid section range |
| 10 | Virtual byte ranges overlap |
| 11 | Image falls outside guest RAM or overlaps the reserved stack |
| 12 | More than 256 sections |
| 13 | Reset ROM or EEPROM size mismatch |
| 14 | Entry is outside preloaded, executable file bytes |
| 15 | CPU fault, unhandled I/O, interrupt or unsupported instruction |
| 16 | Guest step limit reached before HLT |
| 17 | Built-in sample halted with incorrect stack or scanout |
| 18 | Unsupported or invalid programmed display |
| 19 | Frame row write failed |
| 20 | Unsupported disk header, size or geometry |
| 21 | Empty, oversized or misaligned DVD image |

## Regression checks

The compact [packed depth replay](tests.omg) submits two overlapping draws with a combined Z24S8 clear in between. A checkpoint splits the clear across rows. Both executions check all 32 displayed colors, stored depth values and stencil bytes against the two depth planes, including a stencil sentinel outside the clear.

The app tests checkpoint the sample inside its call and replay the remainder in split windows. They verify the saved return address, argument, restored stack, display pixels and retirement count. A second synthetic guest faults on the first byte beyond RAM. The app build above compares native and Psi results on [a synthetic game partition](tests.omg), malformed mappings and input limits. Its 516-byte executable ends exactly at the partition boundary. It loads one section, defers one, copies four bytes and clears twelve. Check the shared reader separately for large file offsets, truncated tables and invalid directory entries.

```powershell
omega build --offline --compare-tests --build-dir build/probe-io host/probe_io/build.omg
```
