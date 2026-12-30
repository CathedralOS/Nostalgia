# Xbox 360 kernel services

[Board launch](../../console.omg) calls [imports](imports.omg) to validate
up to 384 distinct slot and function pairs across xboxkrnl.exe and xam.xex.
[Xenon](../xenon.omg) dispatches only at registered thunk PCs.
[Kernel entry](kernel.omg) reads 32-bit arguments from r3 through r10,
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
  allocation ownership. Page ownership also covers worker stacks and user memory.
- [Virtual memory](virtual.omg) supports NtAllocateVirtualMemory (CC)
  with automatic placement and commit, NtProtectVirtualMemory (E1) and
  NtFreeVirtualMemory (DC) with MEM_RELEASE. Use 4 KiB pages, whole
  allocations up to 16 MiB and no-access, read-only or read/write data.
  [Bus translation](../memory.omg) checks entire spans and excludes
  user pages from the high image window.
- [Thread dispatch](threads.omg) handles ExCreateThread (0D), NtResumeThread
  (F5), NtWaitForSingleObjectEx (FD), ExTerminateThread (19) and NtClose
  (CF). Five worker slots share round-robin scheduling with the parent.
  Flags 0 and 1 start runnable and suspended respectively. A startup
  wrapper receives entry and context in r3/r4. A direct entry receives
  context in r3. Only non-alertable infinite waits and zero-time polls
  on thread handles are implemented. Normal returns also signal waiters.
  No TLS, affinity or priority model is installed.
- [Disc I/O](files/files.omg) handles synchronous NtOpenFile (DF),
  open-existing NtCreateFile (D2), NtReadFile (F0) and NtClose (CF).
  Eight file handles store an absolute disc extent and a sequential
  cursor. Reads allow explicit offsets and short final transfers up to
  4 MiB. The [path parser](files/path.omg) accepts printable ASCII
  components under game:\ with either separator and up to 16 levels.
  No directory handles, callbacks, writes or host paths are supported.
  The [host reader](../../../../host/probe_io/xiso.omg) walks partition-relative
  XDVDFS entries. See the [disc guest](../../../../tools/xbox360/launch/disc.py).
- [Runtime](runtime.omg) counts matching bytes for RtlCompareMemory (11A)
  and matching words for RtlCompareMemoryUlong (11B). RtlFillMemoryUlong
  (126) writes big-endian words. Word operations require aligned addresses
  and lengths. All lengths are in bytes and capped at 16 MiB per call.

Run `python -B -m tools.xbox360.launch.kernel build/xbox360/omega-program.exe`
with a built [probe](../../../../apps/xbox360_probe/README.md).
Run `python -B -m tools.xbox360.launch.process build/xbox360/omega-program.exe`
for a linked worker and [wait-state tests](../../tests/process.omg) for snapshots.
[Board tests](../../tests/kernel.omg) cover allocation bounds and replay.

ABI references from Xenia include the [ordinal table](https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xboxkrnl/xboxkrnl_table.inc),
[memory calls](https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xboxkrnl/xboxkrnl_memory.cc),
[worker calls](https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xboxkrnl/xboxkrnl_threading.cc),
[file calls](https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xboxkrnl/xboxkrnl_io.cc)
and [runtime calls](https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xboxkrnl/xboxkrnl_rtl.cc).
