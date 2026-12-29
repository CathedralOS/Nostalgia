# `wii/hollywood` — Hollywood SoC, Crypto DMA & Dual-CPU IPC

Silicon register blocks and hardware DMA engines of the Nintendo Wii Hollywood SoC (`0x0D00_0000` / `0x0D80_0000`).

| File | Responsibility |
| --- | --- |
| [`hollywood.omg`](hollywood.omg) | **Entry point**: Hollywood control registers (`HW_AHBPROT`, `HW_MEM2_PROT`, `HW_PPCIRQ*`, `HW_ARMIRQ*`, `HW_TIMER`/`HW_ALARM`, `HW_GPIOB`, sticky `HW_BOOT0`, `HW_RESETS`) and NAND/AES/SHA/OHCI/SD0 controllers. |
| [`crypto.omg`](crypto.omg) | Hardware FIPS 180-4 SHA-1 (`0x0D03_0000`) and FIPS 197 AES-128-CBC (`0x0D02_0000`) DMA engines over MEM1/MEM2 slices. |
| [`ipc.omg`](ipc.omg) | Authentic Broadway ↔ Starlet hardware IPC mailbox (`0x0D00_0000`), `X1/X2/Y1/Y2` doorbells, cross-CPU IRQ lines, and `IpcDeadlock` detection. |
