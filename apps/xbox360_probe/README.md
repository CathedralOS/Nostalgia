# Xbox 360 scalar guest probe

Build and run from the Nostalgia root with a sibling Silicon checkout that
includes `processors/ppc64`.

```powershell
omega build --offline --build-dir build/xbox360 apps/xbox360_probe/build.omg
./build/xbox360/omega-program.exe --demo
./build/xbox360/omega-program.exe path/to/guest.bin
```

The demo stores all ones at the last eight bytes of 512 MiB RAM, clears r3,
loads the doubleword into r3 and stops on sc after five retired instructions.

A supplied file is a flat big-endian PPC64 program of 4 bytes through
16 MiB. The probe places it at address zero and starts thread 0 there.
RAM outside the image and all registers start at zero. There is no stack
setup or guest access to host services. The instruction budget is 100,000.
The report prints decimal PC, instruction word, access address and r3.

| Exit | Meaning |
| --- | --- |
| 0 | System call stop |
| 2–5 | Usage, allocation, input or demo validation error |
| 10 | Budget exhausted |
| 11 | Unsupported instruction |
| 12 | Access fault |
| 13 | Invalid board state |

Use the [board guide](../../consoles/xbox360/README.md) for scheduling and
snapshots. For games, use [disc_probe](../../media/xbox/README.md) to
inspect title metadata. This executable accepts only freestanding code.
