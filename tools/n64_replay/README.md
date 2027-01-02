# N64 CPU replay

Run a fixed number of calls to the [console core](../../consoles/n64/core/console.omg)
from power-on. Each call ends at a frame boundary or 3,000,000 guest
steps. A call need not finish a frame. The LZ77 sample, for example,
reaches its final spin loop by the ninth checkpoint.

## Run on Linux x86-64

Keep Silicon and Nostalgia in sibling directories. From Nostalgia use
a release Omega build (tested with `67a11e155d7`) and a large stack for
the fixed board and memory arrays.

```sh
ulimit -s 131072
omega build --offline --build-dir build/replay tools/n64_replay/build.omg
build/replay/n64_replay 64 < "$ROM" > build/short.bin
build/replay/n64_replay 256 < "$ROM" > build/audit.bin
```

Set `ROM` to an uncompressed, big-endian image of exactly 1,052,672
bytes with the standard `80 37 12 40` header. This tool targets the
following [public-domain programs](https://github.com/PeterLemon/N64/tree/7085543e4a19d8c539fc9e0a4d2869e788b4ed4b).
Supply the images locally. No cartridge data ships with the tool.

| Program | Image SHA-256 |
| --- | --- |
| [N64NICCC](https://github.com/PeterLemon/N64/tree/7085543e4a19d8c539fc9e0a4d2869e788b4ed4b/N64NICCC) | `0f9be3f772137412806a79697946ec09f3b0ed61c9386165f6dbe19fa98b8cb3` |
| [Cube](https://github.com/PeterLemon/N64/tree/7085543e4a19d8c539fc9e0a4d2869e788b4ed4b/RDP/16BPP/Triangle/Cube/FillTriangle320x240) | `884a256638e0932ea560ca085df946d6502ee56e64e6e0eadfd3899b66326259` |
| [LZ77](https://github.com/PeterLemon/N64/tree/7085543e4a19d8c539fc9e0a4d2869e788b4ed4b/Compress/LZ77/LZ77Decode) | `6486e2f7973f28244bfe329edc2bcf2256a40918af5865af0da7b0f884f6f0f9` |

Use eight calls for LZ77 startup and 64 for the animated demos.
For a matched comparison build the same tool in both checkouts. Keep
the ROM, compiler, CPU affinity and output filesystem fixed. Alternate
launch order in groups of four (ABBA and BAAB). Compare the outputs
with `cmp` and report medians across all launches. Timings include
initialization and writing the result. The longer audit includes
additional observations and has a different output size.

| Argument | Calls | Per-call bytes | Total output bytes |
| --- | ---: | ---: | ---: |
| `8` | 8 | 32 | 8,389,376 |
| `64` | 64 | 32 | 8,391,168 |
| `256` | 256 | 656 | 9,736,704 |

Exit status 2 means invalid arguments, 3 means input failure or wrong
image size or magic, and 4 means execution or output failed. Discard
partial output on any failure.

## Record order

All counters, flags, addresses and registers are little-endian u64.
Each call records executed steps, PC, cumulative cycles and completed
frames. The 256-call mode appends these fields to **each** record.

* Retired instructions, Count half tick, pending branch, delay slot flag,
  branch target and delay slot EPC
* 32 COP0 registers and 32 GPRs in register order
* Device clock, MI interrupt bits, VI origin, current line, last sync cycle
  and field, then Tier 1 cache hits and lifts

After the last call, all modes write the final 32 GPRs, 32 hottest
Tier 1 PCs and raw 8 MiB RDRAM. The audit also writes 1 MiB of hidden
memory and 128 KiB of SRAM. These observations can detect changes to
execution, memory and profiling. They omit some internal device latches
and the displayed image. A deliberate profiling change can affect the
cache counters or hot list even if guest-visible state agrees.

## PI status polling

With Silicon `209e583` and Omega `67a11e155d7`, compare the board at
`b0b4795` with DMA status polling enabled in the CPU chunk. Use CPU 1,
tmpfs and eight launches of each build in the order above. All timed
records, the three 256-call audits and the 64-call LZ77 record matched
byte for byte. Median process times in milliseconds on a shared host follow.

| Program | Calls | Before | With PI polling | User CPU before | User CPU after |
| --- | ---: | ---: | ---: | ---: | ---: |
| LZ77 | 8 | 363 | 242.5 | 341 | 215.5 |
| Cube | 64 | 533.5 | 538.5 | 512 | 455 |
| N64NICCC | 64 | 342 | 290 | 327.5 | 272.5 |

Cube elapsed time was inconclusive. In a separate eight-call LZ77 run
using the development replay, Callgrind counted 3.049 billion host
instructions before and 2.119 billion after the change.

## One-cycle texture and LOD alpha

Use the commands above with Silicon `93cc79d` and Omega `67a11e155d7`.
Compare the N64 core before and after specializing the one-cycle
texture color and LOD alpha equation. The baseline used Nostalgia
`2bf731c` with Silicon `e06317e`. The N64 core, replay and Silicon
dependencies were unchanged between those revisions and the start of
this change. On CPU 4 with tmpfs, alternate old/new/new/old then
new/old/old/new three times per input. Check each output against the
same saved recording. All 144 outputs and a separate 64-call LZ77
record matched byte for byte.

| Program | Calls | Before ms | After ms | User CPU before ms | User CPU after ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| LZ77 | 8 | 101.5 | 97 | 87.5 | 83.5 |
| Cube | 64 | 479.5 | 327.5 | 459 | 306.5 |
| N64NICCC | 64 | 302 | 234 | 282 | 213 |
| LZ77 | 256 | 543 | 538.5 | 504 | 498 |
| Cube | 256 | 1,977 | 1,266.5 | 1,786.5 | 1,186 |
| N64NICCC | 256 | 1,995.5 | 1,342 | 1,847.5 | 1,284.5 |

These are process medians on a shared Linux host. The short and long
runs saw 91 and 258 throttled periods respectively. In separate
64-call runs Callgrind recorded 6,140,541,037 → 4,907,757,937 host
instructions on Cube and 3,821,004,114 → 3,217,661,664 on N64NICCC.
The eight-call LZ77 counts differed by just 204 instructions out of
1.39 billion. Treat its small timing changes as noise.

## Unblended pixels and constant spans

Repeat the preceding procedure with the same compiler and Silicon
revision. Compare Nostalgia `742ae69` against the unblended pixel
path and the constant color span together. The first change shares
dither and storage with the general blender. The second evaluates
the texture and LOD equation once per untextured row when shade,
feedback, depth and blending cannot affect its result. It still
computes exact coverage at the edges and whenever a subrow is invalid.

| Program | Calls | Before ms | After ms | User CPU before ms | User CPU after ms |
| --- | ---: | ---: | ---: | ---: | ---: |
| LZ77 | 8 | 97.5 | 96.5 | 85 | 82.5 |
| Cube | 64 | 325 | 161.5 | 309 | 143.5 |
| N64NICCC | 64 | 236.5 | 153 | 217.5 | 136.5 |
| LZ77 | 256 | 541 | 530.5 | 502.5 | 494.5 |
| Cube | 256 | 1,207 | 464.5 | 1,152 | 445.5 |
| N64NICCC | 256 | 1,235 | 468 | 1,214.5 | 431 |

All 144 timed outputs and the seven separate replay records matched.
The short run had zero throttled periods and the 256-call comparison
had three. For 64 calls on Cube, Callgrind reported 4,907,757,937
host instructions before, 3,789,521,533 after the pixel change and
2,278,381,517 after the span change. On N64NICCC the corresponding
counts were 3,217,661,664, 2,681,235,183 and 1,988,379,095.
LZ77 had the same 1,385,119,453 instructions at eight calls before
and after both changes. These gains depend on the RDP modes in use.

## Reusing a checked PI poll path

Compare Nostalgia `cd89b209` and Silicon `bc6067b` with the same
board using a run-local [poll path](../../consoles/n64/README.md#frame-scheduling)
and [Silicon `32bb1d0`](https://github.com/CathedralOS/Silicon/commit/32bb1d0).
Use release Omega `67a11e155d7` for both. The scheduler still samples
PI status on each grant. Only the validated list of block visits
survives from one batch to the next, within a single frame call.

Count host instructions with Callgrind over the complete short runs.
On LZ77 the scan and padding helpers together went from 84,531,848
instructions to 60,523. The console still credits each visited block.

| Program | Calls | Before | With path | Reduction |
| --- | ---: | ---: | ---: | ---: |
| LZ77 | 8 | 1,314,516,412 | 1,231,454,888 | 6.32% |
| Cube | 64 | 2,249,068,600 | 2,166,205,155 | 3.68% |
| N64NICCC | 64 | 1,984,995,084 | 1,902,291,773 | 4.17% |

Use tmpfs and four ABBA BAAB cycles for 16 launches per build per
row. Compare the full output on every launch. Report median wall /
user CPU milliseconds. The short and long runs on CPU 3 each saw
six throttled periods. A repeat on CPU 4 saw 93.

| CPU | Program | Calls | Before ms | With path ms |
| ---: | --- | ---: | ---: | ---: |
| 3 | LZ77 | 8 | 176 / 154.5 | 168 / 150 |
| 3 | Cube | 64 | 274 / 248.5 | 277 / 245 |
| 3 | N64NICCC | 64 | 265.5 / 244 | 255 / 233.5 |
| 3 | LZ77 | 64 | 363 / 332.5 | 363 / 325.5 |
| 3 | Cube | 256 | 851 / 796 | 855 / 789.5 |
| 3 | N64NICCC | 256 | 826.5 / 787 | 844 / 790.5 |
| 4 | LZ77 | 8 | 98.5 / 79 | 93.5 / 76.5 |
| 4 | Cube | 64 | 150 / 132.5 | 147 / 132.5 |
| 4 | N64NICCC | 64 | 140 / 126.5 | 136 / 120.5 |

All 288 timed outputs and all seven separate replay records per build
matched. The similar absolute instruction savings across the short
runs reflect a shared startup cost. Longer timings were mixed.
Compare times within each row because the CPUs differed in throughput.
