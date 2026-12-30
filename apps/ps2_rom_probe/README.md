# PS2 ROM0 reset probe

Start the Emotion Engine at its reset vector using a supplied local firmware file, 32 MiB of zeroed EE RAM and a separate 2 MiB of zeroed IOP RAM. The probe opens the supplied files read-only. It never searches for sidecar files or writes to nonvolatile memory.

```sh
omega build --offline --compare-tests --build-dir build/ps2-rom apps/ps2_rom_probe/build.omg
build/ps2-rom/omega-program path/to/ROM0.bin 1000000
build/ps2-rom/omega-program path/to/ROM0.bin 1000000 --paired
build/ps2-rom/omega-program path/to/ROM0.bin 30000000 --paired --nvm path/to/matching.NVM
```

The default instruction limit is 100,000. The accepted range is 1 to 10,000,000 with the EE alone and 1 to 100,000,000 with `--paired`. Supply a raw 4 MiB ROM0. The [input checks](policy.omg) look for adjacent RESET and ROMDIR records, the RESET extent and a bounded directory length. This is a format check. It cannot establish authenticity, correct region or complete contents.

A report includes retired instructions, the next PC (or faulting PC), last opcode, access address and reason for stopping. A budget stop only describes how much execution was requested. A bus fault can indicate a missing device. The board runs the EE with modeled memory, serial, timer, display setup and DEV9 registers. By default the IOP stays idle. Add `--paired` after an explicit instruction limit to execute the IOP from the same ROM0 at one IOP cycle per eight EE ticks. The additional fields show IOP cycles, PC, last fetched opcode and fault address. An IOP bus fault stops both processors. Disc access, rendering and direct-entry services remain absent. See [PS2 board](../../consoles/ps2/README.md) for the memory contract.

