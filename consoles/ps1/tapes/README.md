# Yaroze Deterministic `.ytas` TAS Tapes

Binary `.ytas` v1 physical-event & controller input movies (`lab/movie_codec.omg`) verified bit-exact over bundled MIT-licensed `bios/openbios.bin`:

| Tape | Target Disc / Scenario | Verified Outcome |
| --- | --- | --- |
| `crash1_start_game.ytas` | *Crash Bandicoot* (NTSC-U) | Skips intro -> loads **N. Sanity Beach** live 3D gameplay (512x240) |
| `tekken3_arcade_menu.ytas` | *Tekken 3* (NTSC-U, 3-track `.cue`) | Skips FMV -> selects Arcade Xiaoyu -> **Stage 1 Xiaoyu vs Nina** live 3D fight (368x480i + CD-DA) |
| `ctr_main_menu.ytas` | *Crash Team Racing* (NTSC-U) | Skips logos -> interactive **3D CTR Main Menu** (512x216) |
| `harvest_moon_new_game.ytas` | *Harvest Moon: Back to Nature* (NTSC-U) | Snaps title & enters **New Game** transition (bit-exact `0x1450F60D8EA6D996` @ 2300f) |
| `yugioh_start_new_game.ytas` | *Yu-Gi-Oh! Forbidden Memories* (NTSC-U) | Skips MDEC FMV -> Main Menu -> **Input your NAME!** New Game screen |
| `bloody_roar2_480i_lid.ytas` | *Bloody Roar II* (NTSC-U, 480i) | 480i interlaced boot + physical lid-open / lid-close interrupt recovery |
| `digimon_world3_fmv_mc_yank.ytas` | *Digimon World 3* (NTSC-U, FMV) | MDEC FMV playback + live Memory Card 1 hot-unplug event |
| `pal_50hz_lid_cycle.ytas` | PAL 50 Hz titles (`--region pal`) | 50 Hz / 314-line video timing + physical lid-open / close cycle |
| `pepsiman_jp_swap_trick.ytas` | *Pepsiman* (NTSC-J) | Japanese region boot + physical lid-sensor jam swap-trick sequence |
| `physical_swap_and_yank.ytas` | Any disc / built-in demo | Physical swap-trick lid jam, lid open/close, and Memory Card 1 hot-unplug |

Replay any tape with:
```sh
./build/headless/yaroze_headless --disc "<path/to/game.cue>" --tas-in tas/<tape>.ytas --frames 2450 --dump-ppm out.ppm
```
