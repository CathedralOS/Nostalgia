# Nintendo 64 Deterministic TAS Tapes (`.i64m`)

This folder holds verified, hash-locked binary TAS movies in the `"I64M\0\0\0\1"` wire format (see `consoles/n64/state/tas_movie.omg` and `consoles/n64/state/device_events.omg`, migrated from `CathedralOS/Iris64`). Each tape embeds its `rom_crc32` and `expected_final_hash` for 100% bit-exact replay determinism (`hash_matched=1`).

## Included Tapes

| Tape | Target ROM | Frames | What It Demonstrates |
|---|---|---:|---|
| `sm64_castle_courtyard.i64m` | `Super Mario 64 (USA).z64` | 2,500 | Boots Mario Head, enters File A, clears Peach's intro, and runs/jumps Mario across Peach's Castle Courtyard in live 3D. |
| `mk64_luigi_raceway.i64m` | `Mario Kart 64 (USA).z64` | 1,680 | Navigates Title → 1P Mario GP 50cc → Mushroom Cup and races Mario off the starting line on live 3D Luigi Raceway. |
| `ssb_battle.i64m` | `Super Smash Bros. (USA).z64` | 1,720 | Navigates Intro → 1P Game → Character Select (Fox) and launches into live 3D 1P Battle. |
| `sm64_device_perturbations.i64m` | `Super Mario 64 (USA).z64` | 1,100 | **Arbitrary physical/peripheral TAS**: mid-frame P1 controller rip-out (`subframe_step=42000`), intermittent contact bounce, MemPak → RumblePak hot-swaps, mid-frame P1 re-plug (`subframe_step=12000`), and mid-frame front-panel Soft Reset NMI (`subframe_step=65536`) rebooting cleanly back to 3D Mario Head. |
| `oot_hyrule_field.i64m` | `Legend of Zelda, The - Ocarina of Time (U) (V1.2) [!].z64` | 900 | CIC-6105 + SRAM 32K cold boot into 3D Hyrule Field title intro & menu navigation. |
| `fzero_x_mute_city.i64m` | `N64/F-Zero X (U) [!].z64` | 720 | High-speed 60 FPS 3D racer boot, GP menu navigation, and analog steering inputs. |
| `banjo_tooie_spiral_mountain.i64m` | `N64/Banjo-Tooie (U) [!].z64` | 720 | CIC-6105 + EEPROM 16K heavy RSP/RDP boot & menu determinism verification. |
| `pikachu_vru_mic_stress.i64m` | `N64/Hey You, Pikachu! (U) [!].z64` | 600 | **NUS-020 VRU Microphone peripheral TAS**: attaches Port 4 VRU at boot, exercises mid-frame VRU hot-unplug (`subframe_step=24000`) and re-plug (`subframe_step=8192`), and deterministically injects spoken voice words (`InjectVruWord`) over Joybus. |

## Regenerating & Verifying All 8 Tapes (Pure Omega)

```sh
omega build --build-dir build/n64_tapes tools/n64_tapes/build.omg
./build/n64_tapes/nostalgia_n64_build_tapes --verify /Users/zcanann/Games consoles/n64/tapes
```
