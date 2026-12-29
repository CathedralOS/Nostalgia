# Provenance: `consoles/wii`

- **Source repository:** `CathedralOS/Starlet`
- **Source commit:** `14a1e41`
- **Source paths:**
  - `wii/` (`console.omg`, `memory_map.omg`, `boot.omg`, `disc_crypto.omg`, `savestate.omg`, `hollywood/`, `ios/`, `tests/`)
  - `hardware/wii/` (Hollywood `.fab` RTL circuits, `rvl_pcb.omg`, `rvl_enclosure.omg`, `rvl_power.omg`)
  - `hardware/{sources_fixture.omg, tests_fab.omg, tests_physical_wii.omg}` (Wii RTL & physical verification suites)
- **Migration notes:**
  - Core console package renamed from `starlet_wii` to `nostalgia_console_wii`, with `Silicon` dependencies re-anchored to `../../../Silicon/...`.
  - Physical hardware & `.fab` RTL package split cleanly into `consoles/wii/hardware/` (`nostalgia_console_wii_hardware`), importing backward-compatible Flipper `.fab` sources and helpers from `../../gamecube/hardware` (`nostalgia_console_gamecube_hardware`, explicitly permitted by Rule 3c) and `Fabrica` from `../../../../Fabrica/source/...`.
  - Optical disc container codecs are NOT duplicated here; disc formats live in `media/discs/` (`nostalgia_media_discs`).
  - Preserves 100% pure, crash-free (`reaches none`, zero `crashes?`, zero `Unsafe`) dual-CPU Broadway + Starlet execution, Hollywood crypto/IPC/NAND/protection, IOS + Wiimote BT HCI, and `"SWIST001"` savestates.
