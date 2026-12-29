# S-SMP

Start with [driver.omg](driver.omg). Both the console port registers in [io.omg](../io.omg) and the field boundary in [console.omg](../console.omg) call `sync`. It converts elapsed console master clocks to whole sound cycles and retains the fractional phase. The S-SMP runs at 32 times the selected stereo sample rate.

[Silicon](../../../Silicon/processors/spc700/cpu.omg) executes the instructions. [memory.omg](memory.omg) supplies the IPL overlay, sound RAM, ports, timer edges and register side effects. Every committed bus operation advances the [DSP](../dsp/README.md) once, including idle cycles. DSP echo writes and CPU accesses share RAM.

## Crossing a port observation

An instruction can straddle the time at which the console samples a port. Running ahead can expose a future output. Waiting to start the instruction can hide an earlier output. A word transfer can update two ports on different cycles.

1. With at least 12 cycles left and no partial instruction, use the direct bus. The longest SPC700 instruction fits.
2. Near the deadline, [slice.omg](slice.omg) runs the same decoder on a temporary CPU register set. Only the bus prefix through the deadline affects the machine. If the instruction finishes, commit the candidate registers.
3. For an interrupted instruction keep its initial registers, committed cycle count and read values. On resume, read the prefix from that history and skip its writes and idles. Continue normally at the first new cycle. This keeps read-to-clear counters, echo RAM and the audio ring from advancing twice.
4. A console write after the modeled midpoint of a port read preserves the previously sampled input for that one cycle. The model follows [ares](https://github.com/ares-emulator/ares/blob/master/ares/sfc/smp/memory.cpp). The actual sampling window needs measurement.

At a checkpoint the stored PC can still refer to an instruction in progress. The prefix, fractional phase, sampled pins and DSP state are part of that checkpoint. See [tests.omg](tests.omg) and the [Fievel timing experiment](../../VERIFICATION.md#timing-investigation).
