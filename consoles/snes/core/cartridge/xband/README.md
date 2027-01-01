# XBAND offline startup

[Cartridge detection](../cartridge.omg) checks the extended maker and product code `69XBND`, fast HiROM, ROM with battery RAM and the 64 KiB size. [Memory](../../bus/memory.omg) routes bank `$E0` to backup RAM and the even addresses from `$FB:C180` through `$FB:C1BE` to the [data pump](driver.omg). Other cartridges retain their normal mappings.

## Evidence

The US firmware writes different values to `$E0:0000` and checks for aliasing at `$E0:8000`. With ordinary HiROM decoding the US CPU executed STP at `$D0:3AD8` on field 101. The Japanese CPU stopped on field 102. Mapping the full bank allowed both to upload sound code, then both polled the modem before drawing.

The US bus trace writes X address `$36`, strobes `$8A` at register `$1D`, sets software reset at `$04`, then waits for an empty transmit buffer at `$1E` and reads `$46` at `$19`. Compare the [XBAND register notes](https://wiki.superfamicom.org/xband-registers) and section 3 of the [Rockwell RC96V24DP family data sheet](https://dtsheet.com/doc/755266/etc-rc9624dp). The reset byte is a provisional initial value inferred from firmware and register notes. Writing the port or transferring X data replaces it.

[Tests](tests.omg) cover bus isolation, backup persistence, independent X and Y spaces, software reset and configuration completion. [Replay](../../../lab/replay.omg) compares all 32 port bytes and five internal word banks. The [Start tape](../../../../../tests/snes/xband/start.sgc) presses Start for four fields after field 700. With two standard pads, the [catalog checks](../../../../../tests/snes/catalog/README.md#reviewed-milestones) and headless checkpoint replay reached these pictures at field 840.

| Image | SHA-256 | Picture |
| --- | --- | --- |
| US | `6bf730cc8c70d086fd09e34209e079ff817f04b90e4da6742b77d751aa1ff3d9` | Four new player slots |
| Japan | `cb804a832aa25aac23ceaee24b1c21c26948de2ae0c3407809c83aa8fb921017` | Request to unplug controller two |

## Controller detection

The Japanese firmware checks for a second controller. Try these examples from the repository root with empty save RAM.

```sh
archive="$HOME/Games/SNES/X-Band Modem BIOS.7z"
jp="X-Band Modem BIOS (J).smc"
build/player/omega-program --replay tests/xband/solo.sgc "$archive" "$jp"
build/player/omega-program --replay tests/xband/unplug.sgc "$archive" "$jp"
```

* [Solo](../../../../../tests/snes/xband/solo.sgc) starts with an empty second socket. Field 1,200 shows the complete introduction. Pressing A advances to phone settings by field 1,430.
* [Unplug](../../../../../tests/snes/xband/unplug.sgc) starts with two pads. The second socket becomes empty on field 901. A on field 946 dismisses the warning and the introduction is visible by field 1,450. Leaving the second pad connected with identical button presses produced the warning digest `658b9264a2fa869a` at field 1,450. Unplugging without pressing A also left the warning on screen.

## Limits

Transfers and configuration complete synchronously. Register defaults, address mirrors, internal I/O side effects and timing still need board measurements. There is no signal processing, line, modem interrupt delivery, service, card, keyboard or pass-through cartridge emulation. The rest of the adapter ASIC is unmapped and can still read as ordinary ROM. These checks cover offline startup.
