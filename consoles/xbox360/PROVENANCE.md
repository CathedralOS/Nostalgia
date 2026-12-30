# Xbox 360 bring-up

Original Omega implementation for Nostalgia. The sibling Silicon dependency
introduces the [scalar PowerPC64 core](https://github.com/CathedralOS/Silicon/commit/fe089d2cf7e06d8710aabaef793853146e5f0cef).
For this board use [Silicon with Xenon VMX128](https://github.com/CathedralOS/Silicon/commit/67998a9ec53fa8a620350efd897681ae81c0d871)
or later. The board uses its static bus contract and the Silicon binary codec.
The [processor guide](https://github.com/CathedralOS/Silicon/tree/main/processors/ppc64)
lists encoding references and numerical limits.

Hardware reference points are the [Xbox 360 system architecture paper](https://acg.cis.upenn.edu/milom/cis501-Fall09/papers/xbox-system.pdf)
and the [Hot Chips presentation](https://old.hotchips.org/wp-content/uploads/hc_archives/hc17/3_Tue/HC17.S8/HC17.S8T4.pdf).
The flat address space, stop convention, round-robin scheduling and
snapshot format are emulator choices. All executable test words are
synthetic. No console firmware or game content is required.

For the homebrew ring path, field references include Xenia's
[XEX import records](https://github.com/xenia-project/xenia/blob/master/src/xenia/cpu/xex_module.cc),
[export ordinals](https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xboxkrnl/xboxkrnl_table.inc),
[video calls](https://github.com/xenia-project/xenia/blob/master/src/xenia/kernel/xboxkrnl/xboxkrnl_video.cc),
[register addresses](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/graphics_system.cc)
and [ring sizing](https://github.com/xenia-project/xenia/blob/master/src/xenia/gpu/command_processor.cc).
Synchronous presentation on a changed write pointer and the fixed vertex
contract are specific to this emulator.
