# PS2 ROM0 reset probe

Start the Emotion Engine at its reset vector using a supplied local firmware file and zeroed RAM. The probe only opens the named file for reading. It makes no changes to sidecar files or nonvolatile memory.

```sh
omega build --offline --compare-tests --build-dir build/ps2-rom apps/ps2_rom_probe/build.omg
build/ps2-rom/omega-program path/to/ROM0.bin 1000000
```

The default instruction limit is 100,000. The accepted range is 1 to 10,000,000. Supply a raw 4 MiB ROM0. The [input checks](policy.omg) look for adjacent RESET and ROMDIR records, the RESET extent and a bounded directory length. This is a format check. It cannot establish authenticity, correct region or complete contents.

A report includes retired instructions, the next PC (or faulting PC), last opcode, access address and reason for stopping. A budget stop only describes how much execution was requested. A bus fault can indicate a missing device. The board runs the EE alone, with no IOP, disc, graphics setup or direct-entry service emulation. See [PS2 board](../../consoles/ps2/README.md) for the memory contract.

| Exit | Meaning |
| --- | --- |
| 0 | Generated a guest report, including guest stops |
| 1 | File open or read failed |
| 2 | Invalid arguments |
| 3 | Wrong size or directory header |
| 4 | Allocation failed |
