# PS2 ROM0 reset probe

Start the Emotion Engine at its reset vector using a supplied local firmware file, 32 MiB of zeroed EE RAM and a separate 2 MiB of zeroed IOP RAM. The probe opens the supplied files read-only. It never searches for sidecar files or writes to nonvolatile memory.

```sh
omega build --offline --compare-tests --build-dir build/ps2-rom apps/ps2_rom_probe/build.omg
build/ps2-rom/omega-program path/to/ROM0.bin 1000000
build/ps2-rom/omega-program path/to/ROM0.bin 1000000 --paired
build/ps2-rom/omega-program path/to/ROM0.bin 10000000 --paired --nvm path/to/matching.NVM
```

The default instruction limit is 100,000. The accepted range is 1 to 10,000,000. Supply a raw 4 MiB ROM0. The [input checks](policy.omg) look for adjacent RESET and ROMDIR records, the RESET extent and a bounded directory length. This is a format check. It cannot establish authenticity, correct region or complete contents.

A report includes retired instructions, the next PC (or faulting PC), last opcode, access address and reason for stopping. A budget stop only describes how much execution was requested. A bus fault can indicate a missing device. The board runs the EE with modeled memory, serial, timer, display setup and DEV9 registers. By default the IOP stays idle. Add `--paired` after an explicit instruction limit to execute the IOP from the same ROM0 at one IOP cycle per eight EE ticks. The additional fields show IOP cycles, PC, last fetched opcode and fault address. An IOP bus fault stops both processors. Disc access, rendering and direct-entry services remain absent. See [PS2 board](../../consoles/ps2/README.md) for the memory contract.

For [read-only CD/DVD configuration](../../consoles/ps2/README.md#optional-read-only-configuration) add `--nvm` and a matching 1,024-byte NVM image after `--paired`. The probe selects the configuration layout from ROMVER. It cannot establish that a file came from the same console. Without this option the guest stops if it requests configuration access.

In paired mode `iop_biu` and `iop_dram` show the IOP's cache and DRAM configuration words when execution stops. The board retains those words for readback while keeping the installed memory size and bus timing fixed. See [IOP memory configuration](../../consoles/ps2/README.md#iop-memory-configuration).

In paired mode `cdvd_count` counts accepted [CD/DVD port](../../consoles/ps2/README.md#cdvd-startup-with-an-empty-tray) transactions. Once nonzero, `cdvd_cycle` reports the last access time in IOP cycles, `cdvd_address` gives its physical register, and `cdvd_read` or `cdvd_write` gives the byte. Result-port data appears as `cdvd_read=result` to keep configuration bytes out of reports. `cdvd_reads` counts consecutive reads of this register among CD/DVD accesses. Writes reset this count. A faulting command byte store also reports `cdvd_attempt` separately from the last accepted transaction. Compare counts between budgets to check for repeated polling.

The report includes the completed serial byte count (`serial_sent`). For a faulting SW to a memory controller RICM alias it also decodes the pending serial operation, register index and target device or broadcast. The [decoder](policy.omg) reads the source register of the stopped instruction. It does not print the data register or serial contents. Repeated stops at the same address can represent distinct setup operations. The fields describe the attempted operation, which may have failed because of timing, an unsupported setting or an unknown register.

| Exit | Meaning |
| --- | --- |
| 0 | Generated a guest report, including guest stops |
| 1 | File open or read failed |
| 2 | Invalid arguments |
| 3 | Wrong size or directory header |
| 4 | Allocation failed |
| 5 | Unreadable or wrong-sized NVM, or unsupported ROMVER |
