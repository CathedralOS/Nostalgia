# Xbox 360 bring-up

Original Omega implementation for Nostalgia. The sibling Silicon dependency
introduces the [scalar PowerPC64 core](https://github.com/CathedralOS/Silicon/commit/fe089d2cf7e06d8710aabaef793853146e5f0cef).
The board uses its static bus contract and the existing Silicon binary codec.

Hardware reference points are the [Xbox 360 system architecture paper](https://acg.cis.upenn.edu/milom/cis501-Fall09/papers/xbox-system.pdf)
and the [Hot Chips presentation](https://old.hotchips.org/wp-content/uploads/hc_archives/hc17/3_Tue/HC17.S8/HC17.S8T4.pdf).
The flat address space, stop convention, round-robin scheduling and
snapshot format are emulator choices. All executable test words are
synthetic. No console firmware or game content is required.
