# Super Nintendo (`SHVC-CPU-01` / `SNS-001`) Send-to-Fab EDA, Mechanical CAD & Power Package

Standalone pure-Omega Fabrica manufacturing package inside `SuperGameCom/physical/eda/`, directly addressing the [Revisit with Fabrica manufacturing support](../README.md#revisit-with-fabrica-manufacturing-support) roadmap without disturbing the pinned legacy SDK digital benches in `SuperGameCom/physical/*.omg`.

## Architecture & Module Map

- [`build.omg`](build.omg) — Standalone package (`supergamecom_physical_eda`) depending only on `../../../Fabrica/source/{geometry,manufacturing,pcb,electrical}` and `{omega}`.
- [`snes_pcb.omg`](snes_pcb.omg) — 4-layer `SHVC-CPU-01` motherboard, 2-layer `SHVC-1A0N` LoROM cartridge PCB, LCSC/MPN BOM metadata, 62-pin `verify_board_link` cross-board interconnect, Gerber X2 + Excellon verification, KiCad 8 lossless round-trip, and JLCPCB fab-pack ZIP export.
- [`snes_cad.omg`](snes_cad.omg) — `SNS-001` console shell (`200 × 242 × 72 mm`) and `SNS-006` cartridge housing (`132 × 86 × 20 mm`) parametric CAD with FDM DFM verification, zero-protrusion checks, binary STL, Wavefront OBJ, and 6-part `.3mf` print-bed plate export.
- [`snes_power.omg`](snes_power.omg) — `SNS-002` `10 V DC → fuse/1N4001 diode → LM7805 5.0 V` nodal power & thermal solver comparing Idle LoROM, Active Mode-7 LoROM, and Active Mode-7 + Super FX (`GSU-2`) workloads.
- [`eda_test.omg`](eda_test.omg) — Comprehensive `--compare-tests` suite proving every physical gate identically on both the Psi interpreter and native `macos_arm64`.

## Board Revisions, Stackups & Dimensions

| Assembly | Revision | Dimensions | Layers / Stackup | Edge Pitch / Finish | Fab Pack |
|---|---|---|---|---|---|
| Motherboard | `SHVC-CPU-01` | `205 × 135 × 1.6 mm` | 4-layer (`F.Cu`, `In1.Cu` GND, `In2.Cu` `+5 V`, `B.Cu`) | `2.50 mm` 62-pin cart socket (`J1`), 6× M3 holes | 13-file JLCPCB ZIP |
| Cartridge PCB | `SHVC-1A0N` | `92 × 58 × 1.6 mm` | 2-layer (`F.Cu`, `B.Cu`) | `2.50 mm` 62-pin ENIG gold fingers (`J1`), 2× M3 holes | 11-file JLCPCB ZIP |
| Console Shell | `SNS-001` | `200 × 242 × 72 mm` | `2.5 mm` wall (`36 mm` lower + `36 mm` upper), 6 M3 bosses | `136 × 26 mm` cart aperture, zero PCB protrusion | STL, OBJ, 6-part `.3mf` |
| Cartridge Shell | `SNS-006` | `132 × 86 × 20 mm` | `2.0 mm` wall (`10 mm` front + `10 mm` rear) | `98 × 64 mm` internal PCB pocket, zero protrusion | Included on `.3mf` plate |

### Verified 62-Pin Mating (`SHVC-CPU-01::J1` ↔ `SHVC-1A0N::J1`)

`snes_cartridge_link()` verifies **31 mated signals** across the separate console and cartridge assemblies via `fabrica_pcb::interconnect::verify_board_link` with **0 missing pins, 0 voltage mismatches, and 0 unconnected nets**:

- **Power & Ground**: `+5 V` (Pin 27), `GND` (Pin 5)
- **Address Bus**: `A0..A11` (Pins 37–48), `A12..A15` (Pins 11–14)
- **Data Bus**: `D0..D3` (Pins 19–22), `D4..D7` (Pins 50–53)
- **Control & Clock**: `MASTER_CLK` 21.477 MHz (Pin 1), `/WRAMSEL` (Pin 23), `RESET_N` (Pin 26), `/ROMSEL` (Pin 49), `CIC_CLK` (Pin 56)

## Power & Thermal Budget (`10 V DC → 7805 5.0 V`)

Nodal simulation via `electrical::power_tree` (`SNS-002` `10.8 V` open-circuit, `220 mΩ` source + 1.5 A fuse ESR, `1N4001` reverse-protection diode drop to `9.9 V`, cascaded `LM7805` `5.0 V` LDO, `T_a = 25.0 °C`):

| Workload | +5 V Current | Load Power | 7805 Dissipation | 7805 `T_j` (Heatsink `14 °C/W`) | 7805 `T_j` (Bare `65 °C/W`) |
|---|---|---|---|---|---|
| Idle LoROM (`SHVC-1A0N`) | `630 mA` | `3.15 W` | `3.09 W` | `68.2 °C` (safe `< 125 °C`) | `225.6 °C` (fault) |
| Active Mode-7 LoROM | `760 mA` | `3.80 W` | `3.72 W` | `77.1 °C` (safe `< 125 °C`) | `267.0 °C` (fault) |
| Active Mode-7 + Super FX (`GSU-2`) | `980 mA` | `4.90 W` | `4.80 W` | `92.2 °C` (safe `< 125 °C`) | `337.1 °C` (fault) |

The `3.72–4.80 W` linear regulator loss quantitatively confirms why the stock `SHVC-CPU-01` bolts `VR1` (`7805`) to an aluminum chassis heatsink, while all console and Super FX ICs remain safely below `85 °C`.

## Build, Format & Verification Commands

```sh
OMEGA=/Users/zcanann/Documents/Projects/Omega/target/release/omega
export OMEGA_LIBRARY_ROOT=/Users/zcanann/Documents/Projects/Omega/source/library

# Format pure-Omega sources
"$OMEGA" source format /Users/zcanann/Documents/Projects/SuperGameCom/physical/eda

# Run full Psi vs native macos_arm64 --compare-tests suite
"$OMEGA" build --target macos_arm64 --compare-tests \
  --build-dir /Users/zcanann/Documents/Projects/SuperGameCom/build/physical-eda \
  /Users/zcanann/Documents/Projects/SuperGameCom/physical/eda/build.omg

# Cross-compile to freestanding WebAssembly
"$OMEGA" build --target wasm32_freestanding \
  --build-dir /Users/zcanann/Documents/Projects/SuperGameCom/build/physical-eda-wasm \
  /Users/zcanann/Documents/Projects/SuperGameCom/physical/eda/build.omg
```
