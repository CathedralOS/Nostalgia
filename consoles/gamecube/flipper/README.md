# `gamecube/flipper` — Flipper Northbridge I/O Subsystems

Per-chip Flipper I/O register blocks composed by [`../flipper_io.omg`](../core/flipper_io.omg). All machines are statically crash-free (`reaches none`) and use hardware domains from [`../domains.omg`](../domains.omg) and `{silicon_core}/domains.omg`.

| File | MMIO Window | Responsibility |
| --- | --- | --- |
| [`pi_mi.omg`](pi_mi.omg) | `0x0C00_3000`, `0x0C00_4000` | Processor Interface (`PI_INTSR`/`PI_INTMR`, GP FIFO pointers, reset code) and Memory Interface (`MI`) 4-region MEM1 page protection. |
| [`vi_ai.omg`](vi_ai.omg) | `0x0C00_2000`, `0x0C00_6C00` | Video Interface (`VI`) raster timing, `DI0..DI3` interrupts, dynamic `VI_HSW`/`VI_VTR`/`VI_TFBL` XFB geometry + BT.601 YUYV 4:2:2 scanout, and Audio Interface (`AI`) stream counters. |
| [`di.omg`](di.omg) | `0x0C00_6000` | DVD Interface (`DI`) registers, cover-open abort handling, immediate commands (`Inquiry 0x12`, `RequestError 0xE0`, `StopMotor`), and external live `0xA8` sector-read DMA handoff (`DiscReadRequest::ReadSectors`). |
| [`si_exi.omg`](si_exi.omg) | `0x0C00_6400`, `0x0C00_6800` | Serial Interface (`SI`) 4-port JOYBUS controller polling and External Interface (`EXI`) 3-channel routing to Slot A/B Memory Cards, IPL Mask ROM, RTC, and Boot SRAM. |

A port can have a standard GameCube pad or a GBA link attached. Hosts supply the latest pad sample through `set_standard_pad`. The device handles identification, neutral calibration and direct reads. [Flipper I/O](../core/flipper_io.omg) polls enabled pads once per VI rollover. Subframe polling and rumble are not modeled. Bus reads acknowledge input while diagnostic reads leave it pending.

Live disc reads use a minimum startup interval of 2,048 emulated master cycles from the first DMA poll. This gives the submitting thread time to return before the completion interrupt. It approximates command startup and does not simulate seek or transfer speed. Polling more frequently leaves the deadline unchanged. The [I/O codec](../state/codec/io_state.omg) preserves this deadline and the latest pad sample. Prior snapshots remain readable. Snapshots using the new device tags require the updated decoder.
