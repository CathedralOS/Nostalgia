# Xbox 360 guest probe

Build and run from the Nostalgia root with a sibling Silicon checkout that
includes `processors/ppc64`.

```powershell
omega build --offline --build-dir build/xbox360 apps/xbox360_probe/build.omg
./build/xbox360/omega-program.exe --demo
./build/xbox360/omega-program.exe path/to/guest.bin
```

The demo stores all ones at the last eight bytes of 512 MiB RAM, clears r3,
loads the doubleword into r3 and stops on sc after five retired instructions.

To replay the [mixed guest](../../consoles/xbox360/tests/extended.omg)
from PowerShell 7.1 or later, run the following in the same directory.

```powershell
$hex = @'
38800040 38a00050 38c00060 c0200040
c0400050 ec61102a d0600070 100020cf
102028cb 17e00cbe 17ff043f 13e031cf
80600060 80e00070 7ce31a78 44000002
3f800000 40000000 40400000 40800000
40000000 40400000 40800000 40a00000
'@
[IO.File]::WriteAllBytes((Join-Path (Get-Location) 'build/xbox360/mixed.bin'), [Convert]::FromHexString(($hex -replace '\s','')))
./build/xbox360/omega-program.exe build/xbox360/mixed.bin
```

This program adds 1 and 2 with scalar floating point and computes
`[3, 8, 15, 24]` with VMX128 registers 96, 65 and 127. It XORs the first
vector result with the scalar result. Expect 15 retired instructions,
PC 60 and r3 equal to zero at sc.

## Plaintext homebrew

Build a synthetic XEX and check the complete file path with Python 3.10+.

```powershell
python tools/xbox360/xex.py build/xbox360/stack.xex
./build/xbox360/omega-program.exe build/xbox360/stack.xex
python -B tools/xbox360/test_launch.py build/xbox360/omega-program.exe
```

The [builder](../../tools/xbox360/xex.py) wraps a small stack and VMX128 test.
Expect seven retired instructions and r3 equal to 42. Use `--raw` for a fully
stored image or `--program` for your own PPC guest linked at 0x82001000.
This produces an unsigned test container for this emulator.

## Launch from a disc

Pass a single-file `.iso` in any mode. The [XGD reader](../../host/probe_io/xgd.omg)
checks extracted XDVDFS, XGD2 and XGD3 layouts. Only a validated `default.xex`
can enter the loader. The runner stops at an encrypted header before reading
the payload. Raw files and plaintext executables are limited to 16 MiB.
The disc itself can exceed 4 GiB. A plaintext disc guest can open, read and close
files under `game:\` through the [disc service](disc.omg). Only paths
within that image are accepted. The image must stay unchanged during
execution and replay. The probe checks the image size for each request.
The limit is 1024 open or read calls per CPU budget.

```powershell
python -B -m tools.xbox360.launch.sweep build/xbox360/omega-program.exe path/to/library --output launch.json
python -B -m tools.xbox360.launch.verify build/xbox360/omega-program.exe
python -B -m tools.xbox360.launch.disc build/xbox360/omega-program.exe
```

The [sweep](../../tools/xbox360/launch/sweep.py) probes each ISO and XEX
in a separate process, recording the initial stop and trying first-frame
replay on a system call or GPU submission. A positive presentation requires
an actual capture and a matching replay. Exit 6 is a pre-execution stop.
The [fixtures](../../tools/xbox360/launch/verify.py) use a temporary sparse
disc to check large offsets. Windows requires fsutil and a sparse-capable volume.

A standalone file beginning with XEX2 uses the
[virtual window](../../consoles/xbox360/README.md). All other inputs are
flat big-endian PPC64 programs of at least four bytes. For flat programs the probe places the guest at address zero and starts thread 0 there.
RAM outside the image and all registers start at zero. There is no stack
setup or guest access to host services. The instruction budget is 100,000.
The report prints the stopping thread's decimal PC, instruction word, access address and the primary thread's r3.

## Run Overlook

[Overlook](../../tools/xbox360/launch/overlook.py) builds a small test ISO
containing a plaintext XEX and a separate scene file. Use a new output path.

```powershell
python -B -m tools.xbox360.launch.overlook build/xbox360/Overlook.iso
./build/xbox360/omega-program.exe --replay 1 build/xbox360/Overlook.iso build/xbox360/Overlook.ppm
```

The [guest](../../tools/xbox360/launch/disc.py) verifies its title ID via
XAM, allocates pages, creates a suspended worker and resumes it. The
worker opens `game:\Scenes\lights.bin`, reads a marker and the vertex list,
checks EOF, closes the handle and checks that another read fails. The
parent waits, translates the returned buffer to a physical GPU address
and submits the triangle list. Replay runs that sequence twice from
the same checkpoint. The ISO contains no pre-rendered image.

## Frame capture

Build and run [Apogee](../../tools/xbox360/apogee/README.md) for an orbital
scene with programmable Xenos shaders and tiled textures. For a guest loop
that transforms vertices on the PPC64 using VMX128, run
[Copperwing](../../tools/xbox360/copperwing/README.md).

The [board](../../consoles/xbox360/README.md) accepts PM4 through the
linked video ring or a direct homebrew system call. Frame modes supply
16 MiB of RAM and allow two million CPU instructions
per frame. Select a count from 1 through 3600.

- `--capture N guest.xex output.ppm` writes the Nth frame as binary P6.
- `--replay N guest.xex output.ppm` checkpoints the machine before the Nth
  frame and renders that frame twice, comparing RGBA and full state hashes.
- `--stream N guest.xex` emits N consecutive P6 frames on binary stdout.

For an independent pixel check, run
`python -B tools/xbox360/test_frames.py build/xbox360/omega-program.exe`.
It generates an animated test guest and compares every RGB byte with a
floating-point reference, including clipped triangles and depth ordering.

For [programmable draws](../../consoles/xbox360/xenos/shader/README.md),
run `python -B -m tools.xbox360.xenos.verify build/xbox360/omega-program.exe`
from the repository root. It builds temporary XEXs and checks projected UVs,
constant updates, texture addressing, filtering and rejection diagnostics.

| Exit | Meaning |
| --- | --- |
| 0 | System call stop |
| 2–5 | Usage, allocation, input or demo validation error |
| 6 | Encrypted XEX |
| 7 | Invalid or unsupported XEX imports |
| 8 | Invalid or unsupported XEX layout or image |
| 10 | Budget exhausted |
| 11 | Unsupported instruction |
| 12 | Access fault |
| 13 | Invalid board state |
| 14 | CPU stop before presentation |
| 15 | Invalid target or GPU stop |
| 16 | Capture output error |
| 17 | Snapshot or replay failure |
| 18 | Pending GPU submission outside frame mode |
| 19 | Invalid disc layout or missing default.xex |

Use the [board guide](../../consoles/xbox360/README.md) for scheduling and
snapshots. For games, use [disc_probe](../../media/xbox/README.md) to
inspect title metadata without attempting launch.
