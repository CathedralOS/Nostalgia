# `consoles/wii` — Nintendo Wii Dual-Processor Console Package

Pure-Omega, statically crash-free (`reaches none`, zero `crashes?`, zero `Unsafe`) silicon model (`nostalgia_console_wii`) of the Nintendo Wii running **both** hardware processors concurrently on a shared deterministic 729 MHz master clock without HLE shortcuts.

## Directory Layout & Entry Points

| Path | Responsibility |
| --- | --- |
| [`console.omg`](console.omg) | **Package entry point**: `WiiConsole` dual-CPU assembly coupling **Broadway** (PowerPC 750CL at 729 MHz, `silicon_ppc`) and **Starlet** (ARM926EJ-S at 243 MHz, `silicon_arm`, exact 3:1 clock ratio) with Hollywood Timer (1.8984375 MHz = 729 MHz / 384), dual `MicroTlb`s, BS2 low-memory initialization, and `step_wii_slice`. |
| [`memory_map.omg`](core/memory_map.omg) | Dual-view `HardwareBus<WiiMemoryView<'bus>>` conformances (`BroadwayBus` & `StarletBus`) enforcing `HW_AHBPROT` and `HW_MEM2_PROT` hardware boundaries across MEM1, MEM2, SRAM, Boot0, and Hollywood MMIO. |
| [`boot.omg`](core/boot.omg) | Wii DOL + Apploader + MEM1/MEM2 boot loader (`load_wii_dol_into_mem`, `HID4.SBE` BATs, BS2 low-memory globals, and `extract_wii_partition_boot_info`). |
| [`disc_crypto.omg`](core/disc_crypto.omg) | Wii optical disc partition table (`0x0004_0000`), partition header (`0x02C0`), Ticket (`0x02A4`) AES-128-CBC title-key decryption, and 32 KiB (`0x8000`) cluster decryption with H0/H1/H2/H3 SHA-1 verification. |
| [`savestate.omg`](state/savestate.omg) | Complete `"SWIST001"` binary savestate codec (`serialize_wii_savestate` / `deserialize_wii_savestate`) with 64-bit FNV-1a tamper detection covering Broadway, Starlet, Hollywood, IPC, NAND, IOS, Wiimote BT, and MEM1/MEM2/SRAM/NAND slices. |
| [`hollywood/`](hollywood/README.md) | Hollywood SoC silicon room: [`hollywood.omg`](hollywood/hollywood.omg), [`crypto.omg`](hollywood/crypto.omg), and [`ipc.omg`](hollywood/ipc.omg). |
| [`ios/`](ios/README.md) | Starlet IOS & Bluetooth room: [`ios.omg`](ios/ios.omg), [`devices.omg`](ios/devices.omg), and [`wiimote_bt.omg`](ios/wiimote_bt.omg). |
| [`hardware/`](hardware/README.md) | Physical `RVL-001` Fabrica hardware package (`nostalgia_console_wii_hardware`): Hollywood `.fab` RTL circuits (reusing GameCube Flipper `gc_vi.fab`/`gc_pi.fab`), 4-layer `RVL-CPU-01` PCB, sculptural enclosure + 12°-angled display stand CAD, and `RVL-002` 5-rail power/thermal model. |
| [`tests/`](tests/README.md) | Psi + Native verification suite: [`tests/tests.omg`](tests/tests.omg) and [`tests/boot_bt_tests.omg`](tests/boot_bt_tests.omg). |
| [`build.omg`](build.omg) | Package build and test plan (`StarletWiiTests::run`). |

## Verification

```powershell
omega build --compare-tests consoles/wii/build.omg
omega --check consoles/wii/hardware/build.omg
```
