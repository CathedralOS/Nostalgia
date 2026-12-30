# `wii/ios` — Starlet IOS IPC Services & Bluetooth HID

Starlet IOS device drivers and BCM2045 Bluetooth HCI + L2CAP HID state machine driven through the authentic Hollywood IPC doorbell.

| File | Responsibility |
| --- | --- |
| [`ios.omg`](ios.omg) | **Entry point**: `0x20`-byte `IosIpcRequest` packet I/O, FD allocation, IOCTLV vector unpacking, and `service_hollywood_ipc_doorbell`. |
| [`devices.omg`](devices.omg) | IOS device node handlers: `/dev/di`, `/dev/es`, `/dev/fs`, `/dev/stm/immediate`, `/dev/usb/oh1/57e/305`, and `/dev/usb/oh0`. |
| [`wiimote_bt.omg`](wiimote_bt.omg) | BCM2045 Bluetooth HCI + L2CAP HID state machine for 4x Wii Remote + Nunchuk (`0x30`/`0x31`/`0x33`/`0x35`, IR dots, accelerometers, rumble, and `(x ^ 0x17) + 0x17` extension encryption). |

The virtual `/shared2/sys/SYSCONF` is a fixed 16 KiB profile. Its `MPLS.MOVIE` boolean records the MotionPlus introduction as already viewed for all titles. This allows normal disc startup on a configured console. First-use movie playback and persistent settings changes remain unimplemented.

The virtual ISFS directory view starts with empty `/tmp` and `/title/<high>/<low>/data` directories. Both ReadDir forms report zero entries, leaving any names buffer untouched. Deleting an absent file returns the ISFS missing-file result. The scratch data and creation counter do not provide a persistent directory tree.
