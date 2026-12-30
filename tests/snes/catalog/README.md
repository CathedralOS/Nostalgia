# Archive and replay checks

[main.omg](main.omg) loads the selected archive member and optional companion. [options.omg](options.omg) reads the command line. [probe.omg](probe.omg) runs the console and compares its video output.

```sh
omega build --offline --build-dir build/catalog tests/snes/catalog/build.omg
catalog=build/catalog/omega-program
games="$HOME/Games/SNES"
"$catalog" "$games/Gamars Puzzle.7z"
"$catalog" --replay tests/snes/cartridge/gamars.sgc "$games/Gamars Puzzle.7z" 1500
"$catalog" --check tests/snes/cartridge/gamars.sgc d2b50bec3fcd543f "$games/Gamars Puzzle.7z" 1500
```

Archive arguments are the game archive, decimal field number (1–65,535), optional base archive and optional exact game member. Use an empty string for the base to select a member of an ordinary cartridge. The neutral scan defaults to 320 fields. Both tape modes require a field number. They use the [player's SGC1 reader](../../../consoles/snes/lab/tape.omg), start with empty save RAM and count across power cycles. Input after the requested field is never consumed.

* The neutral scan reports [video changes](../../../docs/snes/VERIFICATION.md#library-sweep). Its column 11 is the last nonzero sample.
* `--replay tape` uses the same classification. Column 11 is the final field, including a black field. Visually check the corresponding headless picture before accepting a new baseline.
* `--check tape picture` requires a nonzero 16-digit hexadecimal digest. Only an exact match at the requested field returns success. A match establishes a reproducible visual milestone for this image and tape. Use headless `--verify` separately to check checkpoint replay, audio and machine state.

The digest starts at zero. Visit the 256 × 224 or 512 × 224 console picture in reverse raster order, XOR each 15-bit color into the accumulator and multiply by 1099511628211 modulo 2⁶⁴. The digest precedes any host display conversion. The probe samples every 16 fields counting back from the target. Fields count from the start of the tape. The diagnostic PC, pad polls, sound transfers and PPU writes describe the console since the latest power cycle.

The TSV row keeps the [original columns](../../../docs/snes/VERIFICATION.md#procedure-and-historical-baseline). Codes 1–4 retain their meaning in all modes. The sample and change counts expand to four hex digits for runs longer than 4,080 fields.

| Row code | Meaning | Exit status in check mode |
| --- | --- | --- |
| 7 | Invalid tape record encountered | 3 |
| 8 | Wrong final picture | 3 |
| 9 | Final picture matched | 0 |
| a | Selected multicart bank outside the image | 3 |

In check mode, archive, cartridge and execution failures also exit 3. Invalid arguments and unreadable tapes exit 2. The neutral scan still reports per-image failures in the row so a sweep can continue.

## Reviewed milestones

The [Cx4 suite](../cx4/README.md) checks 14 pictures across the US, European and Japanese releases of Mega Man X2 and X3. Two pairs compare the same field with and without movement inputs.

The [ST010 and ST011 suite](../setadsp/README.md) adds seven pictures across two racing releases and the original Morita Shougi. Pass `--st010 firmware` or `--st011 firmware` immediately before the archive path. Menu animation without firmware is insufficient evidence of gameplay.

The [ST018 suite](../st018/README.md) adds seven positions in two shogi openings. Pass `--st018 firmware` immediately before the archive path. The neutral sweep leaves this option off to keep the archive-only result reproducible.

The [multicart suite](../multicart/README.md#picture-checks) adds 23 checks for the six menu cartridges. Its separate out-of-range example also exits 3 in replay mode.

Run from the repository root. The first twelve checks cover [Gamars Puzzle](../../../docs/snes/VERIFICATION.md#gamars-puzzle), [Pro Mahjong Kiwame III](../../../docs/snes/VERIFICATION.md#pro-mahjong-kiwame-iii), [BS-X town](../../../docs/snes/VERIFICATION.md#bs-x-base-cartridge), six [memory packs](../../../docs/snes/VERIFICATION.md#bs-x-memory-packs) and both modes of [BS-X Baseball](../../../docs/snes/VERIFICATION.md#bs-x-baseball). Three [Pop'n TwinBee](../../../docs/snes/VERIFICATION.md#popn-twinbee-sample) checks compare two positions at the same field and check the score. The [latest sweep](SWEEP.md#reviewed-inputs) identifies the images and expected scenes for the next five. The five [XBAND checks](../../../consoles/snes/core/cartridge/xband/README.md#controller-detection) cover the US player menu and Japanese startup with a second controller connected, absent or unplugged during the tape. Three checks cover [adapter menu navigation](SWEEP.md#adapter-menus) and three more cover [FC-301 menus](../../../consoles/snes/core/cartridge/adapter/README.md#reproduce). Nine check [Front Fareast and Sane Ting firmware](../../../consoles/snes/core/cartridge/adapter/README.md#menu-checks). The [electronics test](../../../docs/snes/VERIFICATION.md#object-limits-and-electronics-test) uses the US service cartridge. Four more Baseball checks vary the swing or take the pitch, starting from the same one-player setup. The next six checks cover [offset per tile](../../../docs/snes/VERIFICATION.md#offset-per-tile) and the [Secret of Mana name entry](../../../docs/snes/VERIFICATION.md#wide-game-pictures). The last two check the [Dokidoki Seishun logo and input response](SWEEP.md#dokidoki-seishun).

```sh
set -e
catalog=build/catalog/omega-program
games="$HOME/Games/SNES"
bios="$games/BS-X BIOS.7z"
"$catalog" --check tests/snes/cartridge/gamars.sgc 324ce8e695743768 "$games/Gamars Puzzle.7z" 1100
"$catalog" --check tests/snes/cartridge/gamars.sgc d2b50bec3fcd543f "$games/Gamars Puzzle.7z" 1500
"$catalog" --check tests/snes/cartridge/kiwame3.sgc 58e0eb254a0b97cf "$games/Pro Mahjong Kiwame III.7z" 4780
"$catalog" --check tests/snes/bsx/town.sgc 089183e52d60057b "$games/BS-X BIOS.7z" 3120
"$catalog" --check tests/snes/bsx/launch.sgc 2c241ba766b4168c "$games/3ji no Wide Shou.7z" 4800 "$bios"
"$catalog" --check tests/snes/bsx/launch.sgc f1647c93141299fa "$games/Fenek - June Edition.7z" 4800 "$bios"
"$catalog" --check tests/snes/bsx/launch.sgc cb15cbcd39a72afe "$games/Kobo Kenshou Magazine.7z" 4800 "$bios"
"$catalog" --check tests/snes/bsx/launch.sgc 09c59d6a8d896bd0 "$games/NP Magazine 107.7z" 4800 "$bios"
"$catalog" --check tests/snes/bsx/launch.sgc 9011c275bf6b5e64 "$games/Tora no Maki.7z" 4800 "$bios"
"$catalog" --check tests/snes/bsx/launch.sgc c2870735debd3f3b "$games/Radical Dreamers.7z" 7900 "$bios"
"$catalog" --check tests/snes/bsx/baseball.sgc 65e59c871376d805 "$games/Kirby no Omochabako.7z" 7500 "$bios"
"$catalog" --check tests/snes/bsx/baseball-2p.sgc 5eb37893d68ee1da "$games/Kirby no Omochabako.7z" 6800 "$bios"
archive="$games/Pop'n Twinbee.7z"
member="Pop'n Twinbee (J) (Sample) [!].smc"
"$catalog" --check tests/snes/gsu/start.sgc a1b124dc67c1b326 "$archive" 1790 "" "$member"
"$catalog" --check tests/snes/catalog/twinbee-jp.sgc fe290b5d4a13b707 "$archive" 1790 "" "$member"
"$catalog" --check tests/snes/catalog/twinbee-jp.sgc 290e9ae9ef5b4063 "$archive" 3100 "" "$member"
"$catalog" --check tests/snes/catalog/fune.sgc dc4e9233f052df1f "$games/Fune Tarou.7z" 1600
"$catalog" --check tests/snes/catalog/metal.sgc 1073acb57b0223fd "$games/Super Full Metal.7z" 2090
"$catalog" --check tests/snes/catalog/dragon1.sgc 2acce01e39e0f5e2 "$games/Dragon Quest I & II.7z" 2450
"$catalog" --check tests/snes/catalog/dragon2.sgc 6259a0b18e386ee7 "$games/Dragon Quest I & II.7z" 2450
"$catalog" --check tests/snes/catalog/emblem.sgc acabc36b18e0741f "$games/Fire Emblem - Monshou no Nazo.7z" 2070
"$catalog" --check tests/snes/xband/start.sgc 7fdb5064cbec8082 "$games/X-Band Modem BIOS.7z" 840
"$catalog" --check tests/snes/xband/start.sgc 658b9264a2fa869a "$games/X-Band Modem BIOS.7z" 840 "" "X-Band Modem BIOS (J).smc"
"$catalog" --check tests/snes/xband/solo.sgc 227cacbcbee88394 "$games/X-Band Modem BIOS.7z" 1200 "" "X-Band Modem BIOS (J).smc"
"$catalog" --check tests/snes/xband/solo.sgc 1c22452d3afbc0a0 "$games/X-Band Modem BIOS.7z" 1430 "" "X-Band Modem BIOS (J).smc"
"$catalog" --check tests/snes/xband/unplug.sgc 36ccf8d79296fb5b "$games/X-Band Modem BIOS.7z" 1450 "" "X-Band Modem BIOS (J).smc"
"$catalog" --check tests/snes/cartridge/adapter.sgc 7d3709e7f6e4f997 "$games/Pro Action Replay BIOS.7z" 575 "" "Pro Action Replay BIOS.smc"
"$catalog" --check tests/snes/cartridge/adapter.sgc 218a2d081885614c "$games/Pro Action Replay BIOS.7z" 575
"$catalog" --check tests/snes/cartridge/adapter.sgc 28395054cb2af4b6 "$games/X-Terminator 2 Sauke.7z" 575
"$catalog" --check tests/snes/cartridge/fc6.sgc 2a45f3d33e49d10a "$games/Gamars Super Disk FC-301 Copier BIOS.7z" 1350
"$catalog" --check tests/snes/cartridge/fc7.sgc 9d3f56ac751f821d "$games/Gamars Super Disk FC-301 Copier BIOS.7z" 590 "" "Gamars Super Disk FC-301 Copier BIOS V7.13 [!].smc"
"$catalog" --check tests/snes/cartridge/fc7.sgc 9d3f56ac751f821d "$games/Gamars Super Disk FC-301 Copier BIOS.7z" 590 "" "Gamars Super Disk FC-301 Copier BIOS V7.16 [!].smc"
"$catalog" --check tests/snes/cartridge/adapter.sgc eb769959d7371aa5 "$games/Super Magicom BIOS.7z" 575
"$catalog" --check tests/snes/cartridge/adapter.sgc 80249539321cc36d "$games/Supercom Pro 2 BIOS.7z" 575
"$catalog" --check tests/snes/cartridge/adapter.sgc 8026b5c8f32c8933 "$games/UFO Super Drive PRO 3 BIOS.7z" 575
"$catalog" --check tests/snes/cartridge/sdi.sgc 5b6492fd09796dc5 "$games/Super Disk Interceptor Copier BIOS.7z" 400
"$catalog" --check tests/snes/cartridge/wild.sgc 97565880f338ccff "$games/Super Wild Card BIOS.7z" 575 "" "Super Wild Card V2.8CC 06-08-94 BIOS [!].smc"
"$catalog" --check tests/snes/cartridge/dx.sgc 971a9ab8ce084be5 "$games/Super Wild Card BIOS.7z" 1080
"$catalog" --check tests/snes/cartridge/dx.sgc af058fd1091b543a "$games/Super Wild Card BIOS.7z" 1080 "" "Super Wild Card DX V11-03-1994 BIOS.smc"
"$catalog" --check tests/snes/cartridge/dx.sgc af058fd1091b543a "$games/Super Wild Card BIOS.7z" 1080 "" "Super Wild Card DX V1.122_11-14-94 BIOS.smc"
"$catalog" --check tests/snes/cartridge/dx.sgc 8447a4c7384cfa91 "$games/Super Wild Card BIOS.7z" 1080 "" "Super Wild Card DX V01-04-1996 BIOS.smc"
"$catalog" --check tests/snes/raster/electronics.sgc cc4be59d85ea51bf "$games/SNES Test Program.7z" 630
"$catalog" --check tests/snes/bsx/baseball-out.sgc 43f64e6fc5c78cef "$games/Kirby no Omochabako.7z" 7500 "$bios"
"$catalog" --check tests/snes/bsx/baseball-take.sgc f77257a2cc1552be "$games/Kirby no Omochabako.7z" 7500 "$bios"
"$catalog" --check tests/snes/bsx/baseball-single.sgc 695f134ad14bc772 "$games/Kirby no Omochabako.7z" 7500 "$bios"
"$catalog" --check tests/snes/bsx/baseball-double.sgc 4d50d8becad4bef9 "$games/Kirby no Omochabako.7z" 7500 "$bios"
"$catalog" --check tests/snes/gsu/start.sgc 21365fb79e4038c7 "$games/Battletoads in Battlemaniacs.7z" 620
"$catalog" --check tests/snes/raster/tutorial.sgc b8b88321a5e79342 "$games/Tetris Attack.7z" 2500
"$catalog" --check tests/snes/raster/tutorial.sgc bacc99adf3895d7c "$games/Tetris Attack.7z" 3500
"$catalog" --check tests/snes/raster/mana.sgc 73c2db5737371215 "$games/Secret of Mana.7z" 1800
"$catalog" --check tests/snes/raster/mana.sgc 92f612fdc6c19e39 "$games/Secret of Mana.7z" 1860
"$catalog" --check tests/snes/raster/mana.sgc 87583193e42dfa7e "$games/Secret of Mana.7z" 2220
"$catalog" --check tests/snes/start.sgc 5de4dcbaa32c369c "$games/Daibakushou Jinsei Gekijou - Dokidoki Seishun.7z" 160
"$catalog" --check tests/snes/start.sgc 95d64a83c4278548 "$games/Daibakushou Jinsei Gekijou - Dokidoki Seishun.7z" 1950
```
