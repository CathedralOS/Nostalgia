# Morita Shougi 2 replay checks

The [ST018 driver](../../../consoles/snes/core/chips/st018/README.md) runs the cartridge’s ARM firmware. Use the Japanese game image with SHA-256 `40cec32f4c1b5a2564b8bb2e825ca1314d2171edb8e934956a74827e14bc9972`. The [hardware research archive](https://www.caitsith2.com/snes/dsp/) identifies the 160 KiB little-endian firmware by SHA-256 `6df209ab5d2524d1839c038be400ae5eb20dafc14a3771a3239cd9e8acd53806`. Neither image is in this repository. Both players accept the raw firmware separately with `--st018` or appended to the game. File length is checked. Verify the digest separately.

## Two openings

Start with empty save RAM. Both tapes select the match room and human versus computer at level one. The human moves first. [Center](center.sgc) plays 5g–5f and 5f–5e. [Exchange](exchange.sgc) plays 7g–7f and captures the opposing bishop from 8h on 2b, choosing promotion. The computer answers both first moves with 3c–3d. The fourth moves differ.

| Tape | Field | Picture | PPM SHA-256 prefix |
| --- | ---: | --- | --- |
| Exchange | 900 | Main menu on green background | `1be3d70fb6fa7d4d` |
| Exchange | 1,710 | Initial position, cursor on 7f | `5e5800a73c88fab4` |
| Center | 2,200 | Pawns on 5f and 3d | `e587ee6c4de6efa7` |
| Exchange | 2,200 | Pawns on 7f and 3d | `a1c3fbbecaa84adf` |
| Exchange | 2,550 | Promotion choice with horse selected | `ebe4b06219cadbb6` |
| Center | 2,780 | Pawn on 5e, computer bishop on 3c | `70dded9c07c1610a` |
| Exchange | 3,100 | Silver recaptured on 2b, both players hold a bishop | `229f6b8751977876` |

Each position passed [checkpoint replay](../../../consoles/snes/lab/replay.omg). The ST018 comparison includes ARM PC, cycle count, RAM digest, bridge flags and bytes, transfer counts and the last eight console reads. At field 3,100 there were 902 writes to the data port and 902 reads. ARM cycles since reset were $36589A25. The PCM digest was `67f359b3f6786d07`.

## Reproduce

Use the [build commands](../../../docs/snes/README.md#play) for the player and [catalog](../catalog/README.md) for the picture checks.

```sh
set -e
catalog=build/catalog/omega-program
game="$HOME/Games/SNES/Hayazashi Nidan Morita Shougi 2.7z"
firmware=build/seta/st018.rom
"$catalog" --check tests/snes/st018/exchange.sgc ca44a7329e8b9c1c --st018 "$firmware" "$game" 900
"$catalog" --check tests/snes/st018/exchange.sgc 488ea1664cc54fae --st018 "$firmware" "$game" 1710
"$catalog" --check tests/snes/st018/center.sgc b08d99b45cbd6556 --st018 "$firmware" "$game" 2200
"$catalog" --check tests/snes/st018/exchange.sgc df46cb72bd737917 --st018 "$firmware" "$game" 2200
"$catalog" --check tests/snes/st018/exchange.sgc 6c9d78c662434a47 --st018 "$firmware" "$game" 2550
"$catalog" --check tests/snes/st018/center.sgc eead2bdf63c382f9 --st018 "$firmware" "$game" 2780
"$catalog" --check tests/snes/st018/exchange.sgc 3bf715c95befd634 --st018 "$firmware" "$game" 3100
7zz x -so "$game" | build/engine/omega-program 3100 --st018 "$firmware" --verify tests/snes/st018/exchange.sgc >build/exchange.ppm
shasum -a 256 build/exchange.ppm
```

The [original stall](../catalog/SWEEP.md#morita-shougi-2-startup-stall) is the negative control. A second control uses the center tape with the exchange digest at field 2,200. This must return row 8 and exit 3.

## Timing and scope

The direct interpreter executed every ARM step. Enabling the [wait optimization](../../../consoles/snes/core/chips/st018/waiting.omg) preserved the entire final PPM and headless diagnostic line at the menu, the first center-pawn reply and the exchange recapture. Single passes through the exchange took 25.65 and 5.59 user CPU seconds respectively on macOS ARM64. These runs used an appended image and no checkpoint verification. They establish agreement for these inputs. They leave ARM timing, computer play at other levels and physical console equivalence open.

The desktop smoke run opened the game archive with separate firmware and queued all 180 fields of audio using the dummy device. Separate and appended media matched at field 60. Missing, short, oversized, duplicate and unrelated firmware combinations exited 2 with no headless picture.
