# SuperGameCom

An experimental SNES emulator written in Omega. Play local cartridges in a native window with stereo sound or check a power-on input tape field by field. Use `--save` to persist cartridge RAM. The F5 checkpoint lasts for the session.

The [catalog checks](../../tests/snes/catalog/README.md) replay tapes against reviewed pictures. They include a solved puzzle, a mahjong quiz across a power cycle, seven BS-X pack launches and the first stage of a Japanese prototype.

## Play

Run from this checkout with the matching [Silicon](https://github.com/CathedralOS/Silicon) tree next to it. The W65C816, SPC700, GSU, ARM, [HG51B](https://github.com/CathedralOS/Silicon/tree/dba6dcd/processors/hg51b) and [µPD96050](https://github.com/CathedralOS/Silicon/tree/8220ee0/processors/upd96050) processor packages must be present in that tree. Put the Omega 0.1.0 SDK on PATH. The fleet was tested with dc282c62 on Windows x86-64. The Apple Silicon player links Homebrew SDL2 at `/opt/homebrew/lib/libSDL2.dylib` (`brew install sdl2`). The [multi-console grid](../../apps/snes/fleet/README.md#desktop-grid) uses SDL2.dll on Windows and libSDL2-2.0.so.0 on Linux. Headless builds have no SDL dependency.

```sh
omega --version
omega --check build.omg
omega build --offline --build-dir build/player apps/snes/desktop/build.omg
build/player/omega-program "$HOME/Games/SNES/Super Mario World.7z"
```

Use `--direct` before `--record` or `--replay` for direct framebuffer output. The default NTSC path still simulates the physical RGB cable. PAL always uses direct output.

The [fleet runner](../../apps/snes/fleet/README.md) runs concurrent boards with shared ROMs and per-console display selection.

Supply a raw SFC or SMC path, pipe the image to standard input, or open a ZIP or 7z archive. ZIP support is built in. Choose a member by its exact name when there are multiple cartridge images. The ZIP loader supports single-disk ZIP32 files smaller than 16 MiB with stored or deflated members. 7z access requires `/opt/homebrew/bin/7zz`. The loader prints its selected member on stderr. It prefers an unmodified retail release over a sample, beta, prototype or demo even when the prerelease has a `[!]` tag. Filename tags guide selection and do not verify the dump. To choose a revision, pass the member name as the next argument.

In a mixed archive, opening the game prefers a standalone cartridge. Using the same archive with `--pack` prefers a filename starting with `BS `. Explicit member names override both preferences. For example, [these two tapes](../../tests/snes/catalog/SWEEP.md#reviewed-inputs) select different games from the Japanese Dragon Quest I & II cartridge.

```sh
build/player/omega-program --replay tests/snes/start.sgc "$HOME/Games/SNES/Super Mario World.7z" 'Super Mario World (U) [!].smc'
build/player/omega-program --replay tests/snes/catalog/dragon1.sgc "$HOME/Games/SNES/Dragon Quest I & II.7z"
build/player/omega-program --replay tests/snes/catalog/dragon2.sgc "$HOME/Games/SNES/Dragon Quest I & II.7z"
```

The [multicart tape](../../tests/snes/multicart/switch.sgc) selects Super Mario World, enters Yoshi’s Island 1, cycles power and launches Puzzle Bobble. Use [the selection table](../../tests/snes/multicart/README.md) to find which menu positions the local images contain. The player exits with status 3 if a selection goes outside the file.

```sh
build/player/omega-program --replay tests/snes/multicart/switch.sgc "$HOME/Games/SNES/Super 6-in-1.7z"
```

For the standalone US release of Super Mario World, use [tests/snes/island.sgc](../../tests/snes/island.sgc). It selects a file, enters Yoshi’s Island 1 and jumps over the first enemy. Press T to continue playing.

The [Secret of Mana tape](../../tests/snes/raster/mana.sgc) enters the letter B in the high-resolution name screen and starts the introductory story.

```sh
build/player/omega-program --replay tests/snes/raster/mana.sgc "$HOME/Games/SNES/Secret of Mana.7z"
```

The [Pop'n TwinBee sample tape](../../tests/snes/catalog/twinbee-jp.sgc) starts a single-player game and scores 3,100 points. Choose the Japanese sample explicitly. The [loader](../../apps/snes/host/interleave.omg) recognizes the [interleaved dump](VERIFICATION.md#popn-twinbee-sample) and restores its bank order in memory.

```sh
build/player/omega-program --replay tests/snes/catalog/twinbee-jp.sgc "$HOME/Games/SNES/Pop'n Twinbee.7z" "Pop'n Twinbee (J) (Sample) [!].smc"
```

The [Super FX flight tape](../../tests/snes/gsu/flight.sgc) takes the US V1.0 revision of Star Fox through the route map into Corneria. Hold Tab to fast-forward the intro, then press T to fly.

```sh
build/player/omega-program --replay tests/snes/gsu/flight.sgc "$HOME/Games/SNES/Star Fox.7z" 'Star Fox (U) (V1.0) [!].smc'
```

The [Super Mario Kart tape](../../tests/snes/dsp1/race.sgc) starts a 50cc Mushroom Cup race as Mario. Press T to take over and steer into the first turn. The [grid tape](../../tests/snes/dsp1/grid.sgc) follows the same menu inputs and leaves the kart parked.

```sh
build/player/omega-program --replay tests/snes/dsp1/race.sgc "$HOME/Games/SNES/Super Mario Kart.7z" 'Super Mario Kart (U) [!].smc'
```

The [Suzuka 8 Hours tape](../../tests/snes/dsp1/suzuka.sgc) selects the 250cc bike and accelerates on A-Course. The [control](../../tests/snes/dsp1/bike.sgc) stops sending input before the start signal.

```sh
build/player/omega-program --replay tests/snes/dsp1/suzuka.sgc "$HOME/Games/SNES/Suzuka 8 Hours.7z" 'Suzuka 8 Hours (U).smc'
```

The [Dungeon Master route](../../tests/snes/dsp2/route.sgc) enters the dungeon and walks to a ring on the wall. Press T to take over. Hold the SNES X button and use the D-pad to walk or L and R to turn. The [shorter US tape](../../tests/snes/dsp2/entrance.sgc) stops at the entrance. See [the four tested revisions](VERIFICATION.md#dungeon-master).

```sh
build/player/omega-program --replay tests/snes/dsp2/route.sgc "$HOME/Games/SNES/Dungeon Master.7z" 'Dungeon Master (U).smc'
```

The [SD Gundam GX tape](../../tests/snes/dsp3/move.sgc) starts a match against the computer and moves a unit. To choose its destination yourself, replay [range.sgc](../../tests/snes/dsp3/range.sgc) and press T when the movement range appears. The [intro tape](../../tests/snes/dsp3/intro.sgc) sets both sides to COM for the [cartridge comparison](VERIFICATION.md#reproducing-the-gx-recording-in-game). Some DSP-3 movement costs still differ from the log.

```sh
build/player/omega-program --replay tests/snes/dsp3/move.sgc "$HOME/Games/SNES/SD Gundam GX.7z" 'SD Gundam GX (J) [!].smc'
```

In Kirby's Dream Land 3, [grass.sgc](../../tests/snes/sa1/grass.sgc) enters the first Grass Land stage and [jump.sgc](../../tests/snes/sa1/jump.sgc) runs right and jumps. Press T to take over.

```sh
build/player/omega-program --replay tests/snes/sa1/jump.sgc "$HOME/Games/SNES/Kirby's Dream Land 3.7z" "Kirby's Dream Land 3 (U).smc"
```

The [Itoi lake tape](../../tests/snes/sa1/start.sgc) selects START. The [Free Fishing tape](../../tests/snes/sa1/free.sgc) opens the calendar. Press T there to take over.

```sh
build/player/omega-program --replay tests/snes/sa1/free.sgc "$HOME/Games/SNES/Itoi Shigesato no Bass Tsuri No.1.7z" 'Itoi Shigesato no Bass Tsuri No.1 (J).smc'
```

The [Top Gear 3000 tape](../../tests/snes/dsp4/race.sgc) starts a championship and accelerates down the first straight. Press T to take over. The [grid tape](../../tests/snes/dsp4/grid.sgc) leaves the car at the start. [DSP-4 verification](VERIFICATION.md#top-gear-3000) covers all three regions and records the remaining differences from the hardware log.

```sh
build/player/omega-program --replay tests/snes/dsp4/race.sgc "$HOME/Games/SNES/Top Gear 3000.7z" 'Top Gear 3000 (U) [!].smc'
```

The [arcade tape](../../tests/snes/sdd1/arcade.sgc) selects Ryu and advances toward Birdie in the first round. The [Star Ocean tape](../../tests/snes/sdd1/ocean.sgc) reaches the bridge in the opening sequence. Both use the [S-DD1 cartridge](../../consoles/snes/core/chips/sdd1/README.md) directly.

```sh
build/player/omega-program --replay tests/snes/sdd1/arcade.sgc "$HOME/Games/SNES/Street Fighter Alpha 2.7z" 'Street Fighter Alpha 2 (U) [!].smc'
build/player/omega-program --replay tests/snes/sdd1/ocean.sgc "$HOME/Games/SNES/Star Ocean.7z" 'Star Ocean (J) [!].smc'
```

| Key | Action |
| --- | --- |
| Arrows | Direction pad |
| Z, X | B, A |
| A, S | Y, X |
| Q, W | L, R |
| Return, Backspace | Start, Select |
| Space, period | Toggle pause, advance one field and pause |
| Hold Tab | Remove pacing |
| M | Toggle mute |
| T | Take over both pads during a replay, with keyboard input on pad one |
| F5, F8 | Save or restore one in-memory checkpoint |
| F10 | Power-cycle the console on the next field and take over a replay |
| Escape | Quit |

The 768 × 672 window scales each ordinary pixel to a 3 × 3 square. In [high resolution](../../consoles/snes/core/video/raster/README.md#high-resolution) each pair fills three columns. The middle column averages both colors. With `--replay` the tape drives both pads. Pause, step, turbo and checkpoint controls remain available. Restoring a checkpoint resumes its input source and tape position and cancels any pending power cycle. Losing focus releases held keys.

Pause, step, turbo and mute suppress the speaker queue. Restoring a checkpoint discards queued sound. If SDL cannot open a device, the player continues silently. The DSP advances with the sound CPU on every platform, even with output disabled. Only the Apple silicon desktop currently sends samples to a host device.

## Saves and linked cartridges

For a fresh [SPC7110 cartridge](../../consoles/snes/core/chips/spc7110/README.md), press X for the first check and F10 after ALL OK. Press Z for the backup check and F10 again after ALL OK to play. The [boot tape](../../tests/snes/spc7110/boot.sgc) performs both checks and power cycles from empty SRAM. Use it once with a new save path, then open that save without the tape. [Reproduction steps](VERIFICATION.md#spc7110-cartridge-checks) cover all three tested games.

```sh
build/player/omega-program --replay tests/snes/spc7110/boot.sgc --save build/league.srm "$HOME/Games/SNES/Super Power League 4.7z"
```

To play the first pitch in Super Power League 4, start the [batting tape](../../tests/snes/spc7110/swing.sgc) with empty SRAM. Hold Tab through the checks and team selection. Press T when the batter steps up to take over, then X to swing. Letting the tape run plays out the [recorded swing](VERIFICATION.md#first-pitch-at-tokyo-dome).

```sh
build/player/omega-program --replay tests/snes/spc7110/swing.sgc "$HOME/Games/SNES/Super Power League 4.7z" 'Super Power League 4 (J) [!].smc'
```

Tengai Makyou Zero also stores 16 clock digits in a sibling file with `.rtc` appended to the save path. Keep both files together. Each file is replaced separately. The clock runs only while emulated.

Try the [Gamars Puzzle tape](../../tests/snes/cartridge/gamars.sgc) to watch the first puzzle solved in 26 swaps. It starts with empty cartridge RAM. [Verification](VERIFICATION.md#gamars-puzzle) includes a control that stops one move short.

```sh
build/player/omega-program --replay tests/snes/cartridge/gamars.sgc "$HOME/Games/SNES/Gamars Puzzle.7z"
```

Without a save path both players start with cleared cartridge RAM and leave the filesystem alone. With `--save`, a missing file starts a fresh game. An existing file must contain exactly the installed RAM size, in bytes, without a header. The player replaces it after a successful run or normal quit. A crash, force quit or playback error can lose the current session. Use a copy of the initial save when reproducing a tape.

```sh
build/player/omega-program --save build/world.srm "$HOME/Games/SNES/Super Mario World.7z"
```

The [BS-X base cartridge](../../consoles/snes/core/cartridge/bsx/README.md) can run offline. This tape starts with empty battery RAM, registers a character and walks south in town. The BIOS reports that no broadcast is being received.

```sh
build/player/omega-program --replay tests/snes/bsx/town.sgc "$HOME/Games/SNES/BS-X BIOS.7z"
```

To launch a broadcast image from the house, attach it as a read-only memory pack. The [launch tape](../../tests/snes/bsx/launch.sgc) registers a new character and selects the first entry. Start with empty battery RAM. The BIOS handles the pack directory, checksums and any launch limits. The emulator cannot receive live data or update the pack.

```sh
games="$HOME/Games/SNES"
build/player/omega-program --replay tests/snes/bsx/launch.sgc --pack "$games/Radical Dreamers.7z" "$games/BS-X BIOS.7z"
build/player/omega-program --replay tests/snes/bsx/baseball.sgc --pack "$games/Kirby no Omochabako.7z" "$games/BS-X BIOS.7z"
```

For a [Satellaview ROM pack](../../consoles/snes/core/cartridge/bsc/README.md), give the player both the pack and its base game. The [pieces tape](../../tests/snes/bsc/pieces.sgc) selects the second set of pieces and starts a Same Game board. Try it again without `--pack` to see the built-in pieces.

```sh
games="$HOME/Games/SNES"
build/player/omega-program --replay tests/snes/bsc/pieces.sgc --pack "$games/Same Game Koma Data.7z" "$games/Same Game.7z"
build/player/omega-program --replay tests/snes/bsc/maps.sgc --pack "$games/SD Gundam G Next - Data Pack 2.7z" "$games/SD Gundam G Next.7z"
```

Use `--pack-member "member name"` to pick a specific file in a pack archive. A combined dump needs only its own path. Headless accepts the same switches after the field count and reads the base game from standard input.

For [Sufami Turbo](../../consoles/snes/core/cartridge/sufami/README.md), provide your BIOS and the game in slot A. The [stage tape](../../tests/snes/sufami/stage.sgc) moves the Car Rangers selection from Red to Yellow.

```sh
bios="$HOME/Games/SNES/Sufami Turbo BIOS.7z"
build/player/omega-program --replay tests/snes/sufami/stage.sgc --sufami "$bios" "$HOME/Games/SNES/Gekisou Sentai Car Rangers.7z"
```

Use `--slot-b` and optionally `--member-b` for the second game. Assign different files to the two slots. For Gundam, initialize each cartridge in slot A before linking. Quit normally after the first game's startup sequence.

```sh
games="$HOME/Games/SNES/SD Gundam Generations.7z"
a='SD Gundam Generation A - Ichinen Sensouki (ST).smc'
b='SD Gundam Generation B - Grisp Senki (ST).smc'
build/player/omega-program --sufami "$bios" --save build/b.srm "$games" "$b"
build/player/omega-program --sufami "$bios" --save build/a.srm "$games" "$a"
build/player/omega-program --sufami "$bios" --slot-b "$games" --member-b "$b" --save build/a.srm --save-b build/b.srm "$games" "$a"
```

These switches follow `--replay` and its tape on desktop. In headless mode they follow the field count, before `--trace` or `--verify`. The headless player reads slot A from standard input. The BIOS and slot B accept raw paths or archives in both applications.

### Cx4 cartridges

Mega Man X2 and X3 run their own Cx4 programs. The emulator generates the numeric ROM at power-on. No additional file is required. The [opening stage tapes](../../tests/snes/cx4/README.md) work with the tested US, European and Japanese releases.

```sh
build/player/omega-program --replay tests/snes/cx4/advance2.sgc "$HOME/Games/SNES/Mega Man X 2.7z"
build/player/omega-program --replay tests/snes/cx4/advance3.sgc "$HOME/Games/SNES/Mega Man X 3.7z"
```

### ST010 and ST011 cartridges

Use `--st010` for F1 ROC II or Exhaust Heat II and `--st011` for Hayazashi Nidan Morita Shougi. Each raw firmware file contains 48 KiB of little-endian 24-bit instructions followed by 4 KiB of little-endian 16-bit data. Both players also accept this file appended to the game image. Check the [firmware digests](../../tests/snes/setadsp/README.md) before use. Each cartridge has a separate 4 KiB save.

```sh
race="$HOME/Games/SNES/F1 ROC II - Race of Champions.7z"
shogi="$HOME/Games/SNES/Hayazashi Nidan Morita Shougi.7z"
build/player/omega-program --replay tests/snes/setadsp/throttle.sgc --st010 build/nec/st010.rom "$race" "F1 ROC II - Race of Champions (U).smc"
build/player/omega-program --replay tests/snes/setadsp/center.sgc --st011 build/nec/st011.rom "$shogi"
```

The [cartridge driver](../../consoles/snes/core/chips/setadsp/README.md) runs the firmware on a separate clock. The [replay checks](../../tests/snes/setadsp/README.md) cover qualifying with and without acceleration and a four-move shogi opening.

### ST018 shogi cartridge

Hayazashi Nidan Morita Shougi 2 uses a separate ARM processor. Supply its 160 KiB firmware with `--st018`. The raw file contains 128 KiB of program ROM followed by 32 KiB of data ROM. Both players also accept that file appended to the 512 KiB game image. Use one method at a time.

```sh
game="$HOME/Games/SNES/Hayazashi Nidan Morita Shougi 2.7z"
firmware=build/seta/st018.rom
build/player/omega-program --replay tests/snes/st018/exchange.sgc --st018 "$firmware" "$game"
7zz x -so "$game" | build/engine/omega-program 3100 --st018 "$firmware" --verify tests/snes/st018/exchange.sgc >build/exchange.ppm
```

The [exchange tape](../../tests/snes/st018/exchange.sgc) opens the bishop diagonal and promotes on capture. The [center tape](../../tests/snes/st018/center.sgc) advances the same pawn twice. See the [board model](../../consoles/snes/core/chips/st018/README.md) and [verified positions](../../tests/snes/st018/README.md).

### Copier firmware

Launch a [standalone copier](../../consoles/snes/core/cartridge/adapter/README.md#paged-copier-firmware) with an empty drive. The DX tape moves the selection to the disk icon after startup. The Interceptor tape holds Y on the second pad to request English.

```sh
build/player/omega-program --replay tests/snes/cartridge/dx.sgc "$HOME/Games/SNES/Super Wild Card BIOS.7z"
build/player/omega-program --replay tests/snes/cartridge/sdi.sgc "$HOME/Games/SNES/Super Disk Interceptor Copier BIOS.7z"
```

### Electronics test

With the US SNES Test Program, the [electronics tape](../../tests/snes/raster/electronics.sgc) starts the diagnostic. Expect several seconds of blank display during memory checks. Press T for live input, then Select to exit the results screen.

```sh
build/player/omega-program --replay tests/snes/raster/electronics.sgc "$HOME/Games/SNES/SNES Test Program.7z"
```

## Capture and replay

### Record a take

```sh
build/player/omega-program --record "$HOME/Games/SNES/Super Mario World.7z" > build/take.sgc
build/player/omega-program --record --replay build/take.sgc "$HOME/Games/SNES/Super Mario World.7z" > build/branch.sgc
```

For a short unattended check, add `--smoke` before the other flags. The player runs 180 fields across any power cycles and ignores keyboard input. A supplied replay drives the pads. Closing the window early or failing to present any frames returns status 4.

Use a different output filename for each take. The shell truncates the destination before the player starts. The second command replays the first take until you press T. From there, live input drives the game. Press F5 before a difficult section and F8 to retry it. Restoring also rewinds the recording and returns control to the tape if it was active at the checkpoint.

The player buffers the recording in memory and writes SGC1 to stdout when you quit. Escape closes the window and finishes the recording. Only emulated fields count, so pausing adds no records. Identical consecutive inputs share a duration. If another run will not fit under 1 MiB, the player stops and writes the completed prefix with exit status 3. An interrupted process may leave an empty output.

### Verify or capture a field

```sh
omega build --offline --build-dir build/engine apps/snes/headless/build.omg
7zz x -so "$HOME/Games/SNES/Super Mario World.7z" 'Super Mario World (U) [!].smc' | build/engine/omega-program 900 tests/snes/start.sgc > build/menu.ppm
7zz x -so "$HOME/Games/SNES/Clock Tower.7z" 'Clock Tower (J).smc' | build/engine/omega-program 2710 --verify tests/snes/tower.sgc > build/room.ppm
```

The headless application reads a raw image from stdin. Its arguments are a positive field count (default 60) and an optional tape path. It writes a binary PPM on stdout and hexadecimal diagnostics on stderr. Check the PPM header for width. Fields with any wide lines are 512 × 224. Other fields are 256 × 224. For NTSC it sends the final two fields through the external RGB receiver to acquire sync and capture a picture. PAL and single-field captures use the PPU buffer directly. The desktop sends every NTSC field to the receiver unless `--direct` is enabled. For [overscan](../../consoles/snes/core/video/raster/README.md#overscan), the 224-row monitor shows lines 9 through 232. Replay checks all 239 rows.

Insert `--verify` after the field count to save, run, restore and replay batches of up to 64 fields. The first mismatch reports its field in hex and the affected subsystem, then exits with status 3. This checks deterministic replay within the same build. Use the [recorded results](VERIFICATION.md#replays-and-performance) for comparisons between builds.

Every run reports `pairs` (stereo pairs produced), `nonzero` (pairs with either channel nonzero) and `pcm` (64-bit FNV-1a over all interleaved left/right signed 16-bit little-endian samples, including silence).

[SGC1](../../consoles/snes/lab/tape.omg) is a small, local power-on movie format. Each input record gives a positive decimal duration in fields and one value per controller port. Write a four-digit hexadecimal mask for a pad or `----` for an empty socket. `0000` means a connected pad with no buttons pressed. Separate fields with a single space. Playback accepts LF and CRLF line endings. Recordings use LF. This example holds Start on the first pad for four fields after 520 neutral fields.

```text
SGC1
520 0000 0000
4 1000 0000
```

A line containing only `power` immediately before an input record turns the console off and back on before that record's first field. It consumes no fields. Cartridge save memory, clock digits and the chosen audio rate survive. The tape keeps counting fields across power cycles. Headless diagnostics report `since_power` after a restart and `master` counts clocks since the most recent power-on. Audio totals cover the entire run. The desktop recorder includes power cycles in its output.

For a timing experiment, use `SGC1 32076` as the first line, as in [clock.sgc](../../tests/snes/clock.sgc). The optional five-digit rate sets the emulated APU sample clock in Hz. The parser accepts 31000 through 33000. The default is 32000. No host audio device is required.

Insert `--trace` after the headless field count to log the final 128 console CPU steps of the requested field to stderr, optionally followed by a tape path. The trace samples the PPU on visible line 112. For Super FX the final report includes the program address, status and screen registers, pipeline byte, valid cache lines, retired instruction count and STOP count. On SA-1 cartridges it also samples the second processor's PC, accumulator and flags at each console instruction. A console CPU stop ends the run early with exit status 3. See [the clock experiment](VERIFICATION.md#timing-investigation).

Bits 15 through 4 are B, Y, Select, Start, Up, Down, Left, Right, A, X, L and R. Bits 3 through 0 must be zero. Durations use at most eight digits. Tapes must be smaller than 1 MiB. Records are checked as reached, and playback releases all buttons after the last record. Empty sockets stay empty. Taking over in the desktop player connects the keyboard to port one and preserves the connection state of port two. See the [XBAND tapes](../../consoles/snes/core/cartridge/xband/README.md#controller-detection) for a mid-replay disconnect. Keep the exact ROM revision with the replay notes. SGC1 contains no cartridge identity or subframe events. SMV and BK2 import remain open.

## Where to start

| Entry | Responsibility |
| --- | --- |
| [consoles/snes/core/console.omg](../../consoles/snes/core/console.omg) | Power on, arbitrate HDMA, DMA and CPU work, advance one field |
| [consoles/snes/core/bus/dma/driver.omg](../../consoles/snes/core/bus/dma/driver.omg) | Issue general DMA one byte at a time. [HDMA](../../consoles/snes/core/bus/dma/hdma.omg) uses the same bus for scanline transfers. |
| [consoles/snes/core/board.omg](../../consoles/snes/core/board.omg) | Mutable machine state, borrowed cartridge and owned memories |
| [consoles/snes/core/cartridge/cartridge.omg](../../consoles/snes/core/cartridge/cartridge.omg) | Identify board layout and ROM mirrors. See [competing reset vectors](VERIFICATION.md#competing-reset-vectors) |
| [consoles/snes/core/bus/memory.omg](../../consoles/snes/core/bus/memory.omg) | Decode the cartridge edge, work RAM, save RAM and I/O |
| [consoles/snes/core/chips/sa1/driver.omg](../../consoles/snes/core/chips/sa1/driver.omg) | Synchronize the cartridge CPU, timer, DMA and interrupt lines. See the [SA-1 guide](../../consoles/snes/core/chips/sa1/README.md) |
| [consoles/snes/core/chips/gsu/driver.omg](../../consoles/snes/core/chips/gsu/driver.omg) | Connect the [Super FX cartridge](../../consoles/snes/core/chips/gsu/README.md) to the console, shared RAM and [Silicon GSU](https://github.com/CathedralOS/Silicon/blob/7d287f032fcc31397730f485e9665bfe1ada4849/processors/gsu/cpu.omg) |
| [consoles/snes/core/chips/cx4/driver.omg](../../consoles/snes/core/chips/cx4/driver.omg) | Run the [Cx4 cartridge](../../consoles/snes/core/chips/cx4/README.md), including program cache, DMA and bus ownership |
| [consoles/snes/core/chips/setadsp/driver.omg](../../consoles/snes/core/chips/setadsp/driver.omg) | Synchronize [ST010 and ST011](../../consoles/snes/core/chips/setadsp/README.md) firmware, ports and shared RAM |
| [consoles/snes/core/chips/st018/driver.omg](../../consoles/snes/core/chips/st018/driver.omg) | Connect the [ST018 ARM processor](../../consoles/snes/core/chips/st018/README.md) and its byte latches |
| [consoles/snes/core/chips/sdd1/driver.omg](../../consoles/snes/core/chips/sdd1/driver.omg) | Map [S-DD1 cartridge](../../consoles/snes/core/chips/sdd1/README.md) windows and deliver decompressed bytes to DMA |
| [consoles/snes/core/chips/spc7110/driver.omg](../../consoles/snes/core/chips/spc7110/driver.omg) | Map [SPC7110 cartridges](../../consoles/snes/core/chips/spc7110/README.md), decode tile streams and drive the data port, arithmetic unit and calendar |
| [consoles/snes/core/chips/dsp1/driver.omg](../../consoles/snes/core/chips/dsp1/driver.omg) | Decode [DSP-1 cartridge](../../consoles/snes/core/chips/dsp1/README.md) accesses and stream raster coefficients |
| [consoles/snes/core/chips/dsp2/driver.omg](../../consoles/snes/core/chips/dsp2/driver.omg) | Decode [DSP-2](../../consoles/snes/core/chips/dsp2/README.md) byte commands, convert tiles and composite packed pixels |
| [consoles/snes/core/chips/dsp3/driver.omg](../../consoles/snes/core/chips/dsp3/driver.omg) | Decode [DSP-3](../../consoles/snes/core/chips/dsp3/README.md) graphics, transpose bit planes and traverse the hex map |
| [consoles/snes/core/chips/dsp4/driver.omg](../../consoles/snes/core/chips/dsp4/driver.omg) | Project [DSP-4](../../consoles/snes/core/chips/dsp4/README.md) roads, window edges and objects for the cartridge |
| [consoles/snes/core/cartridge/sufami/driver.omg](../../consoles/snes/core/cartridge/sufami/driver.omg) | Boot the [Sufami Turbo base and two game sockets](../../consoles/snes/core/cartridge/sufami/README.md) |
| [consoles/snes/core/cartridge/bsc/driver.omg](../../consoles/snes/core/cartridge/bsc/driver.omg) | Decode [Satellaview cartridge slots](../../consoles/snes/core/cartridge/bsc/README.md), read-only packs and the 24 Mbit program map |
| [consoles/snes/core/cartridge/bsx/driver.omg](../../consoles/snes/core/cartridge/bsx/driver.omg) | Switch [BS-X](../../consoles/snes/core/cartridge/bsx/README.md) BIOS and PSRAM windows and route battery RAM |
| [consoles/snes/core/cartridge/xband/driver.omg](../../consoles/snes/core/cartridge/xband/driver.omg) | Start the [XBAND firmware](../../consoles/snes/core/cartridge/xband/README.md) with a disconnected modem |
| [consoles/snes/core/cartridge/multicart/driver.omg](../../consoles/snes/core/cartridge/multicart/driver.omg) | Route [menu-selected ROM and battery RAM](../../consoles/snes/core/cartridge/multicart/README.md) |
| [consoles/snes/core/cartridge/adapter/driver.omg](../../consoles/snes/core/cartridge/adapter/driver.omg) | Route standalone adapter RAM and start [copier firmware](../../consoles/snes/core/cartridge/adapter/README.md) with an empty drive |
| [consoles/snes/core/clock/timing.omg](../../consoles/snes/core/clock/timing.omg) | Master clocks, scanlines, refresh, interrupt and DMA requests |
| [consoles/snes/core/bus/controllers/driver.omg](../../consoles/snes/core/bus/controllers/driver.omg) | Drive both serial pads and time automatic reads. See the [console comparisons](../../consoles/snes/core/bus/controllers/README.md). |
| [consoles/snes/core/bus/arithmetic/driver.omg](../../consoles/snes/core/bus/arithmetic/driver.omg) | 5A22 multiply and divide, partial results and [overlapping register writes](VERIFICATION.md#5a22-arithmetic) |
| [consoles/snes/core/video/raster/raster.omg](../../consoles/snes/core/video/raster/raster.omg) | Compose [objects and backgrounds](../../consoles/snes/core/video/raster/README.md), apply windows and color math |
| [consoles/snes/core/audio/smp/driver.omg](../../consoles/snes/core/audio/smp/driver.omg) | Run the SPC700 against sound RAM, IPL, ports and timers. See the [S-SMP guide](../../consoles/snes/core/audio/smp/README.md) |
| [consoles/snes/core/audio/dsp/driver.omg](../../consoles/snes/core/audio/dsp/driver.omg) | Clock the eight voices, echo and DAC. See the [DSP guide](../../consoles/snes/core/audio/dsp/README.md) |
| [Silicon W65C816](https://github.com/CathedralOS/Silicon/blob/7d287f032fcc31397730f485e9665bfe1ada4849/processors/wdc65816/cpu.omg) and [SPC700](https://github.com/CathedralOS/Silicon/blob/7d287f032fcc31397730f485e9665bfe1ada4849/processors/spc700/cpu.omg) | Independent instruction cores with typed byte buses |
| [consoles/snes/hardware/README.md](../../consoles/snes/hardware/README.md) | Cartridge edge, multi-out cable, monitor and optional Fabrica comparison |
| [consoles/snes/lab/checkpoint.omg](../../consoles/snes/lab/checkpoint.omg) | Capture and resume the machine and tape cursor |
| [apps/snes/host/media.omg](../../apps/snes/host/media.omg) and [saves.omg](../../apps/snes/host/saves.omg) | Load images and manage cartridge RAM for both players |
| [consoles/snes/lab/replay.omg](../../consoles/snes/lab/replay.omg) | Advance tape input and compare per-field observations |
| [apps/snes/desktop/timeline.omg](../../apps/snes/desktop/timeline.omg) | Manage replay, live takeover and checkpoint branches with the [SGC1 recorder](../../consoles/snes/lab/record.omg) |
| [apps/snes/desktop/audio/driver.omg](../../apps/snes/desktop/audio/driver.omg) | Queue PCM for the host and recover from playback stalls |
| [apps/snes/headless/chips.omg](../../apps/snes/headless/chips.omg) | Report cartridge registers and activity counters without extra bus reads |
| [apps/snes/desktop/main.omg](../../apps/snes/desktop/main.omg) and [apps/snes/headless/main.omg](../../apps/snes/headless/main.omg) | Own host resources, input, presentation and capture |
| [VERIFICATION.md](VERIFICATION.md) | Reproduce the processor, board, playback and library checks |
| [tests/snes/sa1/main.omg](../../tests/snes/sa1/main.omg) | Compare a diagnostic cartridge's output with photographed hardware readings |
| [tests/snes/gsu/main.omg](../../tests/snes/gsu/main.omg) | Compare Super FX timing with hardware and test the effect of the cartridge clock |
| [tests/snes/sdd1/main.omg](../../tests/snes/sdd1/main.omg) | Compare 80 generated compressed streams byte by byte with Snes9x |
| [tests/snes/dsp/main.omg](../../tests/snes/dsp/main.omg) | Compare DSP registers, stereo samples and RAM with snes_spc |
| [tests/snes/dsp1/main.omg](../../tests/snes/dsp1/main.omg) | Check [cartridge DSP-1 geometry](../../consoles/snes/core/chips/dsp1/README.md) against the Snes9x DSP Team math library |
| [tests/snes/spc7110/main.omg](../../tests/snes/spc7110/main.omg) | Compare [SPC7110](../../consoles/snes/core/chips/spc7110/README.md) contexts with SRAM measurements and emit planar data for comparison |
| [tests/snes/dsp1/trace/main.omg](../../tests/snes/dsp1/trace/main.omg) | Compare in-game DSP-1 reads with the [PAL demo](VERIFICATION.md#dsp-1-port-trace) and [Suzuka](VERIFICATION.md#suzuka-8-hours) recordings |
| [tests/snes/dsp2/main.omg](../../tests/snes/dsp2/main.omg) | Check tile bit placement, transparency and mirror commands through the data port |
| [tests/snes/dsp3/main.omg](../../tests/snes/dsp3/main.omg) | Compare the [GX interface trace](VERIFICATION.md#dsp-3-interface) with command results and ready flags |
| [tests/snes/dsp4/main.omg](../../tests/snes/dsp4/main.omg) | Compare [Top Gear 3000](VERIFICATION.md#top-gear-3000) data and status reads during live execution |
| [tests/snes/nmi/main.omg](../../tests/snes/nmi/main.omg) | Generate a standalone LoROM for the [interrupt sampling experiment](VERIFICATION.md#nmi-sampling-cartridge) |

The root build file describes a workspace. Build each application through its own build file. The optional Fabrica bench is separate because it consumes generated source. Keep images, captures, third-party test data and build products under ignored build directories.
