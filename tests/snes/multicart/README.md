# Multicart replays

Each `slotN.sgc` tape waits 100 fields, moves down N−1 times and presses Start. Use the default `[p1]` member. [Board notes](../../../consoles/snes/core/cartridge/multicart/README.md) describe the mapping assumptions. The table covers all 45 menu positions. Numbers identify menu positions, including repeated entries. The 21 in-range selections passed headless checkpoint replay. The other 24 stopped with exit 3 in both headless playback and catalog replay. These results describe the listed files, without establishing how much data was on the original boards.

| Archive | Image SHA-256 prefix | In-range selections | Outside image |
| --- | --- | --- | --- |
| Super 5-in-1 | `19ec752f0918a739` | 1–2 Dragon Ball Z 2 and 3 | 3–5 |
| Super 6-in-1 | `c133f32f587dfccc` | 1 Mega Man X, 2 Super Mario World, 3 Super Battletank, 4 Tom & Jerry, 5 Top Gear, 6 Puzzle Bobble | None |
| Super 7-in-1 | `173c9dd869cf78b4` | 2 Power Rangers, 6 Top Gear | 1, 3–5, 7 |
| Super 7-in-1 1997 | `45bef58c05016377` | 1–4 Super Mario All-Stars, 6 International Superstar Soccer, 7 Ranma ½ | 5 |
| Super 9-in-1 | `c57f7c7a7dfa17e8` | 2 Ranma ½, 3 Sonic, 4 Raiden Densetsu, 5 Super Double Dragon | 1, 6–9 |
| Super 11-in-1 | `83cbb6ada84462f4` | 1 Top Gear 3000 | 2–11 |

The four All-Stars entries select the same page. Their intro pictures differ because the tapes spend different amounts of time in the menu. The two Ranma intros matched byte for byte when sampled 60 fields apart to account for five additional Down presses. Top Gear reached the same title screen in two images with different selectors. Top Gear 3000 reached opening narration. These checks cover startup and selected gameplay, leaving later stages untested.

## Power cycle

The [switch tape](switch.sgc) plays Super Mario World through entry into Yoshi's Island 1, then cycles power after field 3,200 and selects Puzzle Bobble. With no initial save, the 2 KiB save at field 3,200 had SHA-256 prefix `1e9f9fdfa49397b0`. It was byte-identical after field 4,700. The final picture matched a fresh launch of slot 6 at field 1,500. Start each run with an unused save path.

```sh
games="$HOME/Games/SNES"
7zz x -so "$games/Super 6-in-1.7z" | build/engine/omega-program 3200 --save build/mario.sav --verify tests/snes/multicart/switch.sgc >build/mario.ppm
7zz x -so "$games/Super 6-in-1.7z" | build/engine/omega-program 4700 --save build/switched.sav --verify tests/snes/multicart/switch.sgc >build/switched.ppm
cmp build/mario.sav build/switched.sav
```

## Picture checks

From the repository root with the [catalog runner](../catalog/README.md) built, run these checks with a fresh process per tape.

```sh
set -e
catalog=build/catalog/omega-program
games="$HOME/Games/SNES"
"$catalog" --check tests/snes/multicart/slot1.sgc 5e0bd36f1ee61c7f "$games/Super 5-in-1.7z" 1500
"$catalog" --check tests/snes/multicart/slot2.sgc b277d62088991eb4 "$games/Super 5-in-1.7z" 1500
"$catalog" --check tests/snes/multicart/slot1.sgc 4c4b85998034924c "$games/Super 6-in-1.7z" 2850
"$catalog" --check tests/snes/multicart/slot2.sgc 3143f64daa49d44f "$games/Super 6-in-1.7z" 1500
"$catalog" --check tests/snes/multicart/slot3.sgc 0001b2a98b29d9d3 "$games/Super 6-in-1.7z" 1500
"$catalog" --check tests/snes/multicart/slot4.sgc 2bbbc8de4c703e21 "$games/Super 6-in-1.7z" 1500
"$catalog" --check tests/snes/multicart/slot5.sgc f76a8259f82b5a0a "$games/Super 6-in-1.7z" 1500
"$catalog" --check tests/snes/multicart/slot6.sgc 7974e173bb9b362c "$games/Super 6-in-1.7z" 1500
"$catalog" --check tests/snes/multicart/slot2.sgc 01c1a6bec70ca70e "$games/Super 7-in-1.7z" 1500
"$catalog" --check tests/snes/multicart/slot6.sgc f76a8259f82b5a0a "$games/Super 7-in-1.7z" 1500
"$catalog" --check tests/snes/multicart/slot1.sgc f793f0d6401b8ebe "$games/Super 7-in-1 1997.7z" 1500
"$catalog" --check tests/snes/multicart/slot2.sgc 93f3dfb14cc899be "$games/Super 7-in-1 1997.7z" 1500
"$catalog" --check tests/snes/multicart/slot3.sgc d7d2367ceb3d5efe "$games/Super 7-in-1 1997.7z" 1500
"$catalog" --check tests/snes/multicart/slot4.sgc a2a6c36465fac0fe "$games/Super 7-in-1 1997.7z" 1500
"$catalog" --check tests/snes/multicart/slot6.sgc 8cefa644ab828919 "$games/Super 7-in-1 1997.7z" 950
"$catalog" --check tests/snes/multicart/slot7.sgc 93daf4410e764d0e "$games/Super 7-in-1 1997.7z" 1010
"$catalog" --check tests/snes/multicart/slot2.sgc 93daf4410e764d0e "$games/Super 9-in-1.7z" 950
"$catalog" --check tests/snes/multicart/slot3.sgc 1a028cb89c777596 "$games/Super 9-in-1.7z" 1500
"$catalog" --check tests/snes/multicart/slot4.sgc 31020ca8c4189761 "$games/Super 9-in-1.7z" 950
"$catalog" --check tests/snes/multicart/slot5.sgc eacacfd216368fe5 "$games/Super 9-in-1.7z" 1500
"$catalog" --check tests/snes/multicart/slot1.sgc 5a4dd319756aa636 "$games/Super 11-in-1.7z" 1500
"$catalog" --check tests/snes/multicart/switch.sgc 79a6c2ebdeca774a "$games/Super 6-in-1.7z" 3200
"$catalog" --check tests/snes/multicart/switch.sgc 7974e173bb9b362c "$games/Super 6-in-1.7z" 4700
```

For an out-of-range control, run the command below separately. The first column should be `a`, the field count `007d` and the exit status 3.

```sh
build/catalog/omega-program --replay tests/snes/multicart/slot3.sgc "$HOME/Games/SNES/Super 5-in-1.7z" 240
```
