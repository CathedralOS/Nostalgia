# Genesis in-process fleet check

From the Nostalgia root, with Silicon beside it, build and run the native executable. This target has no registered interpreter comparisons. Its checks run at process entry and failures return a nonzero exit status.

```powershell
omega build --offline --compare-tests --build-dir build/genesis-fleet tests/genesis_fleet/build.omg
& build/genesis-fleet/omega-program.exe
```

[The driver](main.omg) runs three NTSC fields in each configuration. It records 128 single-threaded headless boards, then uses a coordinator and a persistent worker for 128 headless boards and 32 boards with offscreen output. With no arguments each run powers on during field zero. All slots finish one field before any advance to the next. The ticket counts show the actual work split, which can vary between runs.

[The synthetic guest](scene.omg) shares one immutable 384-byte program across slots. It loads a palette by DMA, polls both controllers, stores their values in work RAM and selects the backdrop from the first controller. Inputs vary by slot and field. At each barrier the host checks the two RAM bytes, backdrop, row count, field count and clock phases. The 480 parallel results per invocation also match the corresponding serial observations of CPU registers, retirement, clocks, video interrupt state and PSG shift register. This samples specific state, without comparing every byte.

On fields one and two the host verifies all 3,670,016 visible color samples across the 32 pictures against the expected controller-dependent color. No display window, sound playback, game cartridge or external assets are involved.

## Replaying a cartridge scene

Supply a single-member Genesis ZIP and a binary two-controller recording in the [genesis_probe format](../../apps/genesis_probe/README.md). Use local files and keep recordings under an ignored build directory.

```powershell
& build/genesis-fleet/omega-program.exe 'D:\Games\cartridge.zip' build/inputs/scene.bin
```

[The loader](cartridge.omg) accepts 512 bytes to 4 MiB of uncompressed cartridge data, with an archive size cap of 4 MiB plus 64 KiB. Supply one byte per controller per field, port 1 first, for 3 to 1,800 fields. To measure an earlier scene, end the recording at the desired field. The runner targets NTSC with 224 visible rows and a 35,000-instruction limit per field. It opens both files read-only.

The caller powers on one board and runs all but the final three recorded fields headless. It copies that checkpoint and the remaining six input bytes to every slot before each configuration. The ROM stays shared and immutable until worker shutdown. Each slot applies the same input before stepping. A report of `warmup=1197` means measured fields 0, 1 and 2 correspond to cartridge fields 1198, 1199 and 1200.

At each barrier every slot must finish its field, reach the expected NTSC clock phase and agree with its serial counterpart on the selected observations above. The first slot's cumulative retirement count and PC are printed in decimal for comparison with a separate probe. The 32 rendered copies must agree on row status, width and every visible color. This tests synchronization and reproducibility. It cannot detect errors common to all copies.

The `us` measurement includes dispatch and the barrier. ZIP decoding, warm-up, copying, validation and output are outside this interval. The short sample has no pacing, window presentation or audio playback. A failed warm-up, unsupported step, malformed input, incomplete dispatch or comparison failure yields a nonzero exit.

## Local dispatch measurements

Four Windows x86-64 runs on a shared CPU with the disconnected serial port changes and Silicon 6eebc11. Each row summarizes eight post-power fields. Times include the worker barrier and exclude validation, printing, allocation and thread creation.

| Mode | Threads | Min ms | Mean ms | Max ms |
| --- | ---: | ---: | ---: | ---: |
| 128 headless | 1 | 76.77 | 132.06 | 165.83 |
| 128 headless | 2 | 54.01 | 73.54 | 94.99 |
| 32 rendered | 2 | 46.46 | 55.82 | 73.33 |

Both threads completed tickets in every parallel dispatch. Even the fastest observed fields exceeded the roughly 16.7 ms NTSC budget. The short runs and varying host load limit performance conclusions. The optional cartridge mode above measures short dispatches from recorded scenes. Sustained throughput and host presentation need separate measurements.
