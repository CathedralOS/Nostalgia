# Atlantis Core GBC (`core_gbc/`)

Pure, statically crash-free (`reaches none`) Game Boy / Game Boy Color (`CGB-001`) emulation core written in [Omega](https://github.com/CathedralOS/Omega) on top of [`Silicon/processors/sm83`](../../Silicon/processors/sm83). Compiles cleanly on both native (`macos_x86_64`) and `wasm32_freestanding` targets with zero OS, heap, or proprietary BIOS dependencies.

## Entry Point

- **[`console.omg`](console.omg)** — Top-level `GbcConsole [copy]` facade and `GbcBus` implementing `silicon_sm83::bus::Bus`, exposing `boot_cgb`, `step_instruction`, `step_frame` (exact 70,224 dots -> 160×144 RGB555 LCD frame + 44.1 kHz stereo PCM), `set_keypad`, `set_cartridge_present`, `set_audio_volume`, `framebuffer_hash`, and `audio_hash`.

## Module Catalog

| Module | Responsibility |
| --- | --- |
| [`build.omg`](build.omg) | Package manifest (`atlantis_core_gbc`), `silicon_sm83` dependency, and `CoreGbcTests::run` test registration. |
| [`console.omg`](console.omg) | Canonical `GbcConsole [copy]`, `GbcBus` SM83 bus implementation, memory map & MMIO router, M-cycle scheduler (normal & CGB double-speed), GDMA/HDMA/OAM DMA, and frame runner. |
| [`memory.omg`](memory.omg) | Zero-valid `GbcMemory` storage (`VRAM`, `WRAM`, `OAM`, `HRAM`, `SRAM`, `BG/OBJ CRAM`, `160×144 RGB555 framebuffer`, `audio_pcm`), Wasm-safe slice helpers, and `CartridgeState` supporting `ROM-ONLY`, `MBC1`, `MBC2`, `MBC3 (+ RTC latch)`, `MBC5`, and hot-unplug open-bus (`0xFF`). |
| [`ppu.omg`](ppu.omg) | 160×144 CGB + DMG PPU with exact scanline modes (`80 / 172 / 204` dots + VBlank = `70,224` dots/frame), STAT IRQ rising-edge blocking, CGB `VBK`/`BCPS`/`BCPD`/`OCPS`/`OCPD`, BG attributes, Window internal line counter, and 40 OAM sprites (10/scanline, 8×8 & 8×16, CGB vs DMG priority). |
| [`apu.omg`](apu.omg) | Full 4-channel DMG/CGB APU (`Pulse 1` w/ sweep, `Pulse 2`, 32×4-bit `Wave`, LFSR `Noise`), `NR50`/`NR51`/`NR52`, 512 Hz frame sequencer, 44.1 kHz stereo PCM mixer, volume scale/mute perturbation, and FNV-1a audio hash. |
| [`timers_io.omg`](timers_io.omg) | 16-bit internal `DIV` counter + `TIMA`/`TMA`/`TAC` falling-edge timer & IRQ, active-low `P1`/`JOYP` matrix & IRQ, `SB`/`SC` Serial transfer & IRQ, CGB `RP` Infrared (`0xFF56`), `KEY1` double-speed (`0xFF4D`), `SVBK` WRAM banking (`0xFF70`), and `HDMA1..HDMA5` state. |
| [`boot_rom.omg`](boot_rom.omg) | Clean-room pure-Omega CGB/DMG post-boot CPU, I/O, and default RGB555 CRAM palette initializer (zero proprietary code or data). |
| [`demo_rom.omg`](demo_rom.omg) | Clean-room 32 KiB SM83 interactive CGB demo ROM (`build_demo_rom`) featuring 8 vivid CGB palettes, animated multi-palette checkerboard, controllable hero sprite (D-pad/A/B/Start/Select), and Pulse Ch1 chimes. |
| [`tests.omg`](tests.omg) | 6 `Psi == Native` regression tests (`CoreGbcTests::run`) covering demo ROM CGB color rendering & input, double-speed & VRAM/WRAM banking, GDMA/HDMA, MBC1/MBC3+RTC/MBC5, timers/joypad/serial/IR/APU, perturbations, and determinism. |

## Verification Commands

```sh
# Format sources
$OMEGA source format /Users/zcanann/Documents/Projects/Atlantis/core_gbc

# Run all tests comparing Psi interpreter == Native x86_64
$OMEGA build --target macos_x86_64 --compare-tests /Users/zcanann/Documents/Projects/Atlantis/core_gbc/build.omg

# Verify wasm32_freestanding compilation cleanliness
$OMEGA --check --target wasm32_freestanding /Users/zcanann/Documents/Projects/Atlantis/core_gbc/build.omg
```
