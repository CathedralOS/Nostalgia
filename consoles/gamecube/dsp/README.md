# `gamecube/dsp` — Macronix 16-bit DSP (LLE + HLE uCode + ARAM DMA)

Pure-Omega, statically crash-free (`reaches none`) implementation of the GameCube Macronix 16-bit DSP (`0x0C00_5000`), combining genuine LLE silicon execution with retail HLE uCode mailbox handshakes and ARAM/Audio DMA.

| File | Responsibility |
| --- | --- |
| [`dsp.omg`](dsp.omg) | Top-level `DspState` MMIO facade (`0x0C00_5000`), LLE/HLE step bridge (`dsp_step_cycles_with_aram`), ARAM DMA engine (`dsp_service_aram_dma`), and Audio Interface DMA timer (`dsp_step_audio_dma`). |
| [`lle.omg`](lle.omg) | Macronix 16-bit DSP LLE core state (`DspCoreRegs`, 4 KiW IRAM/DRAM, 40-bit `AC0`/`AC1`/`PROD`, circular `AR`/`IX`/`WR`, `ST0..ST3` hardware stacks, register bank `0x00..0x1F`, Accelerator ARAM I/O `0xFFD1..0xFFDD`, and DSP-side mailboxes). |
| [`lle_exec.omg`](lle_exec.omg) | Macronix 16-bit DSP LLE ISA execution engine (`MUL`/`MAC`/`MADD`/`MSUB`, 40-bit ALU & shifts, zero-overhead `LOOP`/`BLOOP`/`LOOPI`/`BLOOPI`, circular `LRR`/`SRR`, `MRR`, and conditional flow). |
| [`ucode.omg`](ucode.omg) | DSP `HashEctor` uCode CRC classifier, 8-entry DSP→CPU mailbox FIFO queue, and retail Zelda Default / Zelda Light / AX / CARD / GBA / ROM mailbox state machines. |
| [`ax.omg`](ax.omg) | Advances looping PCM16 playback positions in GameCube AX voice parameter blocks on accepted command lists. |