For [read-only CD/DVD configuration](../../consoles/ps2/README.md#optional-read-only-configuration) add `--nvm` and a matching 1,024-byte NVM image after `--paired`. The probe selects the configuration layout from ROMVER. It cannot establish that a file came from the same console. Without this option the guest stops if it requests configuration access.

In paired mode `iop_biu` and `iop_dram` show the IOP's cache and DRAM configuration words when execution stops. The board retains those words for readback while keeping the installed memory size and bus timing fixed. See [IOP memory configuration](../../consoles/ps2/README.md#iop-memory-configuration).

In paired mode `cdvd_count` counts accepted [CD/DVD port](../../consoles/ps2/README.md#cdvd-startup-with-an-empty-tray) transactions. Once nonzero, `cdvd_cycle` reports the last access time in IOP cycles, `cdvd_address` gives its physical register, and `cdvd_read` or `cdvd_write` gives the byte. Result-port data appears as `cdvd_read=result` to keep configuration bytes out of reports. `cdvd_reads` counts consecutive reads of this register among CD/DVD accesses. Writes reset this count. A faulting command byte store also reports `cdvd_attempt` separately from the last accepted transaction. Compare counts between budgets to check for repeated polling.

The report includes the completed serial byte count (`serial_sent`). For a faulting SW to a memory controller RICM alias it also decodes the pending serial operation, register index and target device or broadcast. The [decoder](policy.omg) reads the source register of the stopped instruction. It does not print the data register or serial contents. Repeated stops at the same address can represent distinct setup operations. The fields describe the attempted operation, which may have failed because of timing, an unsupported setting or an unknown register.

## Optional paired ROM1

```sh
build/ps2-rom/omega-program path/to/console.ROM0 1000000 --paired --rom1 path/to/console.ROM1 --nvm path/to/console.NVM
```

Put `--rom1 <file>` immediately after `--paired` or `--paired-irq`, before the optional `--nvm`. Use matching dumps from the same console. The [loader](rom1.omg) checks that the supplied paths share an identical directory and filename stem, with `.BIN` or `.ROM0` for the boot image and `.ROM1` for the sidecar. Extension case is ignored. Names and structure cannot establish provenance.

Supported containers are 256 KiB, 512 KiB and 4 MiB. The loader inspects the first 16 KiB for aligned RESET and ROMDIR entries, a bounded directory and a terminating record. It sums 16-byte-aligned file extents and exposes only the initial ROM1 region up to 512 KiB. The summary reports `rom1_bytes` when attached. Missing or malformed explicit files fail before emulation. Without the flag, the original unmapped IOP fault remains in effect. See [the board contract](../../consoles/ps2/README.md#optional-iop-rom1).

## Diagnostic DMA interrupt reset

Substitute `--paired-irq` for `--paired` to start DMACINTEN at 1. The summary labels this experiment with `reset_dmacinten=1`. The normal paired run keeps the board default of zero. Both profiles use the same interrupt gates and guest register writes. The [register description](https://israpps.github.io/ps2tek/PS2/IOP/DMA.html) leaves the reset value unspecified. This option tests a hypothesis about cold reset.

## Long paired runs

For a requested budget above ten million instructions, [the probe](progress.omg) advances the same CPUs and memory in slices of up to ten million instructions. After execution it prints one `checkpoint` line per completed intermediate slice, followed by the usual `EE reset` summary. There are at most nine checkpoints. The final slice appears only in the summary, including when a guest fault occurs exactly at a slice boundary. Shorter runs retain the single-line format.

The final line on long paired runs includes [SIF0](../../consoles/ps2/README.md#iop-sif0-send) registers from both sides. `madr9`, `tadr9` and `tbcr9` are the IOP source cursor, next descriptor and remaining words. `ee_chcr5`, `ee_madr5` and `ee_qwc5` describe the EE destination channel, address and remaining quadwords. `ee_dstat` includes channel 5 status in bit 5 and its mask in bit 21. The probe samples controller state without reading packet contents.

Each checkpoint shows cumulative retired EE instructions, both PCs, IOP cycles and completed serial bytes. Long runs also show these fields at each checkpoint and on the final line.

| Field | Meaning |
| --- | --- |
| `msflag`, `smflag` | [SIF requests](../../consoles/ps2/README.md#sif-messages-and-flags) from the EE and IOP. Bit 16 is the hardware initialization flag. |
| `dpcr2` | IOP DMA priority and enable bits. Bits 11 and 15 enable SIF channels 9 and 10. |
| `chcr9`, `chcr10` | Channel controls. Bit 24 requests transfer. |
| `madr10`, `tbcr10` | SIF1 destination cursor and remaining payload words in the current block. |
| `dmacen`, `dmacinten` | IOP DMA enable and interrupt control. Interrupt control bit 0 enables channel interrupts and bit 1 suppresses the line. |
| `dicr`, `dicr2` | [IOP DMA interrupt registers](https://israpps.github.io/ps2tek/PS2/IOP/DMA.html). The first includes the computed master flag in bit 31. The second includes the channel 10 flag in bit 27. |
| `i_stat`, `i_mask`, `i_ctrl` | IOP interrupt status, mask and global enable. Bit 3 of the status records a DMA request. Sampling bypasses the read side effect of I_CTRL. |

These are snapshots. A transient request can be acknowledged between samples. Reading a flag at zero cannot distinguish an idle device from an already acknowledged request. No status sample consumes guest registers or creates a response.

## Interpreting slow firmware progress

Independent 30-million-instruction runs on the PS2 board at `13aa6a6` with Silicon `899df78` and matching local NVM files produced the following samples. The IOP issued 1,250,000 cycles per ten million EE instructions. At every sample DPCR2 read `0x0777FF77` and both SIF channel controls and flag words were clear.

| Firmware | Retired | EE PC | IOP PC | Serial bytes sent |
| --- | ---: | --- | --- | ---: |
| SCPH-39001 USA 1.60 | 10,000,000 | `0x9FC42940` | `0x000040A8` | 68 |
| SCPH-39001 USA 1.60 | 20,000,000 | `0x9FC42930` | `0x000040A8` | 68 |
| SCPH-39001 USA 1.60 | 30,000,000 | `0x800134A8` | `0x000040A8` | 177 |
| SCPH-70012 USA 2.00 | 10,000,000 | `0x9FC42940` | `0x000040AC` | 68 |
| SCPH-70012 USA 2.00 | 20,000,000 | `0x9FC42930` | `0x000040AC` | 68 |
| SCPH-70012 USA 2.00 | 30,000,000 | `0x800136C0` | `0x000040AC` | 177 |

A separate local instruction trace of SCPH-39001 with Silicon `0402fa4` identified a Count delay at `0x9FC42930`. The EE sampled CP0 Count every seven instructions, comparing the elapsed count to `0x00DC8000`. At instruction 10,000,004 the delta was `0x00386B0F`, placing the first passing comparison around instruction 20,753,271. The IOP repeatedly read MSFLAG at `0xBD000020` with I_CTRL accesses around the reads, consistent with [SIFMAN's initialization wait](https://github.com/ps2dev/ps2sdk/blob/88b94d2e9f33ac94eaa78cff827dcd7b7502bb8c/iop/system/sifman/src/sifman.c#L113-L140). At 30 million the EE polled serial FIFO occupancy at `0xB000F130`.

A separate 100-million budget on SCPH-39001 reproduced the 30-million sample, then stopped after 32,952,267 retired instructions on a halfword write to `0xBA000008` at `0x8000D3D8`. These runs establish firmware execution through a delay. Neither completed SIF synchronization nor firmware boot has been demonstrated.

A later SCPH-39001 paired reset with matching NVM reached a zero word write to `0x1000F510` after 44,904,910 EE instructions. Recording the [setup strobe](../../consoles/ps2/README.md#ee-memory-initialization) exposed a write of `0x40000000` to IPU_CTRL at 48,245,711. With [IPU reset](../../consoles/ps2/README.md#image-processing-unit), the next stop was a quadword input at `0x10007010` after 48,245,740 instructions. Both SIF flags read zero at each ten-million checkpoint and at the stop. Those samples do not rule out transitions between them.

With [IPU table loads](../../consoles/ps2/README.md#image-processing-unit), a diagnostic build confirmed the firmware completed both quantization matrices and had two quadwords queued before issuing SETVQ. The production paired run advanced to a halfword read from `0xBF803800` at EE PC `0x8000ED40` after 69,689,082 instructions. INTC command completion and table uploads alone do not establish SIF initialization, video decoding or boot.

A paired SCPH-39001 reset with the [retail MPU board ID](../../consoles/ps2/PROVENANCE.md#reset-io-and-ee-serial) reached an EE word write of `0x100` to `0xB000F240` after 77,619,018 instructions. With [SIF control](../../consoles/ps2/PROVENANCE.md#sif-control) and the SIF block-size write, the EE set MSFLAG to `0x00010000`. The IOP advanced to PC `0x00016D60` and attempted a word store to channel 10 CHCR at `0xBF801538` after 77,619,824 EE instructions. Before the channel 10 implementation the transfer start faulted with SMFLAG clear. Neither CPU receives a synthetic completion.

With [SIF1 reception](../../consoles/ps2/README.md#iop-sif1-receive), two SCPH-39001 paired repeats produced identical reports. At 77,742,455 retired EE instructions both flags were `0x00010000` and CHCR10 was `0x41000300`. An instrumented repeat counted one publication from each CPU, SMCOM `0x00019600` and zero received tags or payload words. The EE stopped on a [SetupThread syscall](https://github.com/ps2dev/ps2sdk/blob/master/ee/kernel/include/syscallnr.h#L72-L73) at PC `0x00082064` with `v1=0x3C`. This earlier build stopped before exception entry. The evidence establishes initialization and an armed listener. Payload movement is verified separately with synthetic guests.

With guest syscall entry, a paired SCPH-39001 run stopped after 82,006,039 EE retirements at PC `0x00084148` on [CACHE DHWBIN](https://studylib.net/doc/28989088/ee-insns) targeting `0x00093700`. An instrumented repeat observed `v1=0x3C` at the first entry and the common vector at `0x80000180`. It counted 166 syscall entries and 166 retired ERETs from that point. SMFLAG reached `0x00030000` at the stop. The receiver consumed no SIF1 tags or payload. These checkpoints show guest firmware executing its own handlers. They do not establish completed boot.

With the [IOP SIF0 sender](../../consoles/ps2/README.md#iop-sif0-send), local SCPH-39001 USA 1.60 and SCPH-70012 USA 2.00 resets with matched NVM and `--paired-irq` both reached a 100-million budget. Channel 9 finished at MADR `0x19888` with TBCR zero. EE channel 5 finished at MADR `0x93660` and `0x935E0` respectively, both with QWC zero and CHCR `0x90000084`. D_STAT `0x00A00060` still had the channel 5 interrupt flag and mask set. These runs show a completed DMA transfer under the experimental reset profile. They do not establish firmware boot or servicing of the EE interrupt.

## Exit codes

| Exit | Meaning |
| --- | --- |
| 0 | Generated a guest report, including guest stops |
| 1 | File open or read failed |
| 2 | Invalid arguments |
| 3 | Wrong size or directory header |
| 4 | Allocation failed |
| 5 | Unreadable or wrong-sized NVM, or unsupported ROMVER |
