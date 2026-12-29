# `iris64_fabrica` — Physical Nintendo 64 Hardware Workbench

A pure `reaches none`, manufacture-ready physical hardware twin of a retail Nintendo 64 (`NUS-001` console, 4-layer `NUS-CPU-04` motherboard, 2-layer `NUS-01A-01` Game Pak cartridge, `NUS-005` controllers & accessory paks, `NUS-020`/`NUS-021` Voice Recognition Unit microphone, `NUS-002` PSU, and 12-pin Nintendo Multi-Out AV cable), built directly on [`CathedralOS/Fabrica`](https://github.com/CathedralOS/Fabrica) (`fabrica_pcb`, `fabrica_manufacturing`, `geometry`, `electrical`) and driven strictly by [`iris64_n64`](../n64/console.omg).

## Discoverability Architecture

| Path | Role |
|---|---|
| `n64_rig.omg` | **Main entry point** — `N64PhysicalRig`, `create_n64_rig`, `boot_physical_console`, `step_physical_frame`, `resample_av_cable_output`, and peripheral/VRU controls. |
| `board/nus_fabrica_pcb.omg` | **Real Fabrica `{fabrica_pcb}` models**: 4-layer `NUS-CPU-04` motherboard (`218 × 145 × 1.6 mm`, `In1.Cu` GND pour + `In2.Cu` split `+3.3V`/`+12V_AV` pours, `U1` VR4300, `U2` RCP, `U3`/`U4` RDRAM, `U5` PIF-NUS, `U8` MX8330, `U9` AVDC, `U12` VTERM LDO, `J1` Game Pak Slot, `J_EXP` Rambus Bay, `J_AV` Multi-Out, `J_PWR` PSU, `J_P1`–`J_P4` Joybus, `C1`–`C8`, 6 M3 holes), 2-layer `NUS-01A-01` Cartridge PCB (`96 × 56 × 1.2 mm`, `U1` Mask ROM, `U2` CIC-NUS-6102, `U3` Save IC, `EDGE1`), and verified cross-board card-edge link (`nus_cartridge_link`: `J1` ↔ `EDGE1`). Zero DRC, zero opens/shorts, lossless KiCad 8 round-trip, and Gerber X2 / Excellon self-audited. |
| `board/pcb_layout.omg` | System-level `NUS-CPU-04` & `NUS-01` placement metadata, Rambus 28 Ω length-match checks, and exact rational clock domains (`93.75 MHz` VR4300 / `62.5 MHz` RCP / `250 MHz` RDRAM). |
| `manufacturing/nus_cad.omg` | **Real Fabrica `{geometry}` + `{fabrica_manufacturing}` CAD & DFM**: watertight sculpted `NUS-001` lower shell, multi-cutout upper shell (cartridge + expansion bay pockets), `NUS-01` cartridge shell, beveled expansion bay cover, and hollow `solid::Shell` enclosure with front/rear port cutouts — verified via `dfm_print::check_print_dfm(fdm_rules())`, `stl::verify_binary_stl`, `obj::write_obj`, `plate_3mf::write_multi_part_plate_3mf`, and `three_mf::export_plate`. |
| `manufacturing/exports.omg` | Pure `reaches none` Fabrica-backed export entry points: 13-file 4-layer `export_nus_cpu04_gerber_zip`, 11-file 2-layer `export_nus01_cart_gerber_zip`, `export_nus_cpu04_kicad_pcb`, `export_nus001_plate_3mf`, `export_nus001_shell_stl`, `export_nus001_shell_obj`, plus delegated `export_bom_csv`, `export_cpl_csv`, `export_gerber_top_copper`, `export_gerber_board_outline`, `export_enclosure_obj`, and `export_kicad_netlist`. |
| `electrical/power_tree.omg` | `NUS-002` dual-rail PSU (`+3.3V` / `+12V_AV`), SW1/SW2 switches, `J_EXP` Rambus continuity (`{electrical}/contacts.omg`), `U8 MX8330` clocks, AND real Fabrica `{electrical}/power_tree.omg` multi-rail DC/DC + LDO + junction thermal solver (`solve_nus001_power_tree`) modeling `+3.3V`, `+1.8V_VTERM`, `+12V_AV`, `+5V_AV`, and 4 MiB Jumper Pak vs 8 MiB Expansion Pak thermal dissipation. |
| `electrical/cartridge.omg` | 50-pin `P1` cartridge slot & `NUS-01` Game Pak PCB (`Mask ROM`, `CIC-NUS-6101..6106`, Save IC `EEPROM 4K/16K`, `SRAM 32K + CR2032` battery retention, `MX29L1100 FlashRAM 128K`) with insertion & contact continuity. |
| `electrical/cables.omg` | 4× front Joybus ports (`J1`–`J4`) and all **12 pins of the Nintendo Multi-Out AV Port (`P2`)** (`R/G/B`, `CSYNC`, `Y/C`, `CVBS`, `Audio L/R`, `+5V`, `GND`) with `Unplugged`, `Composite (SHVC-008)`, `S-Video (NUS-009)`, and `RGB SCART` cables + per-pin fault injection. |
| `electrical/peripherals.omg` | Full retail peripheral ecosystem: **`NUS-005` Controller**, **`NUS-004` Controller Pak** (`32 KiB SRAM + CR2032`), **`NUS-013` Rumble Pak**, **`NUS-019` Transfer Pak**, and **`NUS-020`/`NUS-021` Voice Recognition Unit (VRU)** on Port 4. |
| `electrical/sink.omg` | Isolated `ExternalAvSink` display & stereo L/R audio monitor capturing video and audio strictly across the 12-pin Multi-Out cable. |
| `mechanics/chassis.omg` | Real-millimeter `NUS-001` enclosure (`260 × 190 × 73 mm`), heatsink thermal model, dust flaps, and inspection view modes. |
| `inventory/catalog.omg` & `readings.omg` | 36-component hierarchical N64 BOM & 45 live electrical/clock/AV/peripheral/VRU telemetry selectors encoded to Fabrica's canonical `FIC2` wire format. |
| `render/assembly.omg` & `render/ray.omg` | Pure `reaches none` 3D ray-traced `NUS-001` physical console in **Assembled**, **Cutaway**, and **Exploded** views. |
| `circuits/*.fab` & `circuits/verify/` | 6 synthesizable `.fab` circuit modules (`n64_power_reset.fab`, `n64_rambus_term.fab`, `n64_mi_irq.fab`, `n64_joybus_mux.fab`, `n64_multiout_gate.fab`, `n64_board.fab`) compiled & simulated with Fabrica's real compiler/simulator. |
| `demo/` | Native `iris64_fabrica_demo` executable (`iris64_fabrica_demo [rom_path] [frames] [out_dir]`) that boots a real N64 ROM, captures live Multi-Out AV + cable faults, exercises Port 4 VRU + Rumble peripherals, renders 3D physical views, and exports all manufacture-ready 4L/2L Gerber X2, Excellon, KiCad 8 `.kicad_pcb`, 4-part `.3mf`, binary `.stl`, sculpted `.obj`, BOM/CPL, and `FIC2` files. |
| `n64.html` & `tools/bundle_html.omg` | Self-contained, offline interactive **WebGPU/WebGL2 Fabrica Studio Workbench** (`../apps/workbench/`) embedding the real `wasm32_freestanding` `iris64_n64_workbench.wasm` built via pure Omega (`iris64_bundle_html` — zero Python): 24-part articulated disassembly-fidelity `NUS-001` shell, internal teardown stack, live-baked 4-layer `NUS-CPU-04` motherboard, 2-layer `NUS-01A-01` cartridge, physical cables & peripherals, CRT TV `MAT_SCREEN` driven over the 12-pin Multi-Out cable, drag-to-flash `.z64`/`.v64`/`.n64` ROM play, and in-browser `.3mf` / `.stl` / 13-file `gerbers.zip` downloads. |
| `tests.omg` | 14 pure & end-to-end hardware tests covering power rails, Rambus bay termination, cartridge seating, live Multi-Out AV + cable faults, FIC2 catalog, 3D renders, peripheral + VRU ecosystem, 4L `NUS-CPU-04` DRC/connectivity/Gerbers/KiCad 8/13-file ZIP, 2L `NUS-01` cart/11-file ZIP + cross-board `verify_board_link`, watertight CAD + FDM DFM + binary STL + `.3mf` plates, and multi-rail power/thermal solver. |

## Running & Verifying

Requires `CathedralOS/Fabrica` checked out alongside `Iris64` (`../Fabrica`):

```sh
# Format and run all 14 iris64_fabrica tests (Psi interpreter + native ARM64)
$OMEGA source format fabrica
$OMEGA build --target macos_arm64 --compare-tests --build-dir /tmp/iris64_fabrica_test fabrica/build.omg

# Build standalone offline WebGPU/WebGL2 Wasm Studio HTML bundle (100% pure Omega, zero Python)
$OMEGA build --target wasm32_freestanding --build-dir /tmp/iris64_wasm apps/workbench/build.omg
$OMEGA build --build-dir /tmp/iris64_bundler fabrica/tools/build.omg
/tmp/iris64_bundler/iris64_bundle_html ../Fabrica/source/distribution/desktop/wasm.html.in /tmp/iris64_wasm/iris64_n64_workbench.wasm fabrica/n64.html

# Type-check demo and top-level workspace
$OMEGA --check fabrica/demo/build.omg
$OMEGA --check build.omg

# Compile & simulate all 6 verified .fab circuit modules via Fabrica's compiler + simulator
$OMEGA run --tests fabrica/circuits/verify/build.omg

# Export full manufacture-ready deliverables via pure-Omega CLI
$OMEGA build --build-dir /tmp/iris64_fabrica_demo fabrica/demo/build.omg
/tmp/iris64_fabrica_demo/iris64_fabrica_demo "/Users/zcanann/Games/Super Mario 64 (USA).z64" 480 /tmp/iris64_fabrica_mfr
```
