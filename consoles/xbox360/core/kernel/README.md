# Xbox 360 kernel services

[Board launch](../../console.omg) calls [imports](imports.omg) to validate
up to 384 distinct slot and function pairs across xboxkrnl.exe and xam.xex.
[Xenon](../xenon.omg) dispatches only at registered thunk PCs.
[Kernel entry](kernel.omg) reads 32-bit arguments from r3 through r8,
charges one tick on success and returns to LR. Malformed records fail at load.
Unimplemented functions stop at the thunk on first use. The probe prints
the library, ordinal and failing thread PC. Bindings are sorted by PC for
binary search. Data imports and additional libraries remain unsupported.

XAM provides XamGetCurrentTitleId (1CF) from the XEX execution metadata
and reports no signed-in users for XamUserGetSigninState (210). See the
[XAM table](https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xam/xam_table.inc).

- [Video](../video.omg) configures the [presentation ring](../../README.md).
- [Physical memory](physical.omg) serves MmAllocatePhysicalMemory (B9),
  its Ex variant (BA), MmFreePhysicalMemory (BD) and MmQueryAllocationSize
  (C5). Up to 16 page-rounded blocks fit between image and stack, high
  addresses first. Allocation returns a window pointer or zero. The type
  argument is ignored. MmGetPhysicalAddress (BE) converts window addresses
  to RAM offsets. MmIsAddressValid (BF) checks mapping, independent of
  allocation ownership. There are no additional aliases or page tables.
- [Runtime](runtime.omg) counts matching bytes for RtlCompareMemory (11A)
  and matching words for RtlCompareMemoryUlong (11B). RtlFillMemoryUlong
  (126) writes big-endian words. Word operations require aligned addresses
  and lengths. All lengths are in bytes and capped at 16 MiB per call.

Run `python -B -m tools.xbox360.launch.kernel build/xbox360/omega-program.exe`
with a built [probe](../../../../apps/xbox360_probe/README.md).
[Board tests](../../tests/kernel.omg) cover allocation bounds and replay.

ABI references from Xenia include the [ordinal table](https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xboxkrnl/xboxkrnl_table.inc),
[memory calls](https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xboxkrnl/xboxkrnl_memory.cc)
and [runtime calls](https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xboxkrnl/xboxkrnl_rtl.cc).
