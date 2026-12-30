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
| `spyro2_title_and_start.ntas` | *Spyro 2: Ripto's Rage!* (NTSC-U, S3) | Full 3D Autumn Plains title (`512x240`) + Start/Cross entry |
| `spyro3_antipiracy_title.ntas` | *Spyro: Year of the Dragon* (NTSC-U, S3) | Anti-modchip CD-ROM timing check + 3D Sunrise Spring title |
| `phantom_menace_spu_irq9.ntas` | *Star Wars: Episode I - The Phantom Menace* (NTSC-U, S3) | SPU IRQ9 rising-edge latching + 320x480i MDEC/XA FMV navigation |
| `spirit_master_paced_dma2.ntas` | *Spirit Master (Prototype)* (NTSC-J, S3) | Paced DMA2 `DrawSyncCallback` + Timer 1 HBlank + 512x240 3D fighter |
| `silent_hill_3d_fog.ntas` | *Silent Hill* (NTSC-U, v1.1) | 3D snowy street + fog/dithering + hardware mask-bit + SPU reverb |
| `chrono_cross_fort_dragonia.ntas` | *Chrono Cross* (NTSC-U, Disc 1) | Opening FMV -> Name Entry -> Fort Dragonia live 3D elevator gameplay |
| `wipeout3_se_cdda_race.ntas` | *WipEout 3: Special Edition* (PAL, 14 tracks) | 512x240 live 3D racing + Redbook CD-DA multi-track streaming |
| `mgs_codec_and_swap.ntas` | *Metal Gear Solid* (PAL, Disc 1) | Circle-confirm menu navigation -> 140.85 Codec (`GP1(06h)` 320x240 crop) |
| `sotn_castle_xa.ntas` | *Castlevania: Symphony of the Night* (PAL) | 2D blending + continuous XA-ADPCM audio inside Dracula's Castle |
| `nostalgiabios_universal_boot.ntas` | Clean-room *NostalgiaBIOS 3.0* shell | Universal region-adaptive boot, Memory Card / CD-DA shell navigation & lid open/close cycle |
| `gt2_arcade_3d_race.ntas` | *Gran Turismo 2* (NTSC-U, Disc 1) | 480i Arcade Mode 3D race entry + GTE + SPU pitch-modulation input sequence |
| `vagrant_story_3d_gouraud.ntas` | *Vagrant Story* (NTSC-U) | Deep 3D Gouraud shading & dithering New Game + movement sequence |
| `parappa_xa_rhythm.ntas` | *PaRappa the Rapper* (NTSC-U) | XA-ADPCM + VSync rhythm stage entry & timed button sequence |
| `r4_ridge_racer_type4_3d.ntas` | *R4: Ridge Racer Type 4* (NTSC-U, R1 Disc 1) | 3D Grand Prix race entry, steering & throttle sequence over NostalgiaBIOS 3.0 |
| `rtype_delta_3d_shmup.ntas` | *R-Type Delta* (NTSC-U, R1) | 3D shmup Stage 1 entry, Force fire & movement sequence |
| `rayman_cdda_autopause_2d.ntas` | *Rayman* (NTSC-U, R1, 32-track CD-DA) | Multi-track CD-DA AutoPause (`INT4`) progression into main menu & 2D start |
