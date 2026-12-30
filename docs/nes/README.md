# GameCom

See the [NES app map](../../apps/nes/README.md) for Studio and the shared host.

For the [multi-console grid](../../apps/nes/fleet/README.md#desktop-grid), native [fleet runner](../../apps/nes/fleet/README.md) and [measured limits](../../apps/nes/fleet/PERFORMANCE.md), use the separate fleet builds. These builds share the NES core with the original Studio and TAS tools.

GameCom is a native Omega NES emulator and TAS workspace for Apple Silicon. The desktop and CLI call the same CPU, PPU, APU, cartridge bus and controller implementations. Supply your own iNES or supported NES 2.0 cartridges.

## Play

Open GameCom.app or [GameCom.command](../../apps/nes/GameCom.command), or run `./apps/nes/gamecom`. Select a game and press Return, double-click it, or drop a cartridge into the window. Use Cmd+F to search, Space to pause, comma to rewind one frame and period to advance. F11 expands the game. Escape leaves fullscreen.

The library starts at `~/Games/NES`. Paste a path in Settings or drop a folder into the workspace and apply the change. Retail hides common alternates, hacks, prototypes and unlicensed folders using filenames. It cannot authenticate a dump. All includes the entire collection. Preferences, recent paths and favorites use `~/.gamecom/studio.json`. First launch reads the previous settings file if present. Battery RAM uses `~/.gamecom/saves` and the SHA-256 of the original image.

Before boot, the [inspector](../../apps/nes/studio/views/inspector.omg) checks the selected file with the same board rules as the loader. It shows where the board information came from, the effective region and controller selection, and any load error. Program and graphics CRC32 values cover the separate PRG and CHR regions, excluding the trainer and any identified PlayChoice instruction ROM. If the CPU jams, the status message reports the address of the locking instruction and the program checksum. Supported means the loader accepts the cartridge. Gameplay and accuracy checks are tracked separately in [verification](VERIFICATION.md).

| Action | Player 1 | Player 2 |
| --- | --- | --- |
| Directions | Arrows | W A S D |
| A / B | X / Z | K / J |
| Select | Shift | U |
| Start | Return | I |

SDL gamepads also drive both ports. Choose Zapper on port 2 to aim with the mouse. Auto uses board metadata where available. The sensor model samples the passing beam and approximates light decay.

For four-player NES games choose Four Score in Settings or use Auto with board metadata. SDL controllers attach in connection order. Players 3 and 4 use gamepads. The adapter shifts players 1 and 3 on the first port, players 2 and 4 on the second, then a separate [identification byte](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Core/FourScore.h) per port.

For Power Pad games, select side A or B in Settings, or use Auto with board metadata. The inspector flags [known media issues](VERIFICATION.md#power-pad-and-kiosk-media) without blocking launch. Use 1234, QWER and ASDF as the three rows of switches. Side A reverses each row. The port sends the switch state on two independent serial lines. [Power Pad wiring reference](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Core/PowerPad.h)

## Build

Use an arm64 macOS Omega SDK (tested with 0.1.0 dc282c62) in `build/sdk` or on PATH, and SDL2 at `/opt/homebrew/lib/libSDL2.dylib`. The Makefile extracts pinned Omega packages from local Git histories. Place [Silicon](https://github.com/CathedralOS/Silicon), [Gui](https://github.com/CathedralOS/Gui), [Scribe](https://github.com/CathedralOS/Scribe) and [Vector](https://github.com/CathedralOS/Vector) beside this checkout or set `GUI`, `SCRIBE` and `ILLUMINATION` to their locations. No checkout changes branches.

```sh
make -f apps/nes/Makefile desktop
./apps/nes/gamecom
make -f apps/nes/Makefile app
make -f apps/nes/Makefile test
```

`make -f apps/nes/Makefile app` installs a Finder launcher in `~/Applications` that follows the checkout. Run it again if the checkout moves. Plain `make -f apps/nes/Makefile` builds just the low-level [binary protocol engine](../../apps/nes/headless/main.omg) with Silicon.

The workspace uses NES 2.0 timing when specified. Otherwise it selects PAL for European and Australian titles using path hints. Override it in Settings. The CLI defaults to NTSC. To correct older iNES header information in memory, place [MesenDB.txt](https://github.com/libretro/Mesen/blob/db07fcfce64cb09e95b4c61bff39d94c457eeddb/Libretro/MesenDB.txt) in `~/.gamecom` or `build`. The [board reader](../../apps/nes/host/cartridge/wiring.omg) checks PRG and CHR sizes and selects the mapper, mirroring, battery and known RAM layouts. If an otherwise unsupported legacy home image declares a non-power-of-two CHR size, the loader checks the next smaller chip size against the [board database](../../apps/nes/host/cartridge/board_db.omg). Studio labels a verified shorter payload `PREFIX + DB`. The [legacy dump reader](../../apps/nes/host/cartridge/legacy_dump.omg) also recognizes two older US alternates. `LANES + DB` identifies duplicated even and odd byte streams that rejoin into a known program. `PRG + DB` identifies a known program with a different graphics checksum. Studio warns about the graphics difference and preserves the bytes. Unknown payloads keep their headers. Explicit zero work RAM, zero save RAM and no battery on a matched conventional board leave the CPU data bus undriven at $6000–$7FFF. Unspecified sizes, trainers and legacy battery flags retain the fallback storage. A changed RAM layout changes the TAS identity, so a GCM made with the old fallback may require the earlier build and its board database. UxROM, CNROM and AxROM writes account for ROM bus conflicts when the board record specifies them.

[Header decoding](../../consoles/nes/core/cartridge/ines.omg) supports standard NES 2.0 consoles, the implemented boards, up to 2 MiB combined PRG and CHR, and supported RAM layouts. NES 2.0 metadata takes precedence over the legacy database. Studio recognizes Four Score, Power Pad and Zapper device hints. SOROM supports one volatile and one battery-backed 8 KiB chip. Other mixed PRG RAM layouts, Dendy timing, CHR NVRAM and unimplemented submappers are rejected.

[MMC2 and MMC4](../../consoles/nes/core/cartridge/mappers/mmc/mmc2.omg) support pattern-triggered CHR switching on PxROM and FxROM boards. See [the replay tests](VERIFICATION.md#mmc2-and-mmc4-pattern-latches) for Punch-Out!! and Fire Emblem Gaiden.

[NES-EVENT](../../consoles/nes/core/cartridge/mappers/mmc/nes_event.omg) covers mapper 105. Press **I** (controller two Start) to begin Nintendo World Championships 1990, then play with controller one. Cmd+1 through Cmd+4 toggle the cartridge timer switches. See [competition timer checks and gameplay tape](VERIFICATION.md#nes-event).

[Bandai FCG](../../consoles/nes/core/cartridge/mappers/bandai/bandai.omg) supports mappers 16 and 159. Saves are raw [serial EEPROM](../../consoles/nes/core/cartridge/mappers/bandai/eeprom.omg) bytes in chip address order. Use the database to resolve older headers. The EEPROM type affects movie identity and save size. See [the 1,800-frame replay](VERIFICATION.md#bandai-fcg).

[Front Fareast Magic Card](../../consoles/nes/core/cartridge/mappers/ffe/magic_card.omg) supports play mode for mappers 6 and 17. The database distinguishes latch wiring and trainer locations on older conversions. A supplied trainer runs on the emulated CPU after a [short startup program](../../consoles/nes/core/cartridge/mappers/ffe/magic_boot.omg) in scratch RAM. Some legacy mapper 17 images still jam. See [startup and memory limits](VERIFICATION.md#front-fareast-magic-card).

[Namco 129 and 163](../../consoles/nes/core/cartridge/mappers/namco/namco163.omg) use mapper 19. [Wavetable audio](../../consoles/nes/core/audio/namco_audio.omg) shares the 128-byte chip RAM with the CPU. A battery save contains that RAM after any external 8 KiB. See [register and replay checks](VERIFICATION.md#namco-129-and-163).

[Namcot 175 and 340](../../consoles/nes/core/cartridge/mappers/namco/namco210.omg) use mapper 210. The board database can distinguish these from legacy mapper 19 headers. See [banking, replay and gate checks](VERIFICATION.md#namcot-175-and-340).

[VRC2 and VRC4](../../consoles/nes/core/cartridge/mappers/vrc/vrc4.omg) cover mappers 21, 22, 23 and 25. Use NES 2.0 submappers or board metadata where possible. Legacy headers can leave the CPU address pins ambiguous. See [VRC verification](VERIFICATION.md#konami-vrc2-and-vrc4).

[Sunsoft](../../consoles/nes/core/cartridge/mappers/sunsoft/sunsoft.omg) decodes the FME-7 ROM and RAM window. Mapper 69 supports the [5B sound generator](../../consoles/nes/core/audio/sunsoft_audio.omg). A board record identifying FME-7 or 5A disconnects the sound ports. See [wiring and checkpoint checks](VERIFICATION.md#sunsoft-fme-7).

[VRC6](../../consoles/nes/core/cartridge/mappers/vrc/vrc6.omg) covers mappers 24 and 26. It drives pattern and nametable banking, RAM access, the shared Konami IRQ counter and [three expansion audio channels](../../consoles/nes/core/audio/vrc6_audio.omg). See [gameplay replay and register checks](VERIFICATION.md#konami-vrc6).

### Vs. UniSystem

Press **5** or **6** to insert a coin and **9** for service. Press **Enter** to start. **Cmd + 1** through **Cmd + 8** toggle individual DIP switches. The inspector shows the switch byte in hex. Switches start off and are recorded on each frame. Use the mouse on light gun cabinets. For batch commands on legacy images, pass `--boards build/MesenDB.txt`.

The [cabinet](../../consoles/nes/core/vs.omg) uses the NES 2.0 console, PPU and panel fields or a matching VsSystem database record. Single-board NTSC configurations include mapper 99 (32 KiB PRG), NROM, MMC1, UxROM, mapper 206, [Sunsoft-3](../../consoles/nes/core/cartridge/mappers/sunsoft/sunsoft3.omg) and [VRC1](../../consoles/nes/core/cartridge/mappers/vrc/vrc1.omg) (75/151). The [RGB PPU](https://www.nesdev.org/wiki/PPU_palettes) drives a separate monitor palette. Captures and the debugger use the same lookup. Light detection is approximate. DualSystem, additional protection hardware, coin counters and the watchdog are not modeled. Legacy files that omit the arcade flag and have no database match can still be mistaken for NES games.

### PlayChoice-10 game boards

Studio boots the game CPU directly with the [RGB PPU](../../consoles/nes/core/video/rgb_ppu.omg) and NES controllers. The inspector labels these boards **PLAYCHOICE / RGB**. The Z80 supervisor, instruction display, credit timer and cartridge selector are outside this mode. The [media reader](../../apps/nes/host/cartridge/playchoice.omg) keeps the separate instruction ROM off the graphics bus. It uses paired game and instruction chip checksums for legacy files with missing console flags or an extra CHR bank in the header. The source file stays unchanged.

## Inspect

Use F6 or Debugger to pause. Instruction, Undo, Reset preview, Run to PC and Run to line act on a separate copy of the board through the next frame boundary. The preview shows the mnemonic and three bytes starting at the program counter. Inspect pattern tables, palette RAM, OAM, physical nametables and the recent CPU trace. Move over a tile to see its address and raw pixel. Scroll over the CPU RAM panel or nametable pane to page through memory.

On the **Sprites** tab, click any of the 64 entries to see its CHR address, position, priority, flips and palette. Dim entries start below the picture. Click a byte in primary OAM to jump to its sprite. The four bytes stay highlighted when you return to OAM. The inspector shows the current mapping. A later bank switch can change the graphics fetched during the frame.

## Record and replay

Open the TAS timeline and choose New TAS to start from blank RAM. **Save tape** (Cmd+S) lets you choose **Through current frame** or **Entire tape**. In the middle of a recording, the first option is selected by default. At frame zero the entire tape is selected. Saving either range keeps your current position. Drop a tape on the matching cartridge or use Load tape. Take control to branch. Edit input accepts a single GCM row beginning with 1 and preserves later inputs. Pin saves the current input prefix. Restore replays it from power-on. Live session saves stay separate from movie playback.

The **Input grid** on the TAS tab shows 18 frames at a time. Amber ticks mark lag frames where the game never read a controller port. The Lag counter includes all such frames through the current position. Seeking preserves known markers ahead of the cursor. Editing an input clears later markers until those frames run again. Click a frame number to pause and seek, or scroll over the grid to step. Select P1–P4 and click a button while paused to toggle its frame-start state. Drag vertically in the same column to hold or clear it through the release frame. The first cell sets the new value for the whole range. Release to replay once or press Escape to cancel. Cmd+Z and Cmd+Y undo and redo up to 64 grid edits. A new tape, a branch change or an edit outside the grid starts a new history. Lowercase `s` means Select and uppercase `S` means Start. A green mark flags a reset, power cycle or subframe change. The grid keeps these events and the rest of the tape intact. Toggle **Input grid** to see the inspector again.

Press F9 to reset or F10 to power cycle. The TAS panel also has buttons for both. Each action records one frame and stays paused if you were stepping. During tape playback use Take control first. Reset preserves RAM and reads the reset vector. Power restores the original cartridge setup and keeps the current battery RAM in memory.

A KIL opcode locks the CPU. Live play pauses on entry. Resume to watch the PPU continue or use F9 to reset. A movie can play and seek across a lock and recover at a recorded reset. Batch runs ending in a lock report failure.

```sh
./apps/nes/gamecom game.nes --battery
./apps/nes/gamecom game.nes --record run.gcm
./apps/nes/gamecom game.nes --replay run.gcm --record branch.gcm
./apps/nes/gamecom game.nes --replay run.gcm --capture last.ppm
./apps/nes/gamecom game.nes --frames 600 --region pal
./apps/nes/gamecom game.nes --boards build/MesenDB.txt --frames 720
```

Use `--expect` with the printed SHA-256 to check a run. The [digest](../../apps/nes/host/replay.omg) covers registers, cycles, polling, both raw video planes, PCM and final RAM. `--seed` and `--save` specify explicit initial and final SRAM files. `--battery` is for live play only.

[FM2](../../apps/nes/host/movies/fm2.omg) supports [FCEUX version 3](https://fceux.com/web/help/fm2.html) text and binary input from power-on with standard pads, empty controller ports, Four Score or a second-port Zapper. It requires a matching region and PRG+CHR checksum. It preserves reset and power commands throughout a tape. Save states, combined commands and unsupported peripherals are rejected. Export is text. The [Zapper reader](../../apps/nes/host/movies/fm2_zapper.omg) uses aim, offscreen status and the recorded trigger pulse. GameCom measures light from the emulated beam and exports zero for FCEUX’s internal sensor timestamp. Verify sync for light-sensitive movies when moving between emulators. [GCM](../../apps/nes/host/movies/gcm.omg) supports frame runs, cycle offsets, and optional Zapper input. Its identity includes the original image, any wiring changes, region and seed. Keep the header from a recording.

```text
60 ........ ........
2 ...S.... ........
1 A......R ........ gun:128:100:1 100:........:........ 350:A.......:A.......
```

Each row starts with a repeat count and two masks in `ABsSUDLR` order. A dot releases a button. Lowercase s is Select. Uppercase S is Start. The optional gun field gives X, Y and trigger. Y=255 aims offscreen. A Power Pad movie uses GCM 4 with a decimal 12-bit field such as `mat:33` for switches 1 and 6 in place of the gun field. Four Score uses GCM 5 and adds `four:A......R:.B....L.` for players 3 and 4. GCM 6 uses `none` instead of a button mask for an unplugged pad. The movie retains this distinction through FM2 import and export.

GCM 9 records the four timer switches on NES-EVENT. An optional decimal field after the masks and any frame command gives the switch positions. For example, `4 ........ ...S.... dip:4` holds player two Start for four frames with only the third switch closed. Omitting the field leaves all four open. FM2 export refuses recordings containing closed switches.

GCM 8 is reserved for Vs. cabinets. After the two masks and optional command, every row contains `vs:N`. The decimal value packs coin 1, coin 2 and service in the lowest three bits and the switch byte above them. `4 ........ ........ vs:1` holds the first coin contact for four frames. Gun cabinets require `gun:X:Y:F` immediately after the contacts. The editor uses the same syntax. FM2 import and export are disabled on these boards.

GCM 7 places an optional `reset` or `power` after the two masks, before any device or cycle changes. For example, `1 A....... none reset` asserts A on the reset frame with port 2 empty. A run repeats the command on every frame in the run. A command on the very first frame starts from the cold machine and is retained on export.

Each subsequent field gives a positive CPU cycle offset and the new masks for players 1 and 2. Offsets increase within a frame. The current limits are 64 changes per frame, 65,536 event lists, ten million frames and under 32 MiB of serialized input.

## Source map

- [Studio entry](../../apps/nes/studio/main.omg) selects the desktop, SDL checks or [CLI](../../apps/nes/studio/command.omg). [Desktop](../../apps/nes/studio/desktop.omg) owns the clock and presentation. [SDL](../../apps/nes/sdl/sdl.omg) contains platform bindings.
- [Session](../../apps/nes/host/session.omg) loads cartridges and RAM. [Tape](../../apps/nes/host/movies/tape.omg) owns inputs, edits and branching. [Timeline](../../consoles/nes/lab/timeline.omg) stores CPU and board checkpoints. Seeking regenerates the target scanout.
- The [core guide](../../consoles/nes/core/README.md) maps the [console](../../consoles/nes/core/console.omg) to [video](../../consoles/nes/core/video/ppu.omg), [audio](../../consoles/nes/core/audio/apu.omg) and [cartridge](../../consoles/nes/core/cartridge/cartridge.omg) entry points and describes checkpoint ownership.
- [Physical](../../tests/nes/physical/README.md) connects an NTSC front loader to Fabrica contacts, an RCA line and an independent receiver. It can stream images or export sampled video voltages.
- [Tests](../../tests/nes/main.omg) drives local synthetic probes, diagnostic cartridges and library scans. [Paired input checks](VERIFICATION.md#visible-input-response) compare active and idle consoles and export Studio tapes for inspection. [Oracle](../../tests/nes/oracle/main.omg) compares every raw pixel with Mesen. The optional [transistor test](../../tests/nes/transistors/main.omg) checks sprite memory through the PPU pins. See [verification and known differences](VERIFICATION.md) for results and limitations.
