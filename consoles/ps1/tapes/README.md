# PlayStation 1 Deterministic `.ntas` (`NTAS0002`) TAS Tapes

Unified Nostalgia `NTAS0002` binary physical-event & controller input movies (`runtime/timeline/ntas.omg` + `consoles/ps1/state/ntas_bridge.omg`) verified bit-exact over bundled MIT-licensed `bios/openbios.bin`:

| Tape | Target Disc / Scenario | Verified Outcome |
| --- | --- | --- |
| `crash1_start_game.ntas` | *Crash Bandicoot* (NTSC-U) | Skips intro -> loads **N. Sanity Beach** live 3D gameplay (512x240) |
| `tekken3_arcade_menu.ntas` | *Tekken 3* (NTSC-U, 3-track `.cue`) | Skips FMV -> selects Arcade Xiaoyu -> **Stage 1 Xiaoyu vs Nina** live 3D fight (368x480i + CD-DA) |
| `tekken3_480i_audio.ntas` | *Tekken 3* (NTSC-U, 480i + CD-DA) | Extended 480i interlaced gameplay + Redbook CD-DA verification |
| `ctr_boot_and_start.ntas` | *Crash Team Racing* (NTSC-U) | Full boot-to-race interactive controller input sequence |
| `ctr_main_menu.ntas` | *Crash Team Racing* (NTSC-U) | Skips logos -> interactive **3D CTR Main Menu** (512x216) |
| `harvest_moon_new_game.ntas` | *Harvest Moon: Back to Nature* (NTSC-U) | Snaps title & enters **New Game** transition |
| `yugioh_start_new_game.ntas` | *Yu-Gi-Oh! Forbidden Memories* (NTSC-U) | Skips MDEC FMV -> Main Menu -> **Input your NAME!** New Game screen |
| `bloody_roar2_480i_lid.ntas` | *Bloody Roar II* (NTSC-U, 480i) | 480i interlaced boot + physical lid-open / lid-close interrupt recovery |
| `digimon_world3_fmv_mc_yank.ntas` | *Digimon World 3* (NTSC-U, FMV) | MDEC FMV playback + live Memory Card 1 hot-unplug event |
| `multidisc_lid_swap.ntas` | Multi-disc titles | Live mid-session lid-open -> disc swap -> lid-close without console reset |
| `pal_50hz_lid_cycle.ntas` | PAL 50 Hz titles (`--region pal`) | 50 Hz / 314-line video timing + physical lid-open / close cycle |
| `pepsiman_jp_swap_trick.ntas` | *Pepsiman* (NTSC-J) | Japanese region boot + physical lid-sensor jam swap-trick sequence |
| `physical_swap_and_yank.ntas` | Any disc / built-in demo | Physical swap-trick lid jam, lid open/close, and Memory Card 1 hot-unplug |
| `bios_memcard_manager.ntas` | BIOS shell | Navigates SCPH BIOS Memory Card Manager |
