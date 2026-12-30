# Nintendo 64 Deterministic TAS Tapes (`.ntas` v2)

This folder holds verified, hash-locked binary TAS movies in Nostalgia's unified `NTAS0002` (`.ntas` v2) wire format (see `runtime/timeline/ntas.omg` and `consoles/n64/state/ntas_bridge.omg`). Legacy `.i64m` containers remain losslessly importable via `import_i64m_to_ntas`. Each tape embeds its `DeterministicHardwareProfile`, initial topology, canonical subframe `PhysicalEvent` stream, and `expected_final_hash` for 100% bit-exact replay determinism across Tier-1 and Fused Tier-2.

## Included Tapes

| Tape | Target ROM | Frames | What It Demonstrates |
|---|---|---:|---|
| `sm64_castle_courtyard.ntas` | `Super Mario 64 (USA).z64` | 2,500 | Boots Mario Head, enters File A, clears Peach's intro, and runs/jumps Mario across Peach's Castle Courtyard in live 3D. |
| `mk64_luigi_raceway.ntas` | `Mario Kart 64 (USA).z64` | 1,680 | Navigates Title → 1P Mario GP 50cc → Mushroom Cup and races Mario off the starting line on live 3D Luigi Raceway. |
| `ssb_battle.ntas` | `Super Smash Bros. (USA).z64` | 1,720 | Navigates Intro → 1P Game → Character Select (Fox) and launches into live 3D 1P Battle. |
| `sm64_device_perturbations.ntas` | `Super Mario 64 (USA).z64` | 1,100 | **Arbitrary physical/peripheral TAS**: mid-frame P1 controller rip-out (`subframe_step=42000`), intermittent contact bounce, MemPak → RumblePak hot-swaps, mid-frame P1 re-plug (`subframe_step=12000`), and mid-frame front-panel Soft Reset NMI (`subframe_step=65536`) rebooting cleanly back to 3D Mario Head. |
| `oot_hyrule_field.ntas` | `Legend of Zelda, The - Ocarina of Time (U) (V1.2) [!].z64` | 900 | CIC-6105 + SRAM 32K cold boot into 3D Hyrule Field title intro & menu navigation. |
| `fzero_x_mute_city.ntas` | `N64/F-Zero X (U) [!].z64` | 720 | High-speed 60 FPS 3D racer boot, GP menu navigation, and analog steering inputs. |
| `banjo_tooie_spiral_mountain.ntas` | `N64/Banjo-Tooie (U) [!].z64` | 720 | CIC-6105 + EEPROM 16K heavy RSP/RDP boot & menu determinism verification. |
| `pikachu_vru_mic_stress.ntas` | `N64/Hey You, Pikachu! (U) [!].z64` | 600 | **NUS-020 VRU Microphone peripheral TAS**: attaches Port 4 VRU at boot, exercises mid-frame VRU hot-unplug (`subframe_step=24000`) and re-plug (`subframe_step=8192`), and deterministically injects spoken voice words (`InjectVruWord`) over Joybus. |

## Regenerating & Verifying All 8 Tapes (Pure Omega)

```sh
omega build tools/n64_tapes/build.omg
./tools/n64_tapes/build/nostalgia_n64_build_tapes --verify --tier2 /Users/zcanann/Games consoles/n64/tapes
```
