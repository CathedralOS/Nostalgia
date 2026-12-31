# Genesis in-process fleet check

From the Nostalgia root, with Silicon beside it, build and run the native executable. The build compares thread parsing and ticket accounting on the interpreter and native backend. The fleet runs at process entry and failures return a nonzero exit status.

```powershell
omega build --offline --compare-tests --build-dir build/genesis-fleet tests/genesis_fleet/build.omg
& build/genesis-fleet/omega-program.exe
```

[The driver](main.omg) runs three NTSC fields in each configuration. It records 128 single-threaded headless boards, then uses the selected thread count for 128 headless boards and 32 boards with offscreen output. Without cartridge arguments each run powers on during field zero. All slots finish one field before any advance to the next.

Use an optional leading `--threads N` in any mode. The default is 2. Choose 1 through 4 total threads, including the coordinator. For example, `& build/genesis-fleet/omega-program.exe --threads 1` uses the coordinator alone and still compares against the original serial run. Other counts add persistent workers. A failed worker start or invalid count fails the run.

The `tickets` field lists completed boards per thread, separated by slashes, with the coordinator last. The split can vary and a thread can receive zero tickets. The counts must add up to the number of boards for that field.

[The synthetic guest](scene.omg) shares one immutable 384-byte program across slots. It loads a palette by DMA, polls both controllers, stores their values in work RAM and selects the backdrop from the first controller. Inputs vary by slot and field. At each barrier the host checks the two RAM bytes, backdrop, row count, field count and clock phases. The 480 parallel results per invocation also match the corresponding serial observations of CPU registers, retirement, clocks, video interrupt state and PSG shift register. This samples specific state, without comparing every byte.

On fields one and two the host verifies all 3,670,016 visible color samples across the 32 pictures against the expected controller-dependent color. No display window, sound playback, game cartridge or external assets are involved.

## Replaying a cartridge scene

Supply a single-member Genesis ZIP and a binary two-controller recording in the [genesis_probe format](../../apps/genesis_probe/README.md). Use local files and keep recordings under an ignored build directory.

```powershell
& build/genesis-fleet/omega-program.exe 'D:\Games\cartridge.zip' build/inputs/scene.bin
```

[The loader](cartridge.omg) accepts linear cartridges from 512 bytes to 4 MiB, [extended ROM](../../consoles/genesis/core/SRAM.md#extended-linear-rom) and [Sega banked images](../../consoles/genesis/core/SRAM.md#rom-pages) up to 8 MiB. The archive size cap is 8 MiB plus 64 KiB. Supply one byte per controller per field, port 1 first, for 3 to 1,800 fields. To measure an earlier scene, end the recording at the desired field. The NTSC runner accepts 224 or 240 visible rows and allows 65,536 instructions per field. It checks elapsed master clocks against each 262- or 512-line field, including warmup. It opens both files read-only.

For [addressed development and SMD images](../../apps/genesis_probe/README.md),
the loader reuses the archive buffer to restore linear bytes after ZIP
verification and copies the result into caller-owned storage before
releasing the archive.

At each line end the raster records whether the VDP used internal H40.
Each such line takes 60 fewer master clocks. The elapsed time check allows
up to 60 ticks per clock switch for the partially elapsed sync interval.
Fields without a switch must match exactly.

The caller powers on one board and runs all but the final three recorded fields headless. It copies that checkpoint and the remaining six input bytes to every slot before each configuration. The ROM stays shared and immutable until worker shutdown. Each slot applies the same input before stepping. A report of `warmup=1197` means measured fields 0, 1 and 2 correspond to cartridge fields 1198, 1199 and 1200.

At each barrier every slot must finish its field, reach the expected NTSC clock phase and agree with its serial counterpart on the selected observations above. The first slot's cumulative retirement count and PC are printed in decimal for comparison with a separate probe. The 32 rendered copies must agree on row status, width and every visible color. This tests synchronization and reproducibility. It cannot detect errors common to all copies.

The `us` measurement includes dispatch and the barrier. ZIP decoding, warm-up, copying, validation and output are outside this interval. The short sample has no pacing, window presentation or audio playback. A failed warm-up, unsupported step, malformed input, incomplete dispatch or comparison failure yields a nonzero exit.

## Replaying different inputs per board

Supply a third file to fork the warmed cartridge scene. The two-argument invocation above still replays one recording on all boards.

```powershell
& build/genesis-fleet/omega-program.exe 'D:\Games\cartridge.zip' build/inputs/scene.bin build/inputs/branches.bin
```

The headerless branch file contains 128 consecutive recordings, each the same number of fields N (3 through 32). Use the same two bytes per field as the common recording. The length must be exactly 256 × N bytes. At zero-based slot S and field F, write P1 at byte offset `2 * (S * N + F)` and P2 immediately after. The common recording must contain at least N fields. Its final N pairs are **replaced** for every slot, including slot zero.

For a short [Columns replay](../../apps/genesis_probe/README.md#checking-player-control), end the common recording at field 1177 with the four documented Start presses. An eight-field branch file is 2,048 bytes. Leave slot zero released. Try P1 Left (04 hex), Right (08) or B (10) in fields 0 through 4 of other slots. Leave all remaining bytes zero. The shared checkpoint ends after field 1169 and branch field 0 is cartridge field 1170. Results depend on the game and revision.

[The branch runner](diverge.omg) replays 128 headless boards, then restarts the first 32 slots from the same checkpoint with offscreen rendering. Both passes reuse the selected pool. Before starting another field the coordinator steps each corresponding serial board from its own previous state and checks the MC68000 registers, clocks, retirement, both controller masks, work RAM, VRAM, video interrupt state and PSG shift register. Rendered rows must also match their individual serial reference in status, width and every active color. Serial replay and validation are outside [the timed dispatch](dispatch.omg).

`ram_diff` counts slots whose work RAM differs from slot zero. `picture_diff` counts rendered slots whose visible rows differ from slot zero. Multiple slots can share the same outcome. Zero is valid when inputs have no effect. A serial mismatch, incomplete field or invalid recording returns a nonzero exit. Comparisons cover selected device state and cannot establish hardware accuracy.

## Local dispatch measurements

Four Windows x86-64 runs on a shared CPU with the disconnected serial port changes and Silicon 6eebc11. Each row summarizes eight post-power fields. Times include the worker barrier and exclude validation, printing, allocation and thread creation.

| Mode | Threads | Min ms | Mean ms | Max ms |
| --- | ---: | ---: | ---: | ---: |
| 128 headless | 1 | 76.77 | 132.06 | 165.83 |
| 128 headless | 2 | 54.01 | 73.54 | 94.99 |
| 32 rendered | 2 | 46.46 | 55.82 | 73.33 |

Both threads completed tickets in every parallel dispatch. Even the fastest observed fields exceeded the roughly 16.7 ms NTSC budget. The short runs and varying host load limit performance conclusions. The optional cartridge mode above measures short dispatches from recorded scenes. Sustained throughput and host presentation need separate measurements.
