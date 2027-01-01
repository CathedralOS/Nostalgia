# PS2 graphics

Choose the first point where the packet or display state diverges.

- **Packet arrival**. Check [VIF](vif.omg), its [FIFO](vif_fifo.omg) and [GIF](gif.omg). Trace drawing register writes in [the drawing environment](gif/drawing.omg).
- **Register effects**. Check [GS setup](gs.omg) and [status](gs_status.omg). The EE bus checks alignment and privileged aliases before GS dispatch.
- **Output**. Compare [scanout](scanout.omg) and [video encoder](dve.omg) state before following the result back to [the board](../../console.omg).
