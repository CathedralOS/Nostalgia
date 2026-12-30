# Xbox 360 freestanding board

Start at [console.omg](console.omg). [The probe](../../apps/xbox360_probe/README.md)
runs a small guest from a file or a built-in RAM test. Use the
[disc inspector](../../media/xbox/README.md) separately for XGD2 and XGD3.

## Run a guest

1. Create a console and supply a mutable byte slice of 4 bytes through
   512 MiB. Keep the same backing over successive runs. Small slices expose
   only that much physical memory.
2. Call `load` with raw big-endian PowerPC instructions, a physical base and
   a four-byte-aligned entry inside the image. It validates all extents
   before copying, resets the CPU state, then starts thread 0. Other RAM
   bytes remain intact. For an existing memory image use `start_thread`.
3. Call `run` with an instruction budget. Check the returned status, number
   retired, thread slot and step details. System calls, unsupported words and
   access faults leave the PC on the instruction. A retry runs the same
   thread first. `fault` translates access and opcode stops for the runtime.
4. Use `reset` to stop all threads while preserving RAM. `power_cycle`
   clears the caller's RAM as well.

## Follow execution

- [Xenon scheduling](core/xenon.omg) owns six scalar thread contexts.
  Slot order is core 0 threads 0 and 1, core 1 threads 0 and 1, then core 2
  threads 0 and 1. Each enabled slot retires one instruction per turn.
  The cursor survives budget boundaries. Silicon's
  [PPC64 interpreter](https://github.com/CathedralOS/Silicon/tree/main/processors/ppc64)
  owns the instruction semantics.
- [Memory](core/memory.omg) exposes flat shared RAM with big-endian numeric
  loads and stores. It supports unaligned data in this profile. All bytes
  must be mapped before a store starts. High addresses never wrap onto RAM.
- [Snapshots](state/savestate.omg) store NX360S01, RAM size, ticks, active
  mask, scheduling cursor, all six scalar contexts, RAM and a trailing
  FNV-1a checksum. Use exactly `state_size(ram.length)` bytes. Restore
  checks the checksum and scheduler before touching guest state.
- [Board tests](tests/board.omg) cover a counted loop, subroutine, store,
  load, comparison and sc, six-thread replay, failed loads and tampering.
  Run `omega build --offline --compare-tests consoles/xbox360/build.omg`.

The nominal clock is 3.2 GHz. The initial timing model charges one tick
per retired instruction and zero RAM wait ticks. This is deterministic
instruction interleaving. It does not model simultaneous execution, caches,
MMU, VMX128, kernel calls, retail boot, Xenos, audio or frame timing.
A title's XEX2 entry address is a virtual address, outside this flat profile.
