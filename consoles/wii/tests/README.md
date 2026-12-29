# `wii/tests` — Starlet Wii Verification Suite

Deterministic Psi + Native verification suite (`omega build --compare-tests wii/build.omg`).

| File | Responsibility |
| --- | --- |
| [`tests.omg`](tests.omg) | Core dual-CPU, IPC, `HW_AHBPROT`/`HW_MEM2_PROT`, BS2 globals, AES/SHA/NAND, Wii disc crypto, IOS IPC, and `"SWIST001"` savestate roundtrip + tamper rejection tests. |
| [`boot_bt_tests.omg`](boot_bt_tests.omg) | Bluetooth HCI Wiimote+Nunchuk IPC roundtrip and full MEM1/MEM2 DOL + partition boot tests. |
