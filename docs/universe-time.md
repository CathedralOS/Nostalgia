# UniverseTime, ClockIslands, and `.ntas` v2 Determinism

## 1. UniverseTime (`u128` Picoseconds)

Every `Session` in Nostalgia advances on a single monotonic integer clock:

- `UniverseTime { picoseconds: u128 }` (`1 second = 1_000_000_000_000 ps`).
- Holds >10 trillion years with zero overflow and zero floating-point drift.
- Governs **the entire room**: running CPUs, coin-cell RTC batteries inside powered-off consoles, deterministic RAM decay windows, mid-flight link-cable bytes, and human physical events (memory card swaps, disc cover opens, controller hot-plugs, power cycles).

## 2. Exact Integer Rational Crystal Accumulators

Real consoles do not share frame rates or integer MHz clocks:

| Console | Exact Master Clock (`rate_num / rate_den` Hz) | Refresh Rate |
|---|---|---|
| NES / SNES (NTSC) | `236_250_000 / 11` | `60.0988 Hz` |
| NES / SNES (PAL) | `26_601_712 / 1` (SNES) / `26_601_712 / 1` (NES `26.601712 MHz`) | `50.0070 Hz` |
| GBA | `16_777_216 / 1` (`2^24`) | `59.7275 Hz` |
| GameCube (Gekko) | `486_000_000 / 1` | `59.9400 Hz` |
| Wii (Broadway) | `729_000_000 / 1` | `59.9400 Hz` |
| PS1 | `33_868_800 / 1` | `59.8261 Hz` |
| N64 | `93_750_000 / 1` | `59.9400 Hz` |

Each machine maintains an exact Bresenham accumulator:

```text
total_num      = delta_ps * rate_num + remainder_num
divisor        = rate_den * 1_000_000_000_000
cycles_to_run  = total_num / divisor
remainder_num  = total_num % divisor
```

`cycles_to_run` is calculated **once per scheduling slice** outside the emulation hot loop, keeping CPU inner loops 100% overhead-free.

## 3. ClockIslands: Independent Parallel Pools + Coupled Wire Horizons

The scheduler partitions machines into connected components over active `LinkWire` interconnects:

- **Independent 1-machine islands** (e.g., 1,024 NES/SNES instances or 64 headless GameCubes): zero cross-machine edges during a slice, so islands execute lock-free across OS worker threads (`host/threading/`) and commit outputs in canonical `machine_id` order at the slice barrier.
- **Coupled multi-machine islands** (e.g., GameCube + 4× GBA over JOYBUS): scheduled together using the island's minimum physical wire propagation horizon `Q` (`min_propagation_ps`), timestamped packet queues, and lazy catch-up. Simultaneous events break ties canonically by `(timestamp_ps, priority, machine_id, port_id)`.

## 4. Settings Isolation & `.ntas` v2 Movies

- `DeterministicHardwareProfile` (console kind, region, revision, crystal ppm trim, initial RTC unix timestamp, deterministic flags, FNV-1a digest) is embedded inside every `.ntas` header.
- `HostPresentationSettings` (resolution scale, aspect, audio volume, keybinds, UI theme, library paths) is a distinct type never accepted by `runtime/` or `consoles/`.
- `.ntas` v2 supports both `StartMode::ColdBoot` and `StartMode::FromSavestate` (embedding a whole-universe `NTST0001` checkpoint), and survives arbitrary mid-run console power-off / hard-reset / cold-boot cycles cleanly because events are stamped on `UniverseTime`.
