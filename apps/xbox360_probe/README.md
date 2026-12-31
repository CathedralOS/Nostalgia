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

A standalone file beginning with XEX2 uses the
[virtual window](../../consoles/xbox360/README.md). All other inputs are
flat big-endian PPC64 programs of at least four bytes. For flat programs the probe places the guest at address zero and starts thread 0 there.
RAM outside the image and all registers start at zero. There is no stack
setup or guest access to host services. The instruction budget is 100,000.
The report prints the stopping thread's decimal PC, instruction word, access address and the primary thread's r3.

## Frame capture

The [board](../../consoles/xbox360/README.md) accepts PM4 through the
linked video ring or a direct homebrew system call. Frame modes supply
16 MiB of RAM and allow two million CPU instructions
per frame. Select a count from 1 through 3600.

- `--capture N guest.xex output.ppm` writes the Nth frame as binary P6.
- `--replay N guest.xex output.ppm` checkpoints the machine before the Nth
  frame and renders that frame twice, comparing RGBA and full state hashes.
- `--stream N guest.xex` emits N consecutive P6 frames on binary stdout.

See [programmable draws](../../consoles/xbox360/xenos/shader/README.md) for supported shader operations.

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
