# Disconnected serial ports

Each connector has separate transmit, receive and control registers in [ports.omg](ports.omg). [Sega’s Technical Overview, pages 72–75](https://www.backoldgaming.com/data/medias/files/documents/Genesis_Technical_Overview.pdf#page=72) defines the register locations, access modes, direction overrides and status bits.

| Connector | TxDATA | RxDATA | S-CTRL | TxDATA at power |
| --- | --- | --- | --- | --- |
| Player 1 | `$A1000F` | `$A10011` | `$A10013` | `$FF` |
| Player 2 | `$A10015` | `$A10017` | `$A10019` | `$FF` |
| Expansion | `$A1001B` | `$A1001D` | `$A1001F` | `$FB` |

The [MC68000 mapping](memory.omg) accepts odd byte writes and aligned word writes using the low byte. Either byte lane reads the register. Word reads duplicate that byte, though only the low byte is specified by Sega. The duplicate lane and the initial register values follow [Genesis Plus GX bus reads](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L487-L494) and [I/O initialization](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/io_ctrl.c#L294-L309). These are emulator assumptions without hardware captures. RxDATA and S-CTRL start at zero. A CPU-only reset preserves the registers. Power restores their defaults.

* S-CTRL bits 7–6 select 4800, 2400, 1200 or 300 bps. Bits 5 and 4 independently select TR as serial input and TL as serial output. The model treats selected pins as idle high. Clearing either bit restores parallel control with the previous latch and direction. Bit 3 enables receive-ready interrupts. No peer supplies an incoming byte, so no interrupt fires.
* Receive error, receive ready and transmit full are read-only bits 2–0 and remain clear. RxDATA reads return the empty latch. Writes to RxDATA and the version register leave them unchanged, following the [I/O write decoder](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/mem68k.c#L624-L658).
* With serial output disabled, TxDATA writes update the readable register only. Enabling output leaves the line idle. Writing TxDATA with output enabled returns a bus fault and preserves the latch. There is no byte queue, wire timing or loopback.

[Serial tests](../tests/serial.omg) exercise all three groups, lane selection, independent direction bits, read-only status, active output rejection, CPU reset, power and checkpoint replay.
