# `apps/disc_probe` — `nostalgia_media_disc_probe` CLI Inspector

Host-facing command-line utility for probing real GameCube and Wii disc images on disk using `starlet_disc`.

| File | Responsibility |
| --- | --- |
| [`main.omg`](main.omg) | **CLI entry point**: argument dispatch and RVZ/WIA decompression inspector. |
| [`probe_io.omg`](probe_io.omg) | Formatting helpers, file I/O, [RVZ virtual range streaming](../../host/discs/discs.omg), and Raw ISO/WBFS container probes. |
| [`wii_probe.omg`](wii_probe.omg) | Wii & NKit v1 partition table (`0x0004_0000`), NKit header, and DATA partition header (`0x02C0`) inspector. |
| [`build.omg`](build.omg) | Executable build plan for `nostalgia_media_disc_probe`. |
