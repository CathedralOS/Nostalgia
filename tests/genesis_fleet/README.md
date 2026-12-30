# Genesis in-process fleet check

From the Nostalgia root, with Silicon beside it, build and run the native executable. This target has no registered interpreter comparisons. Its checks run at process entry and failures return a nonzero exit status.

```powershell
omega build --offline --compare-tests --build-dir build/genesis-fleet tests/genesis_fleet/build.omg
& build/genesis-fleet/omega-program.exe
```

[The driver](main.omg) runs three NTSC fields in each configuration. It records 128 single-threaded headless boards, then uses a coordinator and a persistent worker for 128 headless boards and 32 boards with offscreen output. Each run powers on during field zero. All slots finish one field before any advance to the next. The ticket counts show the actual work split, which can vary between runs.

[The synthetic guest](scene.omg) shares one immutable 384-byte program across slots. It loads a palette by DMA, polls both controllers, stores their values in work RAM and selects the backdrop from the first controller. Inputs vary by slot and field. At each barrier the host checks the two RAM bytes, backdrop, row count, field count and clock phases. The 480 parallel results per invocation also match the corresponding serial observations of CPU registers, retirement, clocks, video interrupt state and PSG shift register. This samples specific state, without comparing every byte.

On fields one and two the host verifies all 3,670,016 visible color samples across the 32 pictures against the expected controller-dependent color. No display window, sound playback, game cartridge or external assets are involved.

## Local dispatch measurements

Four Windows x86-64 runs on a shared CPU with the disconnected serial port changes and Silicon 6eebc11. Each row summarizes eight post-power fields. Times include the worker barrier and exclude validation, printing, allocation and thread creation.

| Mode | Threads | Min ms | Mean ms | Max ms |
| --- | ---: | ---: | ---: | ---: |
| 128 headless | 1 | 76.77 | 132.06 | 165.83 |
| 128 headless | 2 | 54.01 | 73.54 | 94.99 |
| 32 rendered | 2 | 46.46 | 55.82 | 73.33 |

Both threads completed tickets in every parallel dispatch. Even the fastest observed fields exceeded the roughly 16.7 ms NTSC budget. The short runs and varying host load limit performance conclusions. Real cartridges, sustained throughput and host presentation need separate measurements.
