# S-SMP

Start with [driver.omg](driver.omg). Both the console port registers in [io.omg](../../bus/io.omg) and the field boundary in [console.omg](../../console.omg) call `sync`. It converts elapsed console master clocks to whole sound cycles and retains the fractional phase. The S-SMP runs at 32 times the selected stereo sample rate.

[Silicon](https://github.com/CathedralOS/Silicon/blob/main/processors/spc700/cpu.omg) executes the instructions. [memory.omg](memory.omg) supplies the IPL overlay, sound RAM, ports, timer edges and register side effects. Every committed bus operation advances the [DSP](../dsp/README.md) once, including idle cycles. DSP echo writes and CPU accesses share RAM.

## Shared RAM and DSP order

Inside one `sync`, the streaming bus advances the timers immediately and groups DSP calls during ordinary reads and idles. The [DSP](../dsp/driver.omg) still executes every cycle, in order. The bus finishes pending cycles before a sound RAM or register write, before a read of DSP data at `$F3`, before entering a sliced instruction and before `sync` returns. A CPU write on the same cycle as a DSP read therefore leaves the old byte visible to the DSP.

[Echo](../dsp/echo.omg) is the only DSP writer to sound RAM. DSP phases 29 and 30 may write the left and right samples. Completing both phases on their own bus cycles ensures that a simultaneous CPU read sees the new value. Those cycles end at sound tick residues 30 and 31 modulo 32. The longest interval between them is 31 cycles, so the low five bits of the tick count minus the next DSP phase give the exact pending count. If the clocks start out of alignment, the bus advances the DSP immediately throughout that sync. No extra checkpoint fields are needed.

A flush with no pending clocks returns immediately. One pending clock uses the normal DSP cycle, including the common right echo store immediately after the left store. Longer intervals go through the [DSP batch scheduler](../dsp/README.md#catching-up-to-the-sound-cpu).

## Timer polling

After a backward branch, `stream_step` asks Silicon whether a zero load and branch pair is already at a fixed point. Both instructions must be in ordinary RAM. [The bus](memory.omg) accepts only empty timer counters and leaves every enabled divider edge, DSP echo store and deadline slice to normal execution. Skipped clocks stay pending on the same DSP stream. [Sound replay](../../../lab/sound_replay.omg) records the unaccelerated bus and compares it with this loop.

## Crossing a port observation

An instruction can straddle the time at which the console samples a port. Running ahead can expose a future output. Waiting to start the instruction can hide an earlier output. A word transfer can update two ports on different cycles.

1. With at least 12 cycles left and no partial instruction, execute a whole instruction. The longest SPC700 instruction fits.
2. Near the deadline, [slice.omg](slice.omg) runs the same decoder on a temporary CPU register set. Only the bus prefix through the deadline affects the machine. If the instruction finishes, commit the candidate registers.
3. For an interrupted instruction keep its initial registers, committed cycle count and read values. On resume, read the prefix from that history and skip its writes and idles. Continue normally at the first new cycle. This keeps read-to-clear counters, echo RAM and the audio ring from advancing twice.
4. A console write after the modeled midpoint of a port read preserves the previously sampled input for that one cycle. The model follows [ares](https://github.com/ares-emulator/ares/blob/master/ares/sfc/smp/memory.cpp). The actual sampling window needs measurement.

At a checkpoint the stored PC can still refer to an instruction in progress. The prefix, fractional phase, sampled pins and DSP state are part of that checkpoint. See [tests.omg](tests.omg) and the [Fievel timing experiment](../../../../../docs/snes/VERIFICATION.md#timing-investigation).
