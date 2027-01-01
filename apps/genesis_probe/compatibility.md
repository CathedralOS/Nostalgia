# Genesis compatibility runs

Use the [probe](README.md) with an export NTSC board. Track file loading,
execution, visible boot, menu navigation, gameplay, audio and save behavior
separately. A game can reach an instruction limit in a wait loop, display
a region warning or play a demo without responding to the controller.

For the longer library runs see the [paired replay results](#paired-replay-results).
The [inventory comparison](#inventory-comparison) includes the remaining
cartridge paths and separates exact copies from distinct payloads.

## First million instructions

The local library contained 1,702 ZIPs and one raw image. SHA-256 of
the uncompressed payload identified 44 exact duplicates. The totals
include revisions, firmware, utilities, prototypes and unlicensed images.
These are file and payload counts. The number of distinct games is still
under review.

Run `--batch 1000000` with ordered groups of image paths, no input and a
fresh board per image. Compare the first stop, PC, retired instructions,
clock count and opcode for each matching payload. Keep the file names,
member names and payload hashes in a local inventory.

| Outcome | Z80 | VDP | SBCD | Buses | RESET and STOP | Image loading | ROM pages | HV counter | Save devices | Port and DMA decode | Video modes and FM | Cartridge registers | /TIME and BUSACK | LK3 banks | TAS and VINT | T-5740 and CD port | Serial and I/O | SF boards | Line A and F | Split ROM | Addressed records | Empty expansion | SMD | Extended ROM | Lock-on | Zero divide | Entry records | Vector 4 | NTSC V30 | SMW64 | Ya Se | SVP | Latest unique payloads |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Instruction limit | 1,304 | 1,343 | 1,345 | 1,533 | 1,547 | 1,568 | 1,572 | 1,576 | 1,587 | 1,593 | 1,603 | 1,623 | 1,637 | 1,643 | 1,645 | 1,650 | 1,651 | 1,653 | 1,661 | 1,663 | 1,667 | 1,680 | 1,681 | 1,682 | 1,683 | 1,685 | 1,688 | 1,691 | 1,692 | 1,693 | 1,694 | 1,695 | 1,651 |
| Write fault | 228 | 177 | 177 | 44 | 44 | 46 | 44 | 44 | 38 | 33 | 23 | 19 | 16 | 10 | 10 | 10 | 9 | 9 | 9 | 9 | 9 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | 3 | 3 | 3 | 2 | 2 |
| Read fault | 105 | 117 | 117 | 51 | 51 | 51 | 52 | 48 | 43 | 42 | 42 | 26 | 15 | 15 | 15 | 15 | 15 | 13 | 13 | 13 | 13 | 4 | 4 | 4 | 4 | 4 | 3 | 3 | 2 | 2 | 2 | 2 | 2 |
| Unsupported instruction | 25 | 25 | 23 | 30 | 16 | 19 | 19 | 19 | 19 | 19 | 19 | 19 | 19 | 19 | 17 | 17 | 17 | 17 | 7 | 7 | 5 | 5 | 5 | 5 | 5 | 5 | 4 | 1 | 1 | 1 | 1 | 1 | 1 |
| Address error | 1 | 1 | 1 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 4 | 3 | 3 | 3 |
| Division by zero | 0 | 0 | 0 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CPU stopped | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Image rejected or oversized | 29 | 29 | 29 | 29 | 29 | 2 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 4 | 4 | 4 | 4 | 4 | 2 | 2 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Archive selection or extraction failed | 11 | 11 | 11 | 11 | 11 | 11 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

All 1,304 previous limit results matched exactly. Of 61 unique non-BIOS
payloads that first stopped on a video port write, 38 now reached the
limit, 14 stopped at a different device or address and nine still stopped
at a video control port. [Video port changes](../../consoles/genesis/core/video/VDP.md)
cover early initialization, discarded FIFO writes, VRAM copy, narrow
fills and a second control word delayed by memory DMA. SBCD cleared the
first stops in Funny World & Balloon Boy and Wrestle War.

The [cartridge](../../consoles/genesis/core/SRAM.md) and
[sound bus](../../consoles/genesis/README.md#z80-bus-from-the-mc68000)
changes preserved all 1,345 previous limit reports byte for byte.
Another 188 files (181 distinct payloads) reached the limit, including
28 that wrote to ROM at zero, 15 that wrote to `$A130F1`, 11 that
polled `$A04002` and six that read `$A00008` without a grant.
Another 34 reports changed while still stopping early. The table
shows first stops, so a later exception can appear after fixing a bus
access. The linear mapping cannot establish correct lock-on operation,
EEPROM support or the physical wiring of an individual cartridge.

## Controller comparisons

Use the [two-controller format](README.md#replay-two-controllers) with
P2 released and an instruction limit of 96,000,000. Press P1 Start for
six fields beginning at 300, 390, 480, 570, 660, 750, 840, 930 and 1020.
For the control release both pads afterward. For the movement run hold
Right from field 1350 onward and add B when `field % 37 < 6`. Fields are
one-based. Compare field 1800 from power in both runs.

| Cartridge | Observation |
| --- | --- |
| Viewpoint (USA) | Ship moved from left to upper right. Score rose from 0 to 50. The movement replay still showed play at 3000, a publisher logo at 5900 and a black frame at 6000. |
| Predator 2 (USA, Europe) | Player moved past the bin toward the wall. The movement replay showed two lives at 3000 and the title at 6000. |
| A Dinosaur's Tale (USA) | The earlier movement run stopped at PC `$9A78` on `SBCD D0,D1`. With SBCD the bonus items changed and the run reached 6000. Player movement needs a clearer comparison. |
| World Heroes (USA) | Selection changed from Hanzou to Fuuma. |
| CrossFire (USA) | The hideout selection and prize changed. |
| Alien Soldier (USA) (Virtual Console) | The character moved across the control test screen. |
| Sonic Eraser (SegaNet) | Both runs reached the same paused puzzle. |
| Warlock (USA, Europe) | Both runs showed the same scene. Input response is unverified. |
| Space Harrier II (World) | Field 1800 failed row validation at row zero. |

The three longer runs produced nonzero sound output. Audio fidelity,
reasons for the later title transitions, sustained control and saves
remain unverified. The separate [6,000-field regression runs](README.md#longer-gameplay-checks)
for Sonic, Ristar, Shinobi III and Gunstar Heroes retained the same final
images and sound counters as the Z80 baseline.

## Follow-up on newly advancing games

Repeat the controller comparison above. Shadow Dancer, Joe & Mac and
Gain Ground were paused at 1800 in both runs. For those three, add
another six-field Start press at 1200 to both tapes. For the four
games with visible movement, extend the Right and B run through 3600.
From 3601 through 3900 compare released buttons against Left held
with C pressed when `field % 49 < 7`. Keep P2 released throughout.

| Cartridge | Field 1800 | Field 3900 |
| --- | --- | --- |
| Golden Axe II (World) | The player moved right and lifted an enemy. | Left and C brought the player back across the screen, away from the door. |
| Shadow Dancer - The Secret of Shinobi (World) | The scene scrolled and the score rose to 400. | The player and dog returned to the burning street. Both timers showed 2:15. |
| Alien 3 (USA, Europe) | The player moved inside, fired five rounds and scored 1150. | One run stayed near the ladder. The other showed an alien and the player on the ground. |
| Joe & Mac (USA) | The player reached a slope and scored 800. | Both runs reached the dinosaur. Left and C moved the player from the right edge toward its mouth. |

All four produced nonzero FM and DAC activity. PSG activity also
registered in Golden Axe II and Shadow Dancer. This checks two periods
of input response and sound generation. Audio accuracy, later levels,
peripherals and persistence still need separate checks.

Gain Ground (USA) showed two characters left after movement and three
when idle. The controlled character needs a closer check. The Adventures
of Batman & Robin (USA), ToeJam & Earl (USA, Europe, Korea) and Mega
Turrican (USA) failed raster validation at row zero of field 1800.

## Shadow/highlight replay

All three invalid captures and Space Harrier II had VDP register 12
set to `$89` at the field boundary. With [shadow/highlight](../../consoles/genesis/core/video/SPRITES.md)
enabled in the renderer, all four produced complete pictures and
nonzero FM activity. Use the original paired tapes through field 1800.
For the last three games also compare field 2100 with a six-field Start
press added at 1200 on both tapes.

| Cartridge | Observation |
| --- | --- |
| Space Harrier II (World) | At 1800 the player shifted to the right edge. The score changed from 13,700 to 34,400. |
| The Adventures of Batman & Robin (USA) | At 2100 the idle player was beside a door. Movement scrolled the street to an encounter with enemies. The second player area showed Game Over on both runs. |
| ToeJam & Earl (USA, Europe, Korea) | Both runs were paused at 1800. With the extra Start press, the characters drew together and the shoreline shifted on the movement run. |
| Mega Turrican (USA) | At 2100 the movement run showed a different section of the stage and a higher score. |

Repeat the 3601–3900 comparison above, retaining the additional Start
press for the last three games. Space Harrier II moved from the right
edge to the left, scoring 144,200 versus 123,800. Mega Turrican moved
back to the platforms on the left. Batman & Robin showed Game Over
with released controls and an ongoing encounter with Left and C.
ToeJam & Earl showed the same inventory screen in both captures, so
later control needs a different input sequence.

Both late branches logged 27 unmapped sound accesses in Space Harrier II
(first Z80 address `$8012`) and two in Mega Turrican (first `$4001`).
Inspect the selected bank and YM data writes respectively. The other
six games with late comparisons logged zero unmapped sound accesses.
Ristar's field 600 intro also rendered with both pads released.
This renderer change applies to captured rows only.
Headless library scans skip composition.

## RESET, STOP and cartridge loading

The eight images that stopped on RESET and six that stopped on STOP
all reached the limit. Of 29 rejected images, 25 had plausible vectors
without a standard header and two had swapped byte lanes. Of those 27,
21 reached the limit. Both Triple Play images now start but stop on
`$FFFF`. Two World Series Baseball betas still fail validation. Inspect
their layouts before treating either as invalid. All 1,533 earlier
limit reports matched after both changes.

Repeat the 1800-field comparison above. For the following eight images,
add Start at 1200 on both runs and compare field 1950. Add C when
`field % 43 < 6` alongside the existing movement inputs from 1350.

| Image | Result |
| --- | --- |
| Mr. Nutz (U) | Reached a slope to the right of the starting tree. Still in play at 3600. |
| Slaughter Sport and Mondu's Fight Palace beta | The fighters closed the gap and the purse changed. Slaughter Sport reached a defeat message at 3600. |
| Todd's Adventures in Slime World | Moved under the landscape and scored 3900. |
| Paperboy beta | Striped picture at 1950, restored by 2100. Cycling with 250 points at 3600. Check the transition. |
| WWF Super WrestleMania | Reached opponent introduction, then a match at 2700 and 3600. |
| Dragon's Revenge and Boxing Legends of the Ring | Pinball and exhibition selection respectively. Control remains unclear. |

The original comparison showed different routes in Paperboy 2 and
different archery results in Summer Challenge. Risk and Tecmo Super NBA
Basketball stayed at setup. HardBall III requested reset after first-time
initialization. See the later [SRAM retest](#hardball-iii).
WWF WrestleMania arcade beta showed a black frame with
no active sound. Test reset, saves and further input before rating these.

Frog Dude scrolled with movement but logged no active audio. Ishido
changed boards. For Zombie High and the Golden Axe II and Shadow Dancer
betas, add Start at 1200 and compare field 2000 using Right and B.
All three scrolled and changed player positions. For Micro Machines,
both Bao Xiao San Guo variants and World Pro Baseball 94, replace input
from 1200 with C when `field % 90 < 7`, switching to the usual Right and
B sequence at 1350 on the movement branch. Micro Machines stayed at
selection. The other three showed different menus or scenes. Check
unmapped Z80 transfers at `$4001` in Micro Machines and both fighting
game builds.

Budokan, Onslaught, Populous and Zany Golf used 40 columns with the
internal dot clock. Selecting width independently of that clock let
all four render at 1800. Budokan entered the dojo, Onslaught changed
the map selection and Populous showed different terrain. Zany Golf
waited for A with no active sound. See the [two-putt checks](#delayed-audio).
Nonstandard line timing remains
approximate. Longer runs of Whac-a-Critter, Tom Clown and three Xin Qi
Gai Wang Zi revisions stopped before field 1800 despite reaching the
first million instructions.

## Sega cartridge pages

The [page registers](../../consoles/genesis/core/SRAM.md#rom-pages)
preserved all 1,568 previous limit reports and the four regression
games' pictures and counters at 6,000 fields. Two linear images had
stopped on register initialization at `$A130F3`. Two 5 MiB images
previously exceeded the loader limit. All four reached gameplay.

* Super Street Fighter II (USA) and its Virtual Console release used
  the [controller comparison](#controller-comparisons) above. At 1800
  Ryu had moved to the right in both movement runs. At 2900 both had
  scored points. Both idle runs still showed zero points for player one.
* Beyond Oasis (USA) and its 1994-11-01 beta reached name entry with
  the same Start sequence. Replace all input after field 1025 with
  six-field presses of B at 1120, 1240 and 1360 and Start at 1180,
  1300 and 1420. Release both pads for the control. For movement, hold
  Up at 1850–1999, Left at 2000–2199, Up at 2200–2449 and Right from
  2450 onward. Add B when `field % 37 < 6` starting at 1850.
  At 2450 both controls stayed on the beach and both movement runs
  reached village dialogue. Both moved on to the market by 3600.

All four movement runs recorded FM, DAC and PSG activity. Check sound
quality, later levels and Beyond Oasis save and reload before assigning
full compatibility.

## Video counter replays

The [counter changes](../../consoles/genesis/core/video/VDP.md#free-running-hv-counter)
cleared four of the five first stops at `$C00008`. All other reports
matched exactly. The four original games retained the same field 6000
pictures and counters. Repeat the
[controller comparison](#controller-comparisons) through field 3100.

| Image | Observation |
| --- | --- |
| Prince of Persia 2 prototype | At 1800 the player moved past a guard on the roof. At 3100 the guard was standing over the fallen player. |
| Mega Qbert | At 1800 the movement run had changed tiles and scored 150. The idle run still showed zero. The movement run reached a loss screen by 3100. |
| T-Gun II | At 3100 the movement run was still in play. The idle run showed Game Over. |
| Sonic All-Stars | Both original runs showed 28 rings in the same scene at 3100. Treat this as a demo. Use the additional Start presses below for play. |

For Sonic All-Stars, add six-field Start presses at 1200 and 1400.
Delay Right and the B pulses until field 2100. At 2560 the idle run
stayed at the beginning of Green Hill with zero rings and the movement
run collected nine. At 3900 the moving player scored 300 and the idle
player remained at the start. All four titles had FM activity. Mega Qbert drove
FM while the Z80 retired no instructions. Audio quality remains open.

Super Skidmarks stops on an NTSC counter read. Registers 0, 1 and 12
were `$04`, `$7C` and `$81` at the stop, selecting 240 lines on NTSC.
See the PAL run below.

## Regional replays

The [region options](README.md) left all 1,703 default reports unchanged.
The four regression anchors matched at 6,000 fields. As a separate
experiment, run both `--pal --batch 1000000` and `--japan --batch 1000000`
on all 127 early stops and any other image with region text exactly
`E`, `8`, `J` or `1` after trimming. This gave 158 files. All 31
previous limit results in this group still reached the limit.

| Prior early stops | PAL export | NTSC domestic |
| --- | ---: | ---: |
| Reached the limit | 16 | 14 |
| Stopped early | 111 | 113 |

Five Sega CD firmware images and the GEMS program account for six
of the new limit results in each run. At field 800 eight more images
showed an NTSC Genesis region warning in both runs. These were College
Slam, Greatest Heavyweights, the June 20 and 22 Jurassic Park Rampage
Edition betas, Sonic 3 from Sonic Classic Collection, Triple Play Gold
Edition and the January 14 and 18 World Series Baseball '95 betas.
Keep their original faults open. In PAL, Ya Se Chuan Shuo stopped with
an address error after 1,116,316 instructions. That leaves Super
Skidmarks for a longer PAL comparison.

### Super Skidmarks

Export PAL produced 240 rows but initially rejected every row at
registration. Register 16 was `$31`, selecting 64×128 tiles. Applying
the [name table address mask](../../consoles/genesis/core/video/PLANES.md#addressing-and-composition)
allowed a complete 320×240 picture. Use `--pal --frame 4130`, a
96,000,000 instruction limit and a two-pad tape with P2 released.

1. Use six-field Start presses every 90 fields from 300 through 1020.
2. Press C for ten fields every 80 fields from 1120 through 1600.
3. Press Start for 20 fields at 1760, then for 12 fields every 220
   fields from 2200 through 3300. Release P1 between presses.
4. From 3400 compare released P1, held B and held B with Right whenever
   `field % 180 < 60`.

At 4130 the released car remained near the start. B took the car to
the bridge and the steering run placed it on a different bend. FM and
DAC were active with no unmapped Z80 transfers. The NTSC 240-line stop
is still open. The PAL replay verifies early race control only.

### Input observations

Use the [controller comparison](#controller-comparisons) at 1800 in the
specified region. For a second pair at 2700 retain the original Start
presses through 1025 and use the extra input in the table on both runs.
Release the pads afterward on the control run. On the other run hold
Right from 1900 through 2399, then Left. Starting at 1900 also press B
when `field % 37 < 6` and C when `field % 51 < 6`. A single Start means
six fields beginning at 1200. Repeated C means six fields every 90
starting at 1200 through the press at 1830.

| Image | Region | Extra input | Evidence |
| --- | --- | --- | --- |
| Super Fantasy Zone (Ja) and Eliminate Down translation | Japan | First pair only | Ships moved in both. Eliminate Down scored 2,400 on the movement run. |
| Sonic Eraser translation | Japan | Start | Resumed from pause and produced different stacks. |
| FIFA 98 (Europe) | PAL | Repeated C | Left match selection and reached a friendly with different player positions. |
| Waterworld prototype | PAL | Repeated C | Boat turned and the counter fell to 24 versus 30. |
| Fantastic Dizzy and beta | PAL | Start | Changed position in the treehouse. The beta logged no active sound in either run. |
| Stargate beta | PAL | Start | Left the status screen and scrolled beyond the tower. |
| Nigel Mansell's World Championship Racing (Europe) | PAL | Start | Remained at grid positions. |
| Scrabble prototype and The Chaos Engine 2 prototype | PAL | Repeated C | Language and character selection respectively. |
| Pete Sampras Tennis and Rev 1 | PAL | Repeated C | Menu or opponent selection. Additional J-Cart controllers remain untested. |
| Cosmic Spacehead and Zhong Guo Xiang Qi | PAL | First pair only | Command cursor and board position changed respectively. |

These checks cover early interaction. Later progression, audio quality,
save retention and required accessories still need testing.

## Cartridge save replays

With the [save boards](../../consoles/genesis/core/SRAM.md#two-wire-eeprom)
enabled, five read faults and six write faults cleared on eleven distinct
images. All previous instruction-limit runs still reached the limit.
That left 116 early stops on 112 unique payloads.

NBA Jam Tournament Edition was the only previous limit report to change.
At field 1100 the movement replay previously showed blue stripes with
the Z80 idle. It now shows the Acclaim logo with DAC and PSG activity.
The old run continued to 1800 on the stripes. The new run stops after
11,725,738 instructions with a read fault at `$CDDDDC`, PC `$263E7C`.
The [DMA replay](#port-and-dma-replays) below revisits this stop.

Both [controller runs](#controller-comparisons) completed 1,800 fields on
all eleven images with active audio counters. For the second pair use the
movement run through 1799. From 1800 through 2700 release both pads in
one run. In the other hold P1 Left and press C when `field % 37 < 6`.

| Image | Observations |
| --- | --- |
| Barkley Shut Up and Jam 2 | Player selection versus live basketball at 1800. At 2700 the ball handler moved to different parts of the court. |
| Pelé II | Kickoff versus six seconds of play at 1800. At 2700 one camera faced the goal and the other followed a pass upfield. |
| Evander Holyfield's Real Deal Boxing | B entered letters in the boxer name. |
| Frank Thomas Big Hurt Baseball | Game setup versus team selection. |
| College Slam | Title versus high scores. |
| Mega Man The Wily Wars (Genesis Mini) | Game selection versus title. |
| Greatest Heavyweights | Both runs showed the ring at 3:00. |
| Jack Nicklaus' Power Challenge Golf | Player selection in both runs. |
| NFL Quarterback Club, NFL Quarterback Club 96 and Pelé! | Same title or start screen in each pair. |

At 1800 on the movement run, count committed bytes different from
`$FF` in the first `sram_size` bytes. Barkley, College Slam, Frank Thomas,
Jack Nicklaus, The Wily Wars and both Pelé games changed storage.
The remaining four still had erased devices. Initialization alone can
write a save. The board tests cover import and export. In-game reload,
longer progression and audio accuracy remain open. Sonic, Ristar,
Shinobi III and Gunstar Heroes retained their 6,000-field framebuffer
and sound counter results.

## Port and DMA replays

All 1,587 previous instruction-limit reports matched exactly. Six more
distinct images reached the limit, leaving 110 early stops on 106 unique
payloads. Four previously stopped on an even-byte PSG write at `$C00010`,
Earth Defense on a mirrored control write at `$D00004` and the Klax beta
on a DMA read at `$DF0000`. The [DMA source map](../../consoles/genesis/core/video/VDP.md#memory-dma)
also cleared the later `$CDDDDC` read in NBA Jam Tournament Edition.
All seven completed both [1,800-field runs](#controller-comparisons)
with active sound counters. The four regression anchors matched their
prior 6,000-field frames and sound reports.

For each comparison below, use the same Start pulses through field
1025 as above, with no movement until specified. Keep P2 released.
A press lasts six fields. The control run omits the final movement
input. All fields are counted from power.

* Moonwalker (World Rev A) reached the stairs and scored 100 with
  the standard 1800 movement run. Starting Right and periodic B instead
  at 1500 and continuing to 3000 scrolled past the jukebox and scored
  300 versus zero. Use `field % 37 < 6` for periodic B.
* Super Monaco GP (Japan, USA) paused after the opening inputs.
  Press Start at 1200, then from 1500 hold B and add Right when
  `field % 180 < 40`. At 3000 the speed was 247 versus 0 km/h.
* Klax (Tengen beta 1990-06-21) also needed Start at 1200. Holding
  Right from 1500 moved the paddle and tile to the rightmost column
  at 1590 versus the center column with no movement. For a longer
  test, from 1500 alternate Right for `field % 150 < 60` and Left for remainders 60–119,
  adding periodic B. At 3000 this kept the board in play with 5 points
  while the control showed high scores.
* Sword of Vermilion and its Sega Channel release showed the story
  in both 1800 runs. On the retail version press Start at 1200,
  C every 90 fields from 1430 through 2060 and Start every 150
  from 3100 through 4450. At 6000 the control showed town. Holding
  Right alone from 4600 took the player to the river. From 4600
  holding Right for `field % 420 < 240`, Down otherwise and C for
  `field % 37 < 6` moved the view outside and opened the command menu.
* NBA Jam Tournament Edition now shows the title at 1800 with just
  the original Start pulses. Add Start every 90 fields from 1750
  through 2470, then B every 90 from 3080 through 4430. At 6000 the
  control showed team selection. The same directional and C inputs as
  Sword of Vermilion changed the selection. Match control is unverified.
* Earth Defense showed a stationary ship at 1800, 3000 and 6000.
  Replacing the original inputs with Start at 2100 and 2550, then
  Right and periodic B from 3000 gave the same result at 6000.
  See the [Realtec retest](#realtec-startup-and-bank-selection).

## Video mode and FM replays

All 1,593 previous instruction-limit reports matched. Ten more distinct
images reached the limit, leaving 100 early stops on 96 unique payloads.
The earlier stops clustered around four hardware behaviors.

* Both Swamp Thing prototypes and both Tanglewood images selected
  [extended VRAM addressing](../../consoles/genesis/core/video/VDP.md#extended-vram-addressing).
* Both Ultracore images and Zoop wrote a register while a fill was
  running. The write interrupted the fill after the bytes already transferred.
* Fix It Felix Jr. and James 'Buster' Douglas Knockout Boxing selected
  [single-density interlace](../../consoles/genesis/core/video/VDP.md#single-density-interlace).
  Fix It Felix Jr. then cleared the VDP test register using a read-modify-write.
* Swamp Thing next stopped at the same [YM2612](../../consoles/genesis/core/audio/YM2612.md)
  write as Bimini Run. They wrote zero to the unused bank 1 slot `$1A8`.

All ten images completed the [two 1800-field runs](#controller-comparisons).
Each had at least one active sound source and no unmapped Z80 transfers.
Sonic, Ristar, Shinobi III and Gunstar Heroes matched their previous
6000-field frames and sound reports.

For longer pairs retain the original Start pulses through 1025, leave
P2 released and use the following inputs from power. Both runs use the
same menu presses. Only the movement run adds the indicated gameplay
buttons. Periodic B means `field % 37 < 6` and periodic C means
`field % 83 < 6`.

* At 2700 compare Zoop, boxing and the Extras copy of Ultracore. For
  Zoop press Start at 1200 for six fields. For boxing press C for six
  fields every 90 from 1200 through 1920. Ultracore needs no extra
  presses. From 2000 alternate Right when `field % 360 < 180` and Left
  otherwise, plus periodic B and C. Player scores were 200, 3,120 and
  100 respectively versus zero with released controls.
* At 3600 compare the USA prototype of Swamp Thing and Bimini Run.
  From 2000 hold Right, then Left from 2700. Add periodic B in both
  games, periodic C for Swamp Thing and held C for Bimini Run.
  Swamp Thing reached a cave with 350 points versus a high-score table
  with zero. Bimini Run showed the same mission failure in both.
  The boat had turned in the original 1800 comparison.
* At 4800 compare Fix It Felix Jr. and both Tanglewood images, using
  the same C presses as boxing. From 3750 hold Right when
  `field % 360 < 260` and Up otherwise, plus periodic B and C.
  The Tanglewood character woke on the platform in the root copy
  and reached a wall in the Extras copy. Both controls showed sleep.
  Fix It Felix Jr. scrolled to the right edge of the building.
  Window repair remains unverified.

These comparisons demonstrate early interaction. Longer progression,
audio fidelity, save retention and accessory checks are still open.

## Cartridge register replays

[Cartridge registers](../../consoles/genesis/core/SRAM.md#expansion-registers)
cleared 16 read faults and four write faults at `$400000` or `$400004`.
All other reports matched, including 1,603 previous instruction-limit
results. The 20 files contain 18 distinct payloads. The Revenge of Fu
Manchu and Ling Huan Daoshi are identical, as are the two Thunderbolt II
images. This leaves 80 early stops across 78 payloads.

Each of the 18 completed the [1800-field pair](#controller-comparisons)
with FM activity. Five had Z80 writes rejected at `$4001`. The first
rejected write targeted YM register `$14D` in Chao Ji Mahjong Club,
`$182` in Zhan Qi Chinese Battle Chess, and `$18E` in Chao Ji Poker,
Feng Shen Ying Jie Chuan and Shui Hu Zhuan. The four anchor games
matched their previous 6000-field pictures and sound reports.

For the longer pairs, start again from power with the original Start
presses through field 1025. Keep P2 released. Apply any extra menu
presses to both runs. Starting at field 2000 on the movement run only,
hold Right when `field % 360 < 230` and Left otherwise. Add B when
`field % 37 < 6` and C when `field % 83 < 6`.

| Field | Extra presses | Observations against released controls |
| ---: | --- | --- |
| 2400 | Start at 1200 for six fields | Lion King II scrolled to a second animal. In The Revenge of Fu Manchu the player moved past the bench. |
| 2400 | A for six fields every 90 from 1200 through 1920 | Shui Hu Zhuan left dialogue and the character moved toward the door. Zhan Qi stayed on the chessboard. |
| 2700 | Start at 1200 for six fields | Both games resumed from pause. Thunderbolt II scored 400 versus zero. Super Bubble Bobble had three lives versus two. |
| 2700 | None | Squirrel King reached an indoor area. Tiny Toon Adventures 3 moved right from the left edge. San Guo Yan Yi changed combat positions without scoring. |
| 2700 | C for six fields every 90 from 1200 through 1920 | Chao Ji Poker dealt a hand and the raised cards changed. Wu Kong Wai Zhuan advanced a scene. Feng Shen Ying Jie Chuan showed the map in both runs. |

The other 1800-field observations were a portrait in 16 Zhang Mahjong II,
tile tables in Chao Ji Mahjong Club and Ma Jiang Qing Ren, a card selector
in Du Shen Zhi Meng Huan Poker, a portrait selector in Feng Kuang Tao Hua
Yuan and a prompt in Hei Tao 2. Menu response, dialogue and a changed
picture alone do not establish playable rounds. Longer play, expected
audio and save behavior remain open.

## Shared FM address latch

The [YM2612 data ports](../../consoles/genesis/core/audio/YM2612.md)
now both use the last nine-bit address. Repeating both 1800-field runs
for the five cartridges above eliminated all 140 rejected writes.
Repeat the 2700-field pair for Chao Ji Poker, Feng Shen Ying Jie Chuan,
Shui Hu Zhuan and Zhan Qi, and the 2400-field pair for the last two.
Across all 22 runs, the Z80 logged zero unmapped transfers. Each run
gained exactly as many accepted FM writes as it had previously rejected,
183 in total. All final frames matched.
The full 1,703-file scan matched every first-million report from the
cartridge register run.

FM activity changed in Chao Ji Mahjong Club and Zhan Qi. This verifies
that the writes reached the synth. Audio fidelity still needs a reference
comparison. Sonic, Ristar, Shinobi III and Gunstar Heroes retained their
previous 6000-field frames and sound reports.

## Cartridge /TIME and sound bus replays

The [cartridge select](../../consoles/genesis/core/SRAM.md#cartridge-time-select)
cleared 12 stops on the `$A130xx` page. Two more images read the upper
cartridge pages at `$488880`. All 14 distinct payloads reached the limit.
All 1,623 previous passes still reached it. There are now 66 early stops
on 64 distinct payloads. Neither this count nor a frame difference
establishes full playability.

The Street Fighter II collection kept polling `$A11100`. The grant is on
D8, but the loop also samples D0. With the [other bits floating](../../consoles/genesis/PROVENANCE.md#sound-bus)
the menu completes. After this bus change, nine reports changed relative
to the mapper-only build. All nine remained at the instruction limit.
They include this collection, both Game Genie revisions, both copies
each of Star Control and Super Off Road, ToeJam & Earl and the Indy Heat
prototype. On the released branch of the [1800-field pair](#controller-comparisons)
Indy Heat and Super Off Road went from black frames with no active
sound source to the pit menu and name entry with FM activity.
The other four distinct images with changed scan reports matched their
previous released frames. The four 6000-field anchor frames and sound
reports still match. The 84 replays of the cartridge group had no
unmapped Z80 transfers, including the NTSC region warning.

### Selecting games in the collections

* The first Arcade Legends collection starts on Sonic. With the original
  Start pulses through 1025, run to 3300. From 1950 on the movement
  branch only, hold Right when `field % 480 < 415` and Left
  otherwise, plus B when `field % 37 < 6` and C when
  `field % 67 < 6`. Sonic scored 200 and collected 16 rings
  versus zero of each.
* To check the five other first-collection banks, use Start every 90
  fields from 390 through 1110. Press Right at 300 for the right column,
  Down at 330 for the second or third row and Down again at 360 for the
  third. All pulses last six fields. From 1600 on the movement branch
  hold Right, B when `field % 37 < 6` and C when `field % 73 < 6`.
  At 2600 Golden Axe advanced past dialogue, Mean Bean Machine entered
  a round and Flicky changed the score. Altered Beast and Kid Chameleon
  needed another Start at 1200. At 3200 Altered Beast scored 1,400
  versus zero. Kid Chameleon was still on a stage card in both runs.
* The Street Fighter II collection is labeled World. The selected game
  shows a region warning on export NTSC. Use export PAL. From power,
  use the original Start pulses and press C for six fields every 40 from
  750 through 1270. From 1400 on the movement branch, hold Right when
  `field % 300 < 230` and Left otherwise. Add B when
  `field % 23 < 6` and C when `field % 47 < 6`.
  At 2650 the fighters' positions and health bars differed.
* To select Ghouls'n Ghosts on that collection, replace the menu inputs
  with Down at 270 and Start at 320, 750, 930 and 1150, each for six
  fields. Keep the same movement sequence from 1400. At 2320 the score
  was 200 versus zero. At 2700 it was 500 on the movement branch.

### Other cartridge boards

Use the Sonic 3300-field pair above. For both Pocket Monsters revisions
also press Start for six fields at 1200 to resume from pause.

| Images | Observation |
| --- | --- |
| Pocket Monsters and Alt 1 | Both scrolled past the tree and changed the item count. |
| A Bug's Life | The player moved from the ledge and the score changed. |
| Super Mario 2 | The movement branch earned a coin and points. |
| Dragon Ball Final Bout (two images) | Both reached combat with different health and round progress. |
| King of Fighters '98, '99 and 2000 | Attack poses, positions or health changed during combat. |
| Yi Men Ying Lie | The score reached 100 versus zero. |
| Rockman X3 | The branches diverged between gameplay and title. Confirm actual player control separately. |
| Super Mario Bros. | Both stayed at the crate. Add Start for six fields at 1200. Instead of moving at 1950, hold Right from 2500 with B when `field % 53 < 6` and C when `field % 87 < 10`. This scrolled past the crate by 3600. |

Longer progression, audio fidelity and required peripherals remain open.

### Racing menus and bus grant

Use the standard Start presses through 1025. Each additional press below
lasts six fields. In both games press B at 1300, 1370 and 1440.

* For the Indy Heat prototype press B at 1550, C at 1700, Up at 1840,
  Left at 1950 and 2060, Down at 2200, B at 2350, A at 2640 and Start
  at 2870. The race appeared by 3200. From 3430 on the movement run
  hold A and C and add Right when `field % 200 < 50`. At 4300 the car
  had moved away from the start.
* For Super Off Road press Right at 1510 and 1580, Down every 70 from
  1650 through 2000, Right at 2120 and 2190, then Down at 2260.
  Press B at 2370, 2640, 2870 and 3100, Start at 3380, A at 3640,
  C at 3900 and Start at 4160, 4640 and 5020. The speed shop appeared
  with $10,000 available. Adding Right at 5260, Down at 5340 and 5420
  and B at 5540 and 5780 left $8,000 at 6000. Driving is unverified.

## LK3 cartridge replays

The [bank and register decoder](../../consoles/genesis/core/SRAM.md#lk3-cartridge-boards)
cleared six early writes. All other 1,697 reports matched the previous
scan. Of 60 remaining early stops, 58 are unique payloads. The four
anchor runs at 6,000 fields retained the same pictures and sound counters.

Run the controller comparison above through field 1800. Six games
were paused on both runs. For the longer pairs add a six-field Start
pulse at 1200 on both tapes for those six (all except the two fighters
and Pokémon Stadium). From 1350 onward leave P1 released on the control.
On the other tape hold Right when `field % 480 < 415`, otherwise Left.
Add B when `field % 37 < 6` and C when `field % 67 < 6`. All nine
pairs differed at both 2400 and 4200.

| Cartridge | Observations and follow-up controls |
| --- | --- |
| Lion King 3 | Five pickups and a different area by 2400. The control stayed at the start. |
| Pocket Monsters 2 | The stage scrolled and the pickup counter reached four by 4200. |
| Soul Edge VS Samurai Spirits | Still in round one at 2400 while the control reached round two. At 4200 the control showed Continue and the movement run showed a knockout. |
| Top Fighter 2000 MK VIII | Different attacks and health bars at 2400. At 4200 the clocks read 50 and 91. |
| Gunfight 3 in 1 | Aim moved. With only A when `field % 14 < 6`, ammunition fell to two at 2400 and stage two appeared by 4200. Check hits and the other two games separately. |
| Mulan | Right with B when `field % 26 < 6` reached the waterfall with four pickups at 2400. |
| Super Donkey Kong 99 and Super King Kong 99 | Right with C when `field % 75 < 6` scrolled to the barrel by 2400 and reached Continue by 4200. |
| Pokémon Stadium | The longer pair changed menu selection. The sequence below advanced combat. |

Follow-up controls replace movement from 1350. For Pokémon Stadium
start at 1350 and repeat Down, B, B, C, Right, A, B, Up, C, B,
pressing each for six fields every 45 fields. P1 alone and both pads
together each reduced the first fighter's health from 150 to 88 by 3000.
All 66 runs had FM and DAC activity with no unmapped Z80 accesses.
Sound fidelity, later stages and complete peripheral support remain open.

## TAS and vertical interrupt polling

With [Silicon TAS](https://github.com/CathedralOS/Silicon/pull/148) and
the original [Genesis bus behavior](../../consoles/genesis/README.md),
Caesars Palace and Ex-Mutants both reached the instruction limit.
Ex-Mutants still displayed white from at least field 600 through 4200
on the standard tapes. It was polling VDP status bit 7 at `$1B38`.
Sampling only at instruction boundaries let interrupt entry clear the
request before the poll could see it. [Sampling through the operand
read](../../consoles/genesis/core/video/VDP.md#interrupts) let the game
advance. The same timing change affected two more one-million-instruction
reports, both already at the limit. The other 1,699 reports matched.
There are 58 early stops across 56 unique payloads.

* **Ex-Mutants** — Use the standard Start pulses, then add Start for
  six fields at 1260, 1500, 1720, 1920 and 2140 on both tapes. From
  2400 hold Right and add B when `field % 37 < 6` and C when
  `field % 73 < 6` on one tape. At 2800 the control character was
  still at the entrance. The other character had passed enemies and
  reached a ladder. At 4300 the control remained at the entrance and
  the other run showed a retry message. In a separate pair use standard
  Right and B movement through 2839 on both tapes. From 2840 release
  P1 or hold Left and pulse C when `field % 60 < 6`. At 3150 the
  characters faced opposite directions and the item counts differed.
* **Caesars Palace** — After the standard Start pulses hold Right
  at 1350–1419, then Up at 1420–1499. Press B for six fields at
  1530, 1620 and 1710. On the account run add Right at 2100–2129,
  Up at 2130–2132 and B at 2200. At 2400 this showed the new account
  prompt while the untouched cursor remained at the welcome screen.
  To enter a name, add Left at 2350–2379, Down at 2400–2429 and B at
  2450, 2490, 2530 and 2570. Move Right at 2630–2659, Up at 2690–2719,
  press B at 2750 and 2950, move Down at 3060–3064 and press B every
  220 fields from 3120 through 4880. Use six-field B pulses throughout.
  A password appeared by 3500 and the casino floor by 4080. To reach
  a slot machine, add Left at 4080–4133 and Up at 4140–4199. Keep the
  scheduled B presses through 4440. From 4450 replace later input with
  Down through 4539 and Left at 4540–4564. Press B for six fields at
  4575, 4650, 4725 and 4800. The paytable scrolled to the reels and
  the payline lit up. A completed spin and password restoration still
  need testing.
* **Mr. Nutz – Hoppin' Mad prototype and Tyrants – Fight through Time**
  — Compare the standard pair at 1800 and 3400. Without the timing
  change each frame was a single color and all three sound activity
  counters were zero. With it, Mr. Nutz moved out of dialogue and
  across the island. Tyrants showed the island menu on the movement
  run and player selection on the control at 3400. Strategy gameplay
  remains unverified.

All 62 new runs across these four images logged sound activity and
zero unmapped Z80 accesses. The four 6,000-field regression anchors
retained their pictures and sound counters. Later levels and audio
fidelity still need verification.

## T-5740 cartridge replays

The [mapper and SPI save device](../../consoles/genesis/core/SRAM.md#t-5740-cartridges)
let five more files reach the instruction limit. They contain four
distinct releases of Pier Solar and the Great Architects, original
`T-574013-00` and reprints `T-574023-00`, `-01` and `-02`. The Extras
copy matches reprint B. All 1,645 earlier limit reports matched exactly.
The only other changes were six Sega CD firmware probes. After the
absent gate array read at `$A12001` they stop at `$400100`.

For each release, start with a blank save on export NTSC and run
`--frame 9700` with a 288,000,000 instruction limit and a two-pad tape.
Leave P2 released. Use six-field P1 presses starting on these one-based
fields, releasing all buttons between presses.

| Fields | P1 |
| --- | --- |
| 1–4399 | Start every 90 fields from 300 through 1020, then at 1550, 2100, 2460, 3000, 3400, 3800 and 4150. C every 180 fields from 1450 through 4330. |
| 4400–6000 | Up at 4420, 4660, 4900 and 5140. Right at 4510, 4750, 4990 and 5230. Start at 4600, 4850, 5340, 5640 and 5880. C at 5040, 5410, 5560, 5710 and 5960. |
| 6001–8699 | Hold C whenever the field number modulo 27 is less than six. |
| 8700–9199 | B at 8750, 8880, 9040 and 9130. |

For the control, release P1 through field 9700. For the movement run,
hold Down at 9200–9279, Right at 9280–9379, Left at 9380–9499 and
Down at 9500–9700. All four reached the house dialogue by 6000.
At 9700 the control character stood near the bed. The movement run
scrolled the room and moved the character to the lower doorway.
All eight runs recorded FM, DAC and PSG activity with zero unmapped
Z80 accesses. The four 6,000-field regression anchors retained their
frame images and audio counters.

In a separate board check, replay through 2300, export the 65,536
save bytes, power a fresh board, import the bytes and run 1400 fields
without input. Each release reached the title instead of asking for
a language again. This covers initial configuration. Saving and
resuming character progress, combat, later areas and sound fidelity
remain unverified.

## Serial output and unused I/O addresses

[Timed output](../../consoles/genesis/core/SERIAL.md) cleared the three
faults on writes to an enabled transmitter. Magic Bubble reached the
instruction limit. Aq Renkan Awa next wrote to `$400001` and Sega Channel
requested development memory mode at `$A11000`. All 1,650 earlier limit
reports matched exactly.

The longer controller sweep found an I/O read at `$A100FE` in the retail
release and both betas of Ballz 3D. Each had already passed the first
million instructions. With the unused I/O page returning the prefetched
word, all three played through that point.

Use the [standard comparison](#controller-comparisons) on these four
images. The input branch changed the fight in Ballz 3D Beta 1 at 1800.
The other two builds showed the same arena and Magic Bubble still
showed the fish sequence on both tapes. Use two more comparisons to
check for ongoing player control. Keep P2 released.

1. For retail Ballz 3D, Beta 2 and Magic Bubble, continue six-field
   Start pulses every 90 fields through the pulse at 2190. Release
   until 2300. Compare no further input against holding Right from
   2300 through 2900 with B when `field % 37 < 6` and C when
   `field % 43 < 6`. At 2900 the two fighters were in different
   positions and one was airborne on the input branch. In Magic
   Bubble the vertical stack shifted to the right wall.
2. From the movement tape through 2900 (standard movement through
   1800 for Beta 1), compare 500 released fields against 500 fields
   holding Left, adding A when `field % 31 < 6` and B when
   `field % 47 < 6`. Also hold Down in Magic Bubble. The two branches
   produced different combat positions in all three Ballz 3D builds.
   Magic Bubble scored 50 on the input branch and zero on the control.

All 24 captures across the three comparisons recorded FM, DAC and PSG
activity with zero unmapped Z80 accesses. The four 6,000-field anchor
images and sound counters matched. Audio fidelity, later rounds and
two-player operation need separate checks.

The longer sweep also exposed `$A1001B` writes in College Football's
National Championship, retail and 19 betas dated April 13 through
June 20, 1994. Replaying the standard 1800-field pair after the serial
change produced 40 complete pictures with FM activity and zero unmapped
Z80 accesses. The first seven pairs matched and the other 13 differed.
The April 13 beta showed the title, the May 17 beta changed the game
type, and the retail release changed the home team from Florida State
to Georgia.

### Assigning a player in College Football

Leaving both players in the tunnel produced identical first-down
pictures with and without late directional input in the April 13,
May 17 and retail builds. For a controlled kickoff, use the standard
Start sequence through 1025, export NTSC, P2 released and a limit of
288,000,000 instructions. Release unlisted inputs.

1. At fields 1150–1299 and 1800–2489 press Start when
   `field % 150 < 6` and C when `field % 150` is 70–75.
2. Between those intervals, hold Right at 1560–1649. At 1730 the
   yellow P1 ring should be on the home side in the retail release.
3. Press B at 2510–2515, then whenever `field % 70 < 6` from 2700.
   Keep these presses in both runs. Add Left from 3050 in one run.

| Build | Field 3660 |
| --- | --- |
| April 13–May 11, seven builds | Both branches showed the title. |
| May 17–June 7, seven builds | Both showed the options screen. |
| June 8 and 14 | Both showed the kickoff formation. |
| June 15 | Nine-yard run versus a player near the sideline. |
| June 18 and 20 | Fourteen-yard return versus a player near the sideline. |
| Retail | Fifteen-yard return versus a short return at the left sideline. |

The last four pairs provide evidence of on-field input. Later downs,
earlier builds and P2 still need separate routes.

## Super Fighter cartridge replays

The [SF boards](../../consoles/genesis/core/SRAM.md#super-fighter-cartridges)
changed only two reports at one million instructions. Both Star Odyssey
files contain the same SF-004 image and now pass the bank read at
`$A13001` after 179 instructions. All 1,651 earlier limit reports
matched. The longer sweep exposed two problems beyond that limit.
Both Beggar Prince revisions stopped reading past ROM at `$400000`.
The larger Legend of Wukong image showed a single black frame and no
audio activity at 1800.

Use export NTSC, a 288,000,000 instruction limit, fresh saves, P2
released and the [standard Start sequence](#controller-comparisons)
through field 1025. Release unlisted inputs. For all five images,
at fields 1950–3999 press C when `field % 43 < 6` and override it with
Start when `field % 211 < 6`. Apply the additional inputs below.
Compare each movement branch against leaving P1 released from the
first directional field of that branch through the capture.

| Image | Additional common inputs | Movement branch and result |
| --- | --- | --- |
| Beggar Prince, original and Rev 1 | Use the standard Right and B movement from 1350 through 1800 to reach New Game. | Down 4150–4269, Right 4270–4389, Left 4390–4500. Both players moved from the castle entrance around the fountain and scrolled the courtyard. |
| Star Odyssey, SF-004 | Down 1850–1855 selects a new game. Press B for six fields at 4380, 4500, 4620 and 4740. | Left 4900–4959, Down 4960–5039, Right 5040–5100. The character moved from the desk to the bottom wall and was partly obscured there. Room exit remains unverified. |
| Legend of Wukong, `$220000` bytes | C when `field % 29 < 6` at 4050–8199. | Left 8300–8419, Down 8420–8539, Right 8540–8800. The character moved from the house to the trees and the camera followed. |
| Legend of Wukong, 2 MiB Extras image | C when `field % 29 < 6` at 4050–6499. | Down 6650–6769, Right 6770–6889, Left 6890–7000. The village scrolled to a different group of buildings. This image still uses linear ROM. |

All ten captures showed FM activity. Both Beggar Prince releases also
used the DAC and both Legend of Wukong images used PSG. Star Odyssey
recorded 776 unmapped Z80 accesses per run, first at `$6000`, the
write-only bank latch. The counter was already at 776 by field 1800.
The other four images recorded zero. Four 6,000-field regression
anchors retained their pictures and sound counters. The synthetic
SF-001 test covers save export and import. In-game progress saves,
later areas and sound fidelity still require verification.

## Channel 3 and Z80 read diagnostics

All 1,703 first-million reports matched the SF board run. The following
comparisons use export NTSC, P2 released and a 288,000,000 instruction
limit. Repeat the [controller comparisons](#controller-comparisons) from
power through field 3600. For the second pair, keep the movement inputs
through 3600. From 3601 through 4200 compare release against holding
Left with B when `field % 37 < 6` and C when `field % 43 < 6`.

Before the [channel 3 change](../../consoles/genesis/core/audio/YM2612.md#channel-3-pitch-selection),
the first rejected FM write in each control was `$FF` to register
`$27`. The counts below are total rejected FM writes at 1800. After
the change both branches had zero unmapped accesses at 1800, 3600 and
4200.

| Image | Rejections before | Field 3600 | Field 4200 |
| --- | ---: | --- | --- |
| Air Buster | 1 | Control showed Continue with 2,700 points. The movement run was still flying at 11,000. | Both showed Continue with different countdowns. |
| Chakan, Sega Channel and USA/Europe | 10,631 each | Both releases moved from standing still to the stairs. | The second input moved the character from the stairs toward the torch. |
| Akira prototype | 5,249 | Title menu versus motorcycle scene. | Bike lean and position on the road changed. No additional active FM, DAC or PSG samples in either branch after 3600. |

Audio activity continued in Air Buster and Chakan. Sound quality and
the expected audio during the motorcycle scene remain unverified.

The Z80 now reports reads in `$6000–$7EFF` separately without changing
the data returned. At 1800 the control counted 776 such reads in Star
Odyssey and 102 in Blades of Vengeance, with no remaining misses.
Sonic Crackers counted 15,872 such reads and 320 other misses starting
at `$7F00`. Combat Cars counted 270 such reads and two rejected FM
writes, the first writing `$20` to test register `$2C`. See the later
[pause replay](#combat-cars-pause-and-steering) for the fix.

## MC68000 line A and line F replays

[Silicon's exception handling](https://github.com/CathedralOS/Silicon/pull/155)
changed 11 first stops. All 1,653 earlier instruction limit reports
matched. Eight more files reached the limit. Three use a line F
handler and showed visible progress. The other five still produced
black pictures with no active sound samples on both standard branches
at 1800. These are QuackShot Rev A and the Sonic Classic Collection
versions of Sonic & Knuckles and Sonic 1, 2 and 3.

Both Triple Play games now enter the line F handler for `$FFFF`
and execute STOP with interrupts masked, leaving PC at `$1CC2`.
Both branches were black and silent at 1800. The January 18 World
Series Baseball '95 beta now stops at `$102` on `$4741` after
fetching a zero vector. Check the image layout and execution leading
to each exception before treating further execution as progress.

For the three games below, use export NTSC, P2 released, the
[standard Start presses](#controller-comparisons) through 1025 and a
limit of 288,000,000 instructions. Release unlisted buttons.

* **Heavy Nova** was paused at 1800. Add Start on fields 1170–1175
  in both branches. Compare release with the standard Right and B
  inputs from 1350. The movement run scrolled past the first wall to
  a floor hazard by 1900. At 3600 its energy bar was empty while
  the stationary player still had energy.
* **Warrior of Rome II** reached game selection. Use Down and Right
  at 1810–1839, Down alone at 1840–1845, B at 1960–1965 and A at
  2120–2125. At 3800 compare release with Right at 3300–3399.
  The red map cursor moved from a building to the right edge.
  Issuing orders and completing a battle remain unverified.
* **Tecmo Cup Football Game prototype** reached the tournament.
  Press C when `field % 67 < 6` at 1850–2699 and 3450–4299.
  Press Down for six fields at 3200 and 3280. Kick Off was selected
  at 3400. At 5100 compare release with the standard Right and B
  inputs starting at 4400. The latter opened the Shot command.
  Continue that branch with P1 released through 5199. From 5200,
  compare release with Up plus A when `field % 71 < 6` (hold Up
  continuously). At 5900 the second run had selected Dribble.
  The clock still showed 30:00 on both branches.

All three had FM, DAC and PSG activity at 3600 with zero unmapped
Z80 accesses. Sound fidelity and sustained play remain open. The
four 6000-field anchors retained their pictures and sound counters.

## Split ROM replays

The [chip selects](../../consoles/genesis/core/SRAM.md#fixed-rom-chip-selects)
changed three of 1,703 reports. Both Triple Play games reached the
limit in their upper ROM checksum loops. The compact QuackShot Rev A
image reached the same PC and clock count as its larger counterpart.
All other reports were unchanged, including the four black Sonic
Classic Collection images. No ROM data was modified.

Use export NTSC, fresh saves, P2 released, a 288,000,000 instruction
limit and the [standard Start presses](#controller-comparisons)
through 1025. Release unlisted inputs.

### QuackShot

The 512 KiB Rev A contains the same two 256 KiB sections as Rev A
Alt 1 at offsets zero and `$100000`. Track the original files
separately because their payload hashes differ. The original revision
uses linear ROM. All three reached the same street.

* At 1800 compare release with the standard Right and B inputs
  from 1350. The stationary player stayed next to the door at zero
  points. The other branch scrolled right and scored 1,000.
* From power, keep Right and B through 2400. Then compare release
  against Left with B when `field % 37 < 6` and C when
  `field % 43 < 6`. At 3100 the control was next to a crate and
  the player with input had jumped back toward the starting door.

The two Rev A layouts matched exactly on all four pictures, execution
counts and sound counters. All three revisions had FM and PSG activity.

### Triple Play 96 and Gold Edition

Both local files have swapped byte lanes and a final MiB of `$FF`
padding. The standard 1800-field pair showed title and credit screens.
Restart from power with just the Start presses through 1025. Add Start
when `field % 150 < 6` at 1850–3499 and C when `field % 105 < 6` at
3550–4599. Both teams were taking the field by 3650.

Compare release from 4600 with holding Right from 4700 and adding B
when `field % 37 < 6` and C when `field % 43 < 6`. In both games
the latter branch showed fielders chasing the ball at 5300. The
controls showed the batter in Gold and the inning display in 96.
At 6350 both controls showed the plate and both input runs showed a
fielder near the foul line.

For a second comparison, replay the Right, B and C branch through
5300. Starting at 5301 compare release against holding Left and
adding A when `field % 31 < 6`. At 6900 both controls showed the
pitcher and batter again. Both input runs followed the fielder at
third base. This establishes a response to a later input change.
The exact throw and scoring outcome still need checking.

Both games had FM and DAC activity. All the split ROM replays had
zero unmapped Z80 accesses. [Synthetic tests](../../consoles/genesis/tests/sram.omg)
cover memory mirrors, the low byte lane and save export and import.
In-game saves, full matches and audio fidelity still need verification.
All four 6000-field anchor pictures and counters matched the prior build.

## Addressed development images

Four World Series Baseball betas store out-of-order records with
explicit load addresses. The [loader](README.md) checks the observed
record signatures, header, reset vector and bounds. It keeps the gap
bytes separate from the input. Filling the gaps with zero in a local
comparison gave the same first-million report as `$FF` for all four.
Each original ZIP and raw member matched an independently assembled
linear image at that limit. All 1,663 earlier limit reports matched.

| Build | Linear prefix | Records | Unwritten intervals within ROM | Previous stop |
| --- | ---: | ---: | ---: | --- |
| December 22, 1993 | 24 | 905 | 4 | Header at file offset `$124`, rejected |
| March 4, 1994 | 24 | 883 | 5 | Header at file offset `$124`, rejected |
| January 14, 1995 | 2,056 | 1,747 | 6 | `$4132` at PC `$1340` |
| January 18, 1995 | 2,056 | 1,753 | 6 | `$4741` at PC `$102` |

Use the [standard pair](#controller-comparisons) with a 288,000,000
instruction limit. At 1800 and 3600 the first two builds showed the
scoreboard with P1 released. The movement branches reached the batter
and pitcher at 1800. By 3600 the December build showed one out
and the March build had a full count. Both had FM, DAC and PSG
activity with zero unmapped Z80 accesses. The December movement
recording also passed a two-thread fleet replay ending at 1800.
The January builds ran with FM and DAC activity but the frame probe
rejected the first visible row. The linear January 16 build showed
the same issue. All three ended field 1800 with VDP R16 set to `$21`.

## Vertical scroll mask replays

Compare the [standard control](#controller-comparisons) through
field 1800, export NTSC with a 288,000,000 instruction limit, across
24 World Series Baseball '95 builds. Before the [vertical mask
change](../../consoles/genesis/core/video/PLANES.md#addressing-and-composition),
21 ended with register 16 set to `$21` and row zero rejected. All
21 now have complete pictures. The other three reports matched.

| Build | Files | Field 1800 |
| --- | ---: | --- |
| December 8 and 28, 1994 | 2 | Previous pictures unchanged |
| December 14, 1994 | 1 | Still stops on `$4AFC` at PC `$3D3B0` after 7,388,683 instructions |
| January 1–9, 1995 | 4 | Title |
| January 10–February 14, 1995 and retail | 17 | Game selection |

The January 14, 16 and 18 builds changed from Exhibition to New
League under the standard Right and B inputs. To reach the field,
keep the standard Start sequence through 1025, release P2 throughout
and release all unlisted inputs. From 1850–3199 press Start whenever
`field % 150 < 6`. Add six-field A presses beginning at 2020, 2170,
2320, 2470, 2620, 2770, 2920 and 3070. Press Start again at 3750–3755.

Compare release from 4100 against Right with B when `field % 37 < 6`
and C when `field % 43 < 6`. At 5400 retail showed the pause menu
versus a batter with two strikes. The January 14 build changed the
pitch display. The January 16 and 18 builds reached the plate but
the paired pictures matched within each build. In a second pair,
keep P1 released after the last Start press until 5450, then compare
continued release against Down plus A when `field % 29 < 8` (hold
Down continuously). At 6400 both builds showed a full count with
identical pictures across all four runs. Confirm player assignment
and pitch timing before claiming batting control.

All four builds showed FM and DAC activity with no unmapped Z80
accesses. The two-thread fleet matched single-threaded execution
through field 1800 in the January 14 and 16 builds and December 22,
1993 beta. All four 6000-field regression anchors retained their
pictures and sound counters. Full innings and save behavior remain
unverified.

## Empty expansion window

The January 8, 12 and 15 NBA Action '95 betas stopped near 298,000
instructions copying a college name. All three had D0 = `$2A4`
after scaling the index by four. At that offset the table had already
ended. A1 held `$416C6261`, four bytes of text. The odd byte read at
`$6C6261` samples the low byte of the following `$6600` branch,
terminating the copy on the [floating bus](../../consoles/genesis/core/SRAM.md#expansion-registers).
Each recorded 14 such window reads by field 600. The January 18
table contains a pointer at the same offset and recorded no such reads.

For the following NTSC export comparisons, number fields from one.
Leave P2 released and hold P1 Start for six fields every 90 fields
from 300 through 1020. At 1800 compare released input with Right
from 1350, adding B when `field % 37 < 6`. For separate 2700 and
4200 runs, start the input difference at 1950 instead. Sweep Left
when `field % 340 < 170` and Right otherwise, adding B when
`field % 43 < 6` and C when `field % 97 < 7`. For the paused
NBA runs, add six fields of Start at 1810 to both branches.

| Image | Observations |
| --- | --- |
| NBA Action '95, January 8 | Paused at 1800. After resume, the court was nearly empty and the clock appeared stuck at 2700 and 4200. |
| January 12 | Paused at 1800. Players and the clock advanced after resume, but both input branches gave identical pictures at 2700 and 4200. Control unconfirmed. |
| January 15 | Already on court at 1800. Without the extra Start pulse, pictures matched at 2700 and diverged at 4200, with a scoring message in the movement run. Adding Start paused play and the buttons resumed it. |
| Beast Ball prototype | One empty read at `$62E76D`. The players and ball differed at 1800 and 4200. |
| Aq Renkan Awa | 37 writes starting at `$400001`. The category cursor moved at both checkpoints. Still in the menu. |
| Jiu Ji Ma Jiang II | 802 writes starting at `$400000` and one read at `$400006`. The tile cursor moved and the movement branch showed discarded tiles at 4200. Check the board and persistence. |

The NBA builds had FM, DAC and PSG activity. Beast Ball had FM
and DAC activity, Aq Renkan Awa all three and Jiu Ji Ma Jiang II
FM and PSG. These counters cannot confirm sound quality. Across
67 targeted runs including stops, none recorded an unmapped Z80
access. Adding the empty-window counters preserved pictures,
sound counters and stops on ten repeated 1800-field captures.
The two-thread fleet matched serial execution through field 1800 on
the January 15 movement tape and Beast Ball. Across the 1,703-file
scan, all 1,667 previous limit reports were unchanged. Thirteen more
files reached the limit, including six CD firmware images that probe
`$400100`. This does not establish CD support. The final build with
diagnostics matched the scan on all 36 earlier stops and 11 controls.
Sonic, Ristar, Shinobi III and Gunstar Heroes retained the same
6000-field framebuffer bytes and sound counters.

## Interleaved cartridge

Only BERZERK.ZIP changed in the 1,703-file scan. All other reports
matched exactly, and no archive selection or extraction errors remain.
BERZERK.ZIP was the only archive with an SMD member. Its 262,656
bytes include a blank 512-byte copier header. Keep the hash of those
original bytes for the inventory. The [loader](../../media/cartridges/genesis_image.omg)
restores 16 blocks to a 256 KiB ROM. The ZIP, extracted SMD and a
separately decoded linear image all reached PC `$638` at one million
instructions. Both of the following 1800-field movement tapes produced
the same framebuffer bytes and sound counters across the three formats.

The repeated Start tape from the empty expansion run left Berzerk
paused. For a game, press P1 Start on fields 300–305 only. From field
375 hold Right when `field % 240 < 120` and Left otherwise, adding B
when `field % 30 < 10`. Leave P2 released. Compare with Start alone.
The two-thread fleet agreed with serial execution through field 1800.

| Field | Start alone | With movement and fire |
| ---: | --- | --- |
| 480 | Player at entry | Player left of entry |
| 900 | 50 points | 150 points |
| 1800 | Player at left of room | Different room and enemy positions |
| 3600 | Title screen, 200 points | Title screen, 250 points |

Two shorter comparisons isolate control. Replace the entire input
after field 374 with Right alone or Right plus A, B or C. At 415 all
four pictures matched. At 480 and 510 Right moved the player while
the three button combinations held position and fired visible shots.
The three firing pictures matched at each checkpoint. After Start
alone through 1800, hold Left, Right, B or nothing through 1920.
Left scrolled to another room, Right moved toward the wall, and B
alone matched released input at this checkpoint.

All 30 captures had DAC activity and zero unmapped Z80 accesses.
Audio fidelity and later rooms need further checks. The four
6000-field anchor pictures and sound counters were unchanged.

## Extended ROM and FX-Unit Yuki

The 6 MiB cartridge declares a contiguous ROM ending at `$5FFFFF`.
With the [extended window](../../consoles/genesis/core/SRAM.md#extended-linear-rom),
it reached one million instructions at PC `$C660`. All other 1,702
reports matched. The four 6000-field anchor replays retained their
pictures and sound counters.

Use export NTSC and leave P2 released. From field 300 press P1
Start for six fields every 90 through 1020. The title screen is
visible by 1200. From 1650 through 2400 press a single button when
`field % 90 < 15`. At field 2640 Start, B and C gave identical
title screens. Down selected Options. A advanced to dialogue in
the laboratory. The two-thread fleet matched serial execution on
the first 1800 fields of the A recording.

Continue the A pulses through field 4050. The HUD is visible by
3900. Compare released input with Right from 4100, adding B when
`field % 37 < 6` and C when `field % 95 < 16`. In the released
run Yuki stood at the starting position at both 4500 and 5400.
Under movement the pillars scrolled past at 4500 and Yuki reached
a staircase by 5400. Both runs recorded FM, DAC and PSG activity.
No empty expansion accesses appeared in these gameplay captures.

To pass the stairs, replace movement from field 4700 with Right
and hold B while `field % 80 < 57`. At 5700 this reached the
next tutorial prompt. Replacing B with C left Yuki by the stairs.
All 30 runs completed with zero unmapped Z80 accesses. Later
levels and audio fidelity remain unverified.

## Lock-on selection

The [stacked board](../../consoles/genesis/core/SRAM.md#lock-on-cartridges)
removed the last image rejection. All 1,682 earlier limit runs still
reached one million instructions. The nine changed reports in that
group were eight standalone MK-1563 images and the combined Sonic 3
cartridge. The latter now sees its guest save device. Six June betas
and the retail standalone game reached the first level at 1800.
The Sonic Classic Collection copy remained black and silent.

For each [probe selection](README.md#lock-on-selection), compare
the 5.25 MiB bundle with the separate file listed below. Use the
empty expansion run's NTSC export tape with P2 released. Press
Start on P1 for six fields every 90 from 300 through 1020. From
1350 hold Right, adding B when `field % 37 < 6`. The control tape
omits Right and B. The base game paused on these tapes. For its
3000-field comparison add another six fields of Start at 1810 on
both tapes and delay Right and B to 1900.

| Selection and separate image | Fields | Movement compared with released input |
| --- | ---: | --- |
| Default, Sonic & Knuckles + Sonic 3 | 3600 | 100 points and 12 rings versus zero of each |
| `--slot2`, Sonic & Knuckles + Sonic 2 | 1800, 3600 | Reached the waterfall and scored 200 by 3600. Released input stayed at the start. |
| `--base`, Sonic & Knuckles | 1800, 3000 | Matched at 1800. After resume, collected four rings versus zero at 3000. |

All ten bundle comparisons matched their separate images in
framebuffer bytes, retirement counts and audio reports. The same
3000-field base replay pair produced distinct pictures in each of
the six June beta builds. Across 45 captures the only one without
FM, DAC and PSG activity was the Sonic Classic Collection build.
None reported unmapped Z80 transfers.

On the Sonic 1 attachment, press A+B+C on 1830–1845 from the released
branch, then Start on 2100–2110. Compare released input with
Right and the same B pulses from 2220. Both reached Blue Sphere
by 2900, with different directions and counters.

On the default bundle and separate Sonic 3 combination, a local
diagnostic exported all 512 SRAM bytes at 1800 on the released
branch and at 3600 on the movement branch. For each, a freshly
powered board imported the bytes and exported the identical buffer,
including 336 bytes differing from erased storage. Loading a saved
level after a restart remains unverified. The two-thread fleet
matched serial execution on the bundle, standalone and Sonic 3
combination at 1800. All four 6000-field regression anchors retained
the same pictures and sound counters.

## Division by zero

Both affected images execute `DIVS.W D1,D0` with D1 zero. Each supplies
an `RTE` at vector 5. With [Silicon's exception entry](https://github.com/CathedralOS/Silicon/pull/162)
both resumed and reached one million instructions. The other 1,701
reports matched the lock-on run exactly.

| Image | Previous PC | Retired before stop | Handler | PC at limit |
| --- | --- | ---: | --- | --- |
| Ma Qiao E Mo Ta – Devilish Mahjong Tower | `$03E22E` | 81,030 | `$03E0CA` | `$038F02` |
| Taiwan Daheng | `$03F0A8` | 535,982 | `$04148E` | `$01E3C2` |

Use NTSC export and a 288,000,000 instruction limit. Leave P2
released. On P1 press Start for six fields every 90 from 300 through
1020. Press Up on 1810–1817 and C on 1850–1857. In Mahjong only,
press Down on 2100–2107 and 2140–2147 to select New Game. In both,
press C when `field % 90` is 60–67 from 2220 through 3499.

At 3600 Mahjong showed the opening hand and Taiwan Daheng showed
the tutorial map. From 3601 through 6000 compare released input
against Right when `field % 90` is 10–17 and C at 60–67.
Mahjong advanced through multiple discards and enemy HP fell from
3000 to 2000. Released input kept the opening hand and 3000 HP.
Taiwan Daheng reached the destination prompt with input and remained
at name entry without it. A full player turn still needs verification.

All 16 captures across the menu and play tests reported FM, DAC and
PSG activity with zero unmapped Z80 transfers. Sound fidelity and
save behavior are unverified. The two-thread fleet matched serial
execution at 1800 on both images.
All four 6000-field anchor pictures and sound counters matched.

## Development images with entry points

Two Desert Demolition betas and a Jurassic Park beta begin with
1,852 linear bytes. The [record stream](README.md) that follows
loads the rest out of order. Each ends with an entry point of
`$200`, matching its reset vector. Treating the stream as linear
ROM sent all three into unrelated bytes after about 66,100 instructions.

| Beta | Data records | Gaps in the declared ROM | Previous stop |
| --- | ---: | ---: | --- |
| Desert Demolition, December 6, 1994 | 1,897 | 11 | Read at `$BFFFFF` |
| Desert Demolition, December 12, 1994, Alt 1 | 1,898 | 12 | Unsupported `$110E` |
| Jurassic Park – Rampage Edition, June 20, 1994 | 1,171 | 6 | Write at `$9FFFFF` |

The December 6 image rewrites 110 bytes starting at `$5BD0`.
Applying the writes in order changes 95 bytes relative to keeping
the first write. Both orders gave identical pictures and probe
reports on the two 1800-field branches and the 6000-field movement
branch. The file-order choice remains provisional.

Use NTSC export and a 288,000,000 instruction limit. Press Start
on P1 for six fields every 90 from 300 through 1020. At 1800
the December 6 build had reached play, the December 12 build
showed the title screen and Jurassic Park was paused. For the
3200-field comparison add Start on 1810–1815 in the latter two.
From 1900 compare released input with holding Right continuously
and pressing B whenever `field % 37 < 6`. Keep P2 released.

Both Desert Demolition builds scrolled through the level. The
crate counters showed 14 and 15 respectively against zero on
both controls. Jurassic Park showed the player at different
positions in the trees. At 6000 the movement branch had reached a
different part of the canopy and lost a life relative to the control.

For the 1800-field movement runs start holding Right and pulsing B
at 1350. Each original ZIP matched an independently assembled linear
image on that movement tape. The two-thread fleet matched serial
execution on the released branch for all three. Across 21 captures
including the linear and overlap comparisons, all reported FM and
DAC activity, zero active PSG samples and zero unmapped Z80 accesses.
Audio fidelity and later levels remain unverified.

All three reached one million instructions. All 1,700 other reports
and the four 6000-field anchor pictures and audio counters matched.

## Illegal instruction entry

[Silicon vector 4](https://github.com/CathedralOS/Silicon/pull/164)
changed three first-million reports. Micro Machines – Turbo Tournament
96 and Micro Machines Military – It's a Blast! both start with
`DNLD` in place of a conventional initial stack pointer and a zero
reset PC. At address zero `$444E` is an invalid NEG.W with an address
register operand. The CPU pushes three words into the empty expansion
window, starting at `$4E4C42`. Both cartridges supply `$200` at vector
4 and install a work RAM stack at `$304`. Their unmodified images
reached the limit at `$A4A4` and `$A0BC`, respectively.

The third image, CDX Pro v1.70, is a utility marked `[b]`. It previously
stopped on `$4249` at `$124` after 65,856 instructions. It reached
`$CE6` at the limit, but both 1800-field runs showed a uniform dark
red frame and zero Z80 retirements. Keep this input under review.
The other 1,700 reports matched exactly.

### Micro Machines race replays

For current PAL timings see [PAL races after the J-Cart changes](#pal-races-after-the-j-cart-changes).
The original PAL inputs below can now pause the race.

Use an export board with a 288,000,000 instruction limit and P2
released. On P1 press Start for six fields every 90 from 300 through
1020. At 1800 the two games showed name entry and driver selection.
The two-thread fleet matched serial execution with Right held from
1350 and B added when `field % 37 < 6`.

For the 4200-field runs use the same opening Start presses and
replace the Right and B sequence with the following inputs.

* Every 90 fields from 1260 through 3060, press Start if the pulse
  begins on a multiple of 270, otherwise B. Hold each for six fields.
* From 3150 compare released input, holding B and holding B with
  Right added whenever `field % 180 < 28`.
* On PAL the same opening paused both races. End the menu pulses
  at 2880 instead and compare released input with B and Right as above.

On NTSC both controls stayed on the grid. With B alone the first car
reached a wall and the second reached a bridge. Adding Right changed
the direction and location of each car. On PAL the steered cars
reached water and a field beside hay bales while the controls stayed
at the start. All 18 captures reported three empty writes, FM and DAC
activity and zero unmapped Z80 transfers. Race completion, audio
fidelity, saves and the extra controller ports still need verification.
The four 6000-field regression anchors retained their pictures and
sound counters.

### PAL checks on remaining NTSC stops

On PAL the June 22 Jurassic Park – Rampage Edition beta and Virtua
Racing reached a million instructions. Both 1800-field replays for
each showed an NTSC requirement with no active audio. Ya Se Chuan
Shuo also reached the limit on PAL, but both replays stopped after
1,116,316 instructions on the same odd address as NTSC (`$1E9701`).
The Z80 reported 22 unmapped accesses, first at `$8000`. See the
[later cartridge retest](#ya-se-chuan-shuo-and-wu-kong-wai-zhuan).

Super Skidmarks stopped on an NTSC HV counter read at `$C00008`
after 85,235 instructions. On PAL the two 1800-field runs showed
registration with different name fields. Use the 1800-field Micro Machines
movement tape, release Right and B at 1800 and press Start on
1850–1857. Press C for six fields every 120 from 2160 through 3360.
At 3600 the race menu appeared. Then press Start for six
fields every 120 from 3720 through 5280. At 5400 branch to released
input, holding B, or holding C with Right when `field % 90 < 14`.
For the fourth tape hold B from 5400 and add the same Right pulses
from 5500. At 6200 the released branch showed Continue and Quit,
B alone reached the bend beside the water and adding Right put the
car at the yellow bridge. All four runs reported FM and DAC activity
and zero unmapped Z80 transfers. See the [NTSC retest](#ntsc-30-row-timing) below.

A separate PAL retest of FIFA 98 – Road to World Cup (Europe)
completed both previously timed-out 1800-field tapes with matching
input hashes. Both showed match selection. Gameplay remains unverified.

## NTSC 30-row timing

Super Skidmarks read the HV counter with registers 1 and 12 set to
`$7C` and `$81`. With the [512-line counter sequence](../../consoles/genesis/core/video/VDP.md)
it reached a million instructions. All 1,691 previous limit results
held. The new total is 1,692 files or 1,648 distinct payloads.

On export NTSC, replay the two 1800-field Micro Machines inputs above.
The registration field was empty with Start alone and showed LOVEYA
with Right and B. Follow the PAL Super Skidmarks sequence above through
field 5399. At 6200 the released control showed Continue and Quit.
Holding B brought the car around the bend. Adding Right pulses from
5500 moved it farther left on the same bend. The steering run retired
123,689,194 instructions with 320×240 video and 10,768,589 stereo
frames. All five runs had FM and DAC activity with no unmapped Z80
transfers. The PAL steering replay reproduced the previous picture
and counters exactly. Race completion, sound quality, saves and
additional controllers remain unverified.

Five other million-instruction reports changed. Both 1800-field tapes
for Brian Lara Cricket, Brian Lara Cricket 96 and Shane Warne Cricket
now showed the publisher logo or main menu at 240 rows. Chao Ji Poker
and Meng Huan Shui Guo Pan – 777 Casino kept their previous 224-row
pictures on both tapes. The latter still reported four unmapped Z80
transfers per run, first at `$8000`. The two-thread fleet matched
serial execution for Super Skidmarks and Micro Machines. The four
6000-field anchors retained their pictures and sound counters.

## Phantasy Star IV layout check

The November 7 beta stopped on `$C80B` at `$4229E` after 65,881
instructions on both 1800-field tapes. The unmodified file still
counts as an unsupported instruction. A local comparison reproduced
every byte of the US retail image by permuting this file alone.
The two raw payloads remain distinct in the inventory.

To reproduce the comparison, split each 1 MiB region into 64 blocks
of 16 KiB. Number the blocks from zero. Within a block, a lane holds
the 8192 bytes at either even or odd offsets. Keep both lanes of
block zero. In a separate comparison buffer, place the remaining
lanes in this order, starting at block one and filling even then
odd in each destination block.

1. Take the odd lanes of source blocks 1 through 63 in order.
2. Take the even lanes of source blocks 1 through 63 in order.

Repeat independently for each region. Of 1,176 distinct whole-MiB
payloads, 36 shared a size and first block with another payload.
Only this rearrangement of the November 7 file matched a different
payload byte for byte. The sample differs from retail at 15 bytes,
all at `$1C8–$1D6`. A matching header alone is insufficient to infer
the layout. The later [explicit lane replays](#explicit-lane-replays)
require the caller to select the order.

### Sample and retail controller checks

Use export NTSC, 288,000,000 instructions and P2 released. On P1
press Start for six fields every 90 from 300 through 1020. At 1800
the opening dialogue was still on a black background. With Right
from 1350 and B when `field % 37 < 6`, the party appeared indoors.

Keep the latter sequence through 2999. Releasing all buttons at
3000 left the party in dialogue outside a building at 4200.
Instead hold Down on 3000–3299, then Right on 3300–4199, adding C
when `field % 37 < 6` throughout both intervals. At 4200 the party
was in dialogue on the world map.

From the world map branch, pulse C when `field % 24 < 6` from
4200 through 5599. Then release all buttons or hold Left, Right or
Down. All four pictures at 6200 showed the same opening narration.

For longer checks, continue the C pulses through 8999. From 4750
through 8499 use Start in place of C when `80 <= field % 180 < 86`.
At 9000 either release all buttons or hold Down. Both pictures at 9600 showed the
same interaction text inside a room.

To dismiss that text, press B when `field % 30 < 6` on 9000–9199.
Compare three branches at 9800.

* Released input kept the player between the tables.
* Down through 9309 and then Left moved the player to the west wall.
* Left through 9249 and then Down moved the player to the south wall.

From the second branch, switch to Up at 9800, Left at 10000, Down
at 10200 and Right at 10300. At 11000 the player stood in an adjoining
room with bookshelves. The sample and retail versions gave identical
pictures and execution reports on all 14 tapes. All runs of 4200
fields or more had FM, DAC and PSG activity with zero unmapped
Z80 transfers. For the save check see below. Combat, audio fidelity
and longer play remain unverified.

### Academy save and cold boot

Use the [replay generator](README.md#generate-the-regression-tapes)
with `--gameplay`. Test the May 30, June 8, August 15, October 27 and
November 7 betas, sample and US release on export NTSC revision zero.
Keep `--block16` explicit for November 7 only. With `--pairs 100`,
`academy-left-9800` and `academy-down-9800` first change P1 at 9200.
All seven pairs differed from 9300 through 9800. Starting with Left
led to the south wall. Starting with Down led to the west wall.

For each image, run the following recordings separately. The
[reload](README.md#reload-a-cartridge-save-on-a-fresh-board) starts
a fresh board with the committed save before field 11701. Both
recordings supply identical input from that point on.

~~~sh
build/replays/omega-program --gameplay build/routes
build/genesis/omega-program --series 100 15000 game.zip build/save.ppm 288000000 --reload 11701 --tape build/routes/academy-save-15000.pad
build/genesis/omega-program --series 100 15000 game.zip build/skip.ppm 288000000 --reload 11701 --tape build/routes/academy-skip-15000.pad
~~~

Both recordings walk into the hallway by the bookshelves. Save
presses Start at 11010 and C at 11350, 11470 and 11590 to write
slot one. Skip leaves the controller released. All 14 runs copied
8192 bytes. At 12200 six builds showed an occupied first slot on
both runs. The August 15 beta only showed it on Save.

After power-on, the first different picture arrived at 12400 in
six pairs and at 12200 on August 15. Each pair still differed at
every subsequent checkpoint through 15000.

At 12600 all seven Save runs had returned to the hallway. Six Skip
runs placed the character between the classroom tables. August 15
instead started the opening story. Walking from 13100 moved the
character away from the restored hallway position. Compare location
before movement to distinguish a manual save from an initial record.
FM, DAC and PSG were active after power-on in every run. Other slots,
later progress and sound fidelity remain untested.

## SMW64 cartridge windows

Super Mario World 64 previously stopped after 248,139 instructions
on an odd word read at `$035FC1`, following 8,227 empty reads.
With the [cartridge windows](../../consoles/genesis/core/SRAM.md#smw64-cartridge)
connected it reached one million instructions at `$6C5C`.
The other 1,702 reports matched. That brings the total to 1,693
files or 1,649 distinct payloads at the limit.

Use export NTSC, P2 released and 288,000,000 instructions. On P1
press Start for six fields every 90 from 300 through 1020.
At 1800 the released control showed two lives. Holding Right from
1350 and adding B when `field % 37 < 6` showed a jump with three
lives. The two-thread fleet matched serial execution on this tape.

Keep the movement tape through 1799, then branch at 1800. At 1980
the released player stood on the ground and the timer read 296.
Holding Left moved the player to the left edge. Holding Right with C
when `field % 45 < 22` scrolled to coins and a large projectile.
Start alone on 1800–1805 kept the player in the air with 299 on the
timer.

For a button comparison hold Right from 1350. At 2050 Right alone
and Right with A showed one life. Adding B or B and C instead showed
two. With C alone added, the camera had scrolled to the large
projectile. For each added button press when `field % 45 < 22`.

At 4200 the original control and Right with short B pulses had
returned to the title. Right alone and Right with B when
`field % 49 < 18` both showed a castle scene with five lives.
Treat that scene as a possible demo. All 15 runs reported FM and
DAC activity, no active PSG samples and zero unmapped Z80 accesses.
Level completion and audio fidelity remain open. The four 6000-field
anchors retained their pictures and sound counters.

## Realtec startup and bank selection

Four images already reached one million instructions with the linear
mapping. [Starting from the final 8 KiB](../../consoles/genesis/core/SRAM.md#realtec-cartridges)
changed those four reports and preserved the other 1,699 exactly.
The total remains 1,693 files and 1,649 distinct payloads at the
limit. Longer runs exposed the difference.

Use export NTSC, 288,000,000 instructions and P2 released. Press
Start on P1 for six fields every 90 from 300 through 1020. At 1800
compare that control with holding Right from 1350 and adding B when
`field % 37 < 6`. The inputs for each branch matched across builds.

| Cartridge | Earlier result on both tapes | With the startup ROM |
| --- | --- | --- |
| Earth Defense | Stationary ship | The movement tape moved the ship to the right edge. |
| Funny World & Balloon Boy | Stopped on `$0AC6` at `$275C` | Balloon Boy moved from the center to the right. |
| Mallet Legend's Whac-a-Critter | Read fault at `$5B1F22` | Both runs reached the title. |
| Tom Clown | Stopped on `$0AC6` at `$D94` | The seesaw moved to the right edge. |

For the checks below use the same opening Start presses. Replace
the movement branch with the listed inputs. Unless specified, all
other buttons are released.

* For Earth Defense and Balloon Boy, from 1170 hold Right when
  `field % 240 < 120` and Left otherwise. Add A when `field % 12 < 6`.
  Earth Defense scored 3,900 by 3600 while the control showed
  Continue. Balloon Boy scored 9,000 by 2700.
* To select Funny World press Down on 220–229 before the first
  Start. From 1350 alternate Right and Left using
  `field % 300 < 150` for Right. Add B when `field % 18 < 8`.
  The score reached 500 at 1800 and 3,000 at 3600. The control
  with just Down and the opening Start presses scored zero.
* In Whac-a-Critter press A for six fields every 120 from 1200
  through 2160. The screen still showed the title at 2400.
  From 2400 select a direction every 12 fields using
  `(field / 12) % 9` with integer division. In order from index
  zero use Up-Left, Up, Up-Right, Left, neutral, Right, Down-Left,
  Down and Down-Right. Add A when `field % 12 < 5`. At 3600 play
  had begun. At 5100 the hit count was six while releasing all
  buttons from 3600 left it at zero. This uses a three-button pad.
  The optional nine-button [Smash Controller](https://www.sega-16.com/2008/11/mallet-legends-whac-a-critter/)
  remains untested.
* In Tom Clown, from 1170 hold Right when `field % 136 < 68`
  and Left otherwise. At 2700 three balloons had disappeared and
  four hearts remained. The control retained all the balloons and
  showed three hearts. Both the control and the 300-field movement
  cycle with B from the Funny World check showed Game Over at 3600.

The 42 new captures all completed with zero unmapped Z80 transfers.
The four no-input checks of the two-game selector through field 1200
were silent. The other 38 runs had FM activity, 12 also had PSG
activity and none had DAC activity. Audio fidelity and later stages
remain unverified. The two-thread fleet matched serial execution for
all four movement tapes at 1800. The four 6000-field regression
anchors retained their pictures and sound counters.

## Ya Se Chuan Shuo and Wu Kong Wai Zhuan

Ya Se Chuan Shuo (`095B9A15`) stopped after 979,266 instructions on
NTSC. The Z80 read bank `$400000` through `$8000` before the MC68000
called the odd address `$1E9701` from `$1E4CC6`. Connecting the
[four cartridge registers](../../consoles/genesis/core/SRAM.md#backup-ram-without-a-header)
alone got it to the limit with FM activity and no unmapped Z80
accesses. With the backup RAM changes as well, this was the only
changed report in the full scan. All 1693 previous limit results
matched exactly.

Use export NTSC, a ceiling of 288 million instructions and a released
second pad. Pulse Start on pad one for six fields every 90 fields
from 300 through the pulse at 1020. Compare releasing the pad with
holding Right and adding B when `field % 37 < 6` from 1350. At 1800
both Ya Se revisions showed the castle and both Wu Kong revisions
showed dialogue. For the three images previously reaching 1800, all
six pictures and reports matched the previous build. Both PAL runs
of `095B9A15` also reached the castle.

For longer runs use the Start pulses and then C when `field % 30 < 6`
starting at 1200. In Wu Kong (`0BD70E54`), switch to Right at 4200.
At 4600 the character had crossed the village while the released
control stayed on the left.

In Ya Se, continue the C pulses through 10999. At 11060, Left and
Down from 11000 each moved the player away from the bedside in the
requested direction. Releasing the pad left the player by the bed.
To reach the next conversation, use these changes at field boundaries.

| First field | Pad one |
| ---: | --- |
| 11000 | Left |
| 11078 | Down |
| 11318 | Right |
| 11358 | Down |
| 11758 | Release directions |

Holding Left or Right instead from 11758 left the same dialogue on
screen at 12200 in `095B9A15`. Right gave the same picture in
`6C097CB1`. C pulses at `field % 30 < 6` from 11758 to 12799 followed
by Right still showed the conversation at 13000.
For a working route, pulse A instead when `field % 30 < 6` from
11758 to 12299. At 12300 the other character had left and the text
box had closed. The same pulses with B left the dialogue open.
Hold Down from 12300 and switch to Right at 12400. Both revisions
showed the same village scene at 12600. Releasing the pad after
the A pulses in `095B9A15` kept the player inside.

All 44 new captures had FM and PSG activity and zero unmapped Z80
accesses. Both Ya Se revisions also used the DAC. The counters
cannot confirm audio fidelity.

After a million instructions on erased RAM, both Ya Se images had
cleared 4096 bytes and both Wu Kong images had cleared 1400 of 8192.
For each image, write markers at `$200001`, `$201001` and the last
odd byte. Export, power up with blank memory, import and reset.
All three markers survived in each case. This checks the board API.
Saving and loading through the games' menus still need testing.

The two-thread fleet matched serial execution for all four movement
tapes at 1800. Sonic, Ristar, Shinobi III and Gunstar Heroes retained
their 6000-field pictures and audio counters.

## Enabling pending video interrupts

All 1703 NTSC files retained their short scan outcomes. Fourteen
reports changed within the 1694 that reached the limit. Neither
Fatal Rewind nor Sesame Street Counting Cafe changed in this scan.
Both first showed the effect in longer replays.

Use a 288 million instruction ceiling, export region and a released
second pad. Pulse Start for six fields every 90 fields from 300
through the pulse at 1020. The movement branch holds Right and adds
B when `field % 37 < 6` from 1350. Compare with releasing the pad.

### Fatal Rewind

On cold boot the game sets the vertical handler pointer at `$FFE03E`,
then clears it in the RAM initialization loop at `$2763C`. Instructions
at `$224B0` and `$224B8` enable horizontal and vertical interrupts in
succession. The [earlier pin sample](../../consoles/genesis/core/video/VDP.md#interrupts)
now lets the CPU take level 4 while the VDP acknowledges level 6.
Previously both regions took level 6 through the cleared pointer
and stopped at `$FFFFFF`.

On PAL both branches previously stopped after 3,837,726 instructions.
Both now reach gameplay. At 1450 compare Left, released, Right and
the movement branch from 1350. The scenery scrolled in opposite
directions, and B added visible shots. At 2100 the released run had
8490 points, Right alone 8480 and movement 9020. All 13 new PAL
captures had FM activity and zero unmapped Z80 accesses. No DAC
or PSG output was detected. Later levels and audio fidelity are open.

At this stage NTSC still failed. The old stop at 3,356,769 instructions moved to
3,357,177. A fresh vertical request arrives during the palette setup
routine at `$2765C` before the new pointer write at `$2B7B8`. Check
elapsed time during the earlier VRAM clear, including data port
waits. Starting the pulses at 90 also stopped on the null handler.
See the [later FIFO retest](#cpu-write-queue).

### Sesame Street Counting Cafe

Both 1800-field NTSC branches changed from one silent color to the
cafe with FM and DAC activity. After the Start pulses leave the pad
released until 1800. Holding Right reached the kitchen at 3000.
Alternating Right when `field % 300 < 150` and Left otherwise
returned to the customer. Pulsing C alone when `field % 60 < 6`
showed a jump at 3200 while the released control stood still.
All 12 new runs had zero unmapped Z80 transfers and six had PSG
activity. Order completion and speech fidelity still need review.

### Regression checks

The 14 changed reports all produced pictures at 1800 with the movement
tape. Twelve matched the previous pictures exactly. Beast Ball showed
play at a different position. The WWF WrestleMania arcade beta changed
from black to character selection. All 14 retained the same active
audio sources. Sonic Crackers still logged 320 unmapped Z80 accesses,
first at `$7F00`. The two-thread fleet matched serial execution for
Sonic Crackers, Tecmo Super Bowl (retail) and Counting Cafe. All four
6000-field anchors retained their pictures and sound counters.

For WWF WrestleMania – The Arcade Game, end the movement branch after
1800. Pulse Start when `field % 60 < 6` from 1840 through 2249. On
the beta, pad one alone stayed at selection. Mirroring those pulses
on pad two reached an empty ring. At 6000 neither releasing both pads
nor using Right and B on pad one from 3300 produced visible fighters.
All beta captures were silent.

On retail, use the Start pulses on pad one only. From 2250 hold Right,
add B when `field % 37 < 6` and A when the remainder is 18–23.
The match was paused at 3300. Replace all buttons with Start from
3320 through 3325 and then resume the pattern. At 3900 the fighters
were in contact. Using only the Start inputs after 1800 left the
fighters apart. Both runs had FM, DAC and PSG activity.

## CPU write queue

The [VDP FIFO](../../consoles/genesis/core/video/VDP.md#cpu-write-queue)
changed 827 short scan reports (799 distinct payloads). All 1703 files
retained their outcomes. The same 1694 files met the instruction limit
and the nine early stops matched exactly. The longer replay sweep is
still in progress. Timing changes can affect files even when the first
million instructions match.

### Fatal Rewind on NTSC

Use the export board, a 288 million instruction ceiling and the same
[Start pulses and movement](#enabling-pending-video-interrupts) as above.
The VRAM clear at `$275D4` now takes 11,090,919 master clocks to reach
`$275EE`. The game installs `$28C04` at `$FFE03E` on line 257. The
following level 6 handler reads that pointer on line 224 of the next
field. Both NTSC tapes now reach play.

* At 1450 compare Left, released, Right and Right plus B from 1350.
  The scenery moves in opposite directions and adding B shows shots.
* At 2100 the released run had 8390 points, Right alone 8380 and
  Right plus B 9000. At 3600 Right alone showed Game Over with 11140
  points. The movement run had returned to the opening text.
* Both 1800-field PAL pictures still matched. All 11 NTSC and five
  PAL captures had FM activity and zero unmapped Z80 accesses. Later
  levels and sound fidelity remain unverified.

### Longer input comparisons

Repeat the [6000-field tapes](README.md#longer-gameplay-checks). Fork
each at 5401 with both controllers released. All four movement runs
still had FM, DAC and PSG activity and zero unmapped Z80 transfers.
Audio counters changed on all four.

| Game | Continued input | Released from 5401 |
| --- | --- | --- |
| Sonic | Green Hill loop, 25 rings instead of 24 | Standing further left with 25 rings |
| Ristar | Holding the ledge | Still at the ledge |
| Shinobi III | Cave, 4900 points instead of forest, 4500 | Forest, 4700 points |
| Gunstar Heroes | Previous picture matched, 73 vitality | Near the edge, 68 vitality |

Ristar also stayed at the ledge with Left alone. Holding Left and
pulsing C when `field % 60 < 20` from 5401 returned the player to
the left edge. At 1800 compare the original movement tape, switching
to Left at 1600 and releasing after the Start pulses. The player was
at the wall, at the left edge and near the starting flowers respectively.

At 1800, two-thread and serial results agreed for Fatal Rewind, Double
Clutch, Soldiers of Fortune, Counting Cafe, Beast Ball, Ya Se Chuan
Shuo and the WWF arcade beta. Comparing the movement tape to the
previous build, Beast Ball still showed play at a different position
and Ya Se still showed the scrolling introduction. Counting Cafe,
the WWF beta, Double Clutch and Soldiers of Fortune kept their pictures.

### Single-color follow-up

Double Clutch showed one color at 1800 with movement on both builds.
At 2700 and 3600 a car was on the track. Releasing after Start
kept the driver selection screen at 2700. Soldiers of Fortune showed
different mercenary selections with and without movement, with no
confirmed mission start.

Of 15 files with a single-color capture at 1800 on an earlier build,
eight had multicolor pictures on the affected tapes at 2700. Along
with Double Clutch these were both Addams Family revisions, B.O.B.,
Beauty and the Beast – Roar of the Beast, Blades of Vengeance, The
Death and Return of Superman and ESWAT Rev A. At 2700 movement took
both Addams Family players from the doorway to the right and changed
cash from zero to 700. B.O.B., Blades of Vengeance and Superman
showed play while their released controls showed introductions.

Dune showed black at 2700 with movement on both builds. At 4200 the
cursor, credits and map appeared over a mostly black area. The
[return trip](#returning-to-the-base-in-dune) located the terrain.
The [Demolition Man beta](#revision-one-replays)
stayed solid red and silent at 4200 despite a matching header
checksum. Sonic Jam 6 and the four
Sonic Classic Collection images remained single-color and silent on
both 2700-field tapes. See the [collection follow-up](#jenesisds-collection-replays).

## jEnesisDS collection replays

The four Sonic Classic Collection images use an
[alternate branch encoding](https://gbatemp.net/threads/sonic-classic-collection-dumps-and-opcode-fixes.565585/).
Stepping the native board from power until the first line A or F
instruction gave the addresses below. At each address the retail
counterpart contains the corresponding branch. Across aligned words
there are 14 such substitutions in Sonic & Knuckles, 23 in Sonic 2
Rev A and 68 in Sonic 3. The Sonic 1 images differ substantially
elsewhere. These comparisons do not establish identical revisions.

| Collection image | First PC | Native word | Retail word | Movement at field 3600 |
| --- | --- | --- | --- | --- |
| Sonic & Knuckles | `$1368` | `$A6F6` | `$66F6` | Inside a loop with four rings |
| Sonic 1 | `$107E` | `$A6F6` | `$66F6` | 200 points and two lives left |
| Sonic 2 Rev A | `$033C` | `$F4FA` | `$64FA` | 300 points and 12 rings |
| Sonic 3 | `$15F2` | `$A6F6` | `$66F6` | Past the plane introduction with 300 points and 16 rings |

Use [`--jenesis`](README.md#jenesisds-branch-encoding), export NTSC,
288,000,000 instructions and P2 released. With the standard six-field
Start presses every 90 fields from 300 through 1025, both branches
were paused. Their pictures and active sound counts held steady from
2700 to 4500. Add Start at 1110–1115 to both tapes. From 1350 compare
release with Right, adding B when the one-based field modulo 37 is
less than six. Inspect at 2100 and 3600. All four released players
remained at the start with zero rings and zero score. The movement
runs showed scrolling, FM, DAC and PSG activity and no unmapped Z80
accesses. Switching Right to Left at 3000 while keeping the B pulses
changed all four pictures at 3600. Sonic & Knuckles had five rings
and 100 points, Sonic 1 was back by the flowers, Sonic 2 had 400
points near spikes and Sonic 3 was back by the waterfall. Sound
fidelity, later levels and save persistence remain unverified.

These are software compatibility results only. Native mode still gave
four black, silent captures at 2700. All 1,703 native first-million
reports matched the FIFO build, with 1,694 reaching the limit
(1,650 of 1,659 distinct payloads). The four retail anchor pictures
and sound counters matched at 6000.

## Revision one replays

The Demolition Man USA/Europe beta reads `$A10001` at `$19A044`,
masks the low two bits and indexes a table containing `JUxE`.
Revision zero selects J. Its header lists only U. A failed match
sets the red palette and loops at `$19A090`, waiting for the video
counter each field. This still reaches the instruction limit.
[Revision one](../../consoles/genesis/PROVENANCE.md#revision-one-io)
selects U with the same export NTSC region and input image.

Use `--rev1`, export NTSC, P2 released and 288,000,000 instructions.
Both beta and retail showed a dark four-color picture at 1800 and
3600 with the standard Start pulses. Instead leave P1 released until
the title animation at 2100. Press Start at 2250–2255 and 2430–2435.

* Keep P1 released after Start. The player remained at the opening
  position at 4200.
* Hold Right from 2700 with B whenever the one-based field modulo
  37 is below six. At 3450 the player was airborne between rooftops.
  At 4200 the view had scrolled to a health pickup.
* On a third run switch Right to Left at 3720 and continue the same
  B pulses. At 4200 the player was back at the previous building.

The beta and retail pictures matched byte for byte on each of those
comparisons. All three branches had active FM, DAC and PSG samples
and zero unmapped Z80 accesses. On revision zero retail kept its
movement picture at 4200 and the beta still showed silent red.
Later levels and audio fidelity remain unverified.

Revision zero remains the default. Its 1,703 first-million reports
matched the previous build, as did the four retail anchor pictures
and sound counters at 6000. Revision one reached the limit for 1,657
files (1,614 distinct payloads). The nine default stops persisted.
Another 37 files accessed locked video ports, with 34 writes and
two reads at `$C00004` and one read at `$C00008`. These are results
from direct cartridge reset without boot firmware. Do not infer
physical console compatibility from the extra stops.

With the same 6000-field anchor tapes on revision one, Sonic, Ristar
and Gunstar Heroes kept their pictures. Shinobi III was in the cave
on both revisions with two lives, scoring 4700 on revision one and
4900 on revision zero. All four had active FM, DAC and PSG with zero
unmapped Z80 accesses. The cause of the Shinobi III divergence is open.

## Explicit lane replays

Both [lane options](README.md#explicit-byte-lane-layouts) use only
the selected image. Run the whole export NTSC inventory with each
option separately using `--batch 1000000`. Each accepted one file
and returned error 3 for the other 1,702. The two accepted images
have different raw hashes from retail. Independently reordering
their bytes produced exact retail matches in both cases. The
first-million reports matched retail after removing the mode labels.
Treat the two files as alternate layouts in this comparison. Their
beta labels alone do not establish distinct program revisions.

The default scan retained all 1,703 previous reports, with 1,694
files reaching the limit. Explicitly choosing the verified layout
for each of these two files brings that to 1,696. Both map to
programs already in the library. The four default retail anchors
kept their pictures and sound counters at 6000 fields.

* **Mortal Kombat (World) (Beta)** calls `$1FAEDA` from `$CE2`.
  The raw image encounters an odd word access on the first instruction
  there. Its first MiB matches the World release. In the second MiB
  the first 512 KiB hold odd bytes and the last 512 KiB hold even
  bytes. With `--md-tail` the checksum changes from `$2262` to
  the stored `$4B3A`.
* **Phantasy Star IV, November 7 beta** uses the
  [grouped lanes](#phantasy-star-iv-layout-check) in all three MiB.
  With `--block16` the checksum changes from `$89A0` to the stored
  `$05CB`. Compare against the US release with no format flag.

### Controller checks after lane conversion

Use export NTSC with 288,000,000 instructions and P2 released. Keep
P1 released outside the intervals below. Compare each tape against
the corresponding retail image in default mode.

For Mortal Kombat, the initial movement test showed two computer
players with both Start prompts visible at 2180. To start a match,
press Start for six fields every 90 fields from 300 through 1020.
Add six-field Start presses at 1840, 2200 and 2540. Press B at
2780–2785. From 3350, compare release with holding Right and adding
A when the one-based field modulo 24 is below six.
At 4100, Kano had 2000 points on the movement tape and zero on
release. Sonya still showed the P2 Start prompt. At 5150 both had
lost, with eight and four seconds respectively on the continue
countdown. Switching Right to Left at 4100 while keeping the A
pulses left Kano on the opposite side at 5150. All three paths
matched retail with active FM and DAC, no active PSG samples and
zero unmapped Z80 accesses.

For Phantasy Star IV, reuse the
[room and hallway tapes](#sample-and-retail-controller-checks).
At 9800 the three runs showed the party between the tables, at
the west wall and at the south wall. The hallway branch reached
the adjoining room with bookshelves at 11000. All four had FM,
DAC and PSG activity with no unmapped Z80 accesses. The pictures
and execution reports matched retail after removing the format label.
These tests leave combat, saves and audio fidelity open.

### Two unresolved address errors

In **Jurassic Park – Rampage Edition, June 22 beta**, `$6790` calls
`$1F59B6` and `$1F59C0` attempts a long read at `$C0003F`.
Compare against the June 30 beta at a displacement of `$4758`.
From `$1F3836` through `$1F55FF` the even bytes match those one
word farther ahead in the later image while the odd bytes remain
aligned. Earlier parts alternate between aligned, shifted and
unmatched runs. Shifting the even lane back by a word at the
final routine exposes plausible instruction boundaries. The full
image order is unknown. No correction was applied.

In **NFL '95, August 17 Alt 1**, `$267C` calls `$2032EC` outside
the 2 MiB image. The ROM mirror supplies code at `$32EC`. A register
restore advances the stack past the return address, then RTS at
`$203300` takes the odd argument `$1BBA69` as its destination.
The other August 17 build calls `$1F3EB0` instead. Its first 24
bytes at that address have no exact match in Alt 1. Check for a
complete capture or evidence of a development mapping.

## 64 KiB bank replays

Tenchi o Kurau III – Sangoku Gaiden already reached the first
million instructions. On both 1800-field tapes the previous build
stopped at `$FFC034` on `$00D7` after 4,279,621 instructions and
744 writes to the empty expansion window.

The startup code writes four bytes at `$47566F`, `$43452F`,
`$484322` and `$453D56`. Later `$4C800` copies a routine into RAM
at `$FFC000`. It writes `$D7` to the
[64 KiB selector](../../consoles/genesis/core/SRAM.md#64-kib-page-selector)
and calls `$4C800` again. With linear ROM that reenters the copy
routine until the stack collides with code. With page seven selected
the call reaches `$7C800`, returns to RAM and the zero write restores
the linear map. The cartridge and processor code are unchanged.

Use export NTSC, a limit of 288,000,000 instructions and P2 released.
Press P1 Start for six fields every 90 from 300 through 1020. Compare
release with Right from 1350, adding B when the one-based field
modulo 37 is below six. Both reached a fight. At 1800 the moving
player had crossed the stage and the opponent was down. At 3600
the fighters were on opposite sides compared with the released run.

For a later control check use the same Start presses and no other
input through 3279. At 3280 hold Right, Left or Up through 3310.
Right moved the blue fighter into the opponent's attack. Left
kept him near the edge. Up showed him airborne. The timer read 62
in all three runs. In another branch, leave P1 released after
Start and press P2 Start only on 1500–1505. At 3310 the fight
was paused with 92 on the clock.

On the movement tape the timer reached 09 by field 6600. Keep
the movement inputs through 7949, then replace them with Up
through 7980. The blue fighter was airborne in the next round
with 88 on the clock and a round marker on the left.

The Left and Up WAVs each contained 2,942,353 stereo frames.
Their first differing frame was at zero-based index 2,920,011,
after the input change. Both channels had signal and neither
reached the signed 16-bit limits. The probes recorded FM and DAC
activity, no PSG activity and no unmapped Z80 accesses. This does
not establish sound fidelity.

The first-million reports matched the previous build on all 1,703
files. The four 6000-field anchor pictures and sound counters also
matched. The failure was only visible on the longer controller runs.

## Channel 3 and Micro Machines (USA)

Use export NTSC, a 288,000,000 instruction limit and P2 released.
With the [standard movement tape](#controller-comparisons) at 1800,
the first rejected write was `$80` to YM register `$27`. The game
selected [CSM](../../consoles/genesis/core/audio/YM2612.md#automatic-channel-3-keys)
with both timers stopped. The probe now reports 438,493 accepted YM
data writes, up from 438,184, and zero unmapped Z80 transfers. The
manual key count stayed at 377. No automatic key edges were recorded
at this checkpoint. Synthetic tests exercise the loaded timer case.

The same comparison in Air Buster, Akira, both Chakan releases,
Dick Vitale's College Hoops, Jurassic Park (June 1993 beta) and
Marsupilami kept the same picture and zero unmapped transfers.
All 1,703 first-million reports matched. The 6000-field pictures and
sound counters also matched for Sonic, Ristar, Shinobi III and
Gunstar Heroes.

### Speedboat race

The menu inputs for the [two later games](#micro-machines-race-replays)
left the original at Select Game at 4200, even with B or B and Right.
Use these inputs instead. Fields are one-based and inclusive.

1. Press Start for six fields every 90 from 300 through 1020.
2. Hold Left on 1180–2360. Add Start on 1540–1560, A on 1730–1750,
   B on 1920–1940 and C on 2110–2130. At 2360 this showed Challenge
   driver selection. Holding Right instead showed Head to Head.
   Omitting the direction left the game at Select Game.
3. Press B for ten fields every 100 from 2400 through 3300.
4. From 3800 hold B alone, B with Left or B with Right. At 3950
   the orange boat was pointing up, left of vertical or right of
   vertical respectively. The inputs match through 3799.

For a longer branch start holding B at 3400 instead. At 4600 the boat
had moved up to the ladder. With both pads released it remained below
the ladder. The B replay kept its picture and 68000 retirement count
across the change. All 1,847 formerly rejected writes were accepted.

**Before the [bus timing change](#sound-bus-transfer-time)** both 4600-field WAVs have 4,089,071
stereo pairs. The first difference is at zero-based pair 226,873.
Neither reaches the signed 16-bit limits. Both go silent after pair
3,044,392, leaving 19.6 seconds of zeros. At 5650 the FM and DAC
activity totals still matched 4600 despite additional YM writes.
The sound CPU retirement count fell from 448 to 446 between those
captures.

### Sound bus transfer time

Repeat the [speedboat race](#speedboat-race) with B from field 3400.
In the race interrupt handler at `$6CAC` the 68000 checks whether
the Z80 cleared the command at `$A00007`. If the previous command
is still pending it calls `$698C` to upload 8192 bytes and reset the
sound processor. A [one-clock wait](../../consoles/genesis/PROVENANCE.md#sound-bus)
for each granted 68000 transfer adds 8192 clocks to the upload alone.

The first Z80 return at `$0289` reads through the RAM mirror at
`$2000` and enters the bank window at `$C3F3`. Both traces later
show a halted Z80 at reset. On the earlier build the program then
reloaded repeatedly before the command completed. Count reset
assertions from the first race driver upload through field 4600.
The instrumented runs matched their respective release builds in
picture, CPU retirement counts and sound counters.

| B held, field 4600 | Before | With wait |
| --- | ---: | ---: |
| Reset assertions since race upload | 589 | 3 |
| Z80 instructions since last reset | 448 | 7,130,334 |
| Last nonzero stereo pair, zero-based | 3,044,392 | 4,089,070 |
| Active pairs in the final 1,044,678 | 0 | 1,030,425 |

The longest silence in that final interval was 5260 pairs, about
99 ms. Holding B produced 3,774,063 active FM pairs by 4600 and
4,706,765 by 5650. Releasing both pads after the menu pulses gave
1,043,983 active stereo pairs in the same final interval at 4600.
With B the boat passed the ladder into open water. With no throttle
it was still beside the ladder. The three steering branches from
3800 again gave distinct positions and headings at 3950.

For a local comparison the same B replay in [Genesis Plus GX](https://github.com/libretro/Genesis-Plus-GX/tree/5d0164bc3f6795c84bc1f0035554743d14604acc)
retained audio at 4600. Its [opcode reads](https://github.com/libretro/Genesis-Plus-GX/blob/5d0164bc3f6795c84bc1f0035554743d14604acc/core/z80/z80.c#L141-L142)
use a [RAM mirror](https://github.com/libretro/Genesis-Plus-GX/blob/5d0164bc3f6795c84bc1f0035554743d14604acc/core/genesis.c#L144-L150)
even above `$7FFF`. A second comparison routing opcode and argument
reads above `$3FFF` through its data bus also recovered after resets.
Nostalgia retains banked instruction fetches. The transient resets
and sound fidelity need a physical reference.

All 1,703 export NTSC inputs kept their first-million stop categories.
Timing or execution reports changed for 1,656 of them. The two
[explicit lane layouts](#explicit-lane-replays) still matched their
retail counterparts. The [sixteen NFL builds](#assigning-a-controller)
retained distinct pictures on each short Left and Right pair.
At 6000 Sonic, Ristar and Gunstar Heroes kept identical pictures.
Shinobi III showed 4650 points in the cave instead of 4900. Extending
the same tape with Left or Right for fields 6001–6080 moved the player
back to the woods or farther into the cave. All four games had FM,
DAC and PSG activity and zero unmapped Z80 transfers. Their sound
counters changed with timing.

## Returning to the base in Dune

Use the same NTSC settings and the standard movement tape through
4200. Release both pads afterward unless specified. At 4480 the view
was still at the eastern edge. Holding Left on 4201–4480 scrolled
past the base to the other side. Holding Left only on 4201–4350
showed the construction yard surrounded by terrain, with 990 credits.
The dark area follows the view into unexplored ground.

From the yard, press A on 4481–4495 and 4600–4605. At 4800 the
construction panel was open. Press Down on 4801–4806, Right on
4850–4855 and A on 4900–4905. Credits fell to 917 at 5100 and
674 at 5700, with a placement outline over the yard. Press Right
on 5701–5718 and A on 5800–5809. At 6060 the new building stood
beside the yard. Extending Right through 5737 instead left a
striped placement outline. FM, DAC and PSG were active.

## Aero the Acro-Bat (USA)

The single-color movement capture at 1800 cleared to the title at
2700. For a separate first-level replay use the standard Start pulses
only, then Start on 2701–2706 and 2950–2955. Hold Right from 3150
through 3800, adding C when `field % 71 < 20`. At 3840, holding Left
from 3801 moved Aero away from the spikes compared with releasing.

Continue Left through 3859, then hold Right through 4430, adding B
when `field % 69 < 35`. At 4460 the score was 100. Holding Left
from 4431 put Aero on the opposite side of the ladder compared with
releasing. Both runs had FM and DAC activity. The Left run kept its
picture on the CSM build.

## NFL '95 development cartridges

Sixteen builds need [larger backup RAM](../../consoles/genesis/core/SRAM.md#development-cartridges-with-large-saves).
All reached the first million both before and after the change. The
[two 1800-field tapes](#controller-comparisons) exposed later failures.
Each cell below counts completed runs out of 32, two per image.

| Mapping | Completed runs | Builds completing both |
| --- | ---: | ---: |
| Previous header detection | 2 | 1 |
| 32 KiB on all sixteen | 20 | 10 |
| Nine 32 KiB and seven 64 KiB | 32 | 16 |

The first group wrote packed roster numbers to an unpopulated or
mirrored save range. In the August 10 image the resulting name
copy at `$F34E` ran to `$800000`. On the August 30 through September 5
builds the 32 KiB trial still left a second player array in ROM
mirrors. In the September 1 build the loop at `$23EC2` read the last
byte of each record to decide whether to exclude a player. The
subsequent lookup read the longword four bytes before the roster
table at `$326F0`. With the second bank present the program made
4,428 writes and 216 reads there, all on odd addresses.

For each of the sixteen movement runs a local diagnostic exported
the full save buffer after field 1800. It differed from erased RAM.
Import into a fresh board, reset, then export again. All sixteen
matched byte for byte. Saving and resuming a season in the game
remains unverified. Previously captured 8 KiB buffers are too short
for the new mapping.

### Assigning a controller

The Controllers screen initially benches P1. Use export NTSC, a
288,000,000 instruction limit, P2 released and these P1 inputs.
Hold Start for six fields at every listed start. The two intervals
in the Start column give pulse starts every 90 fields, inclusive.
Add Left on the indicated fields to join the visiting team. From
1180 press B whenever `field % 53 < 9`. Replace B with continuous
Left or Right during the last interval and capture its final field.

| Revision in 1994 | Start pulses | Join with Left | Compare Left and Right |
| --- | --- | --- | --- |
| August 10, both August 12, August 17 regular, August 22 | 300 and 570–1020 | 481–496 | 1701–1800 |
| August 30 and 31 | 300 and 570–840 | 481–496 | 1701–1800 |
| September 1 | 300–390 and 660–930 | 571–586 | 1901–2010 |
| September 2, 4 and both September 5 | 300–480 and 750–840 | 661–676 | 1901–2010 |
| September 6–9 | 300–570 and 840–930 | 751–766 | 1901–2010 |

All sixteen pairs changed the picture after an identical prefix.
The kick target moved across the field on September 1, 4 and 7–9.
The other runs showed the marked player or the play moving to
different positions. All had active FM and DAC and zero unmapped
Z80 transfers.

For a longer comparison use the same Start and join inputs, keep
the B pattern through 1919 and omit the short direction test. From
1920 through 3450 take the field number modulo 83. Hold A on 0–8,
C on 30–38 and B on 60–68. Compare Left and Right on 3451–3540.
In the August 10 replay the ball carrier ran to opposite sides.
The September 2 game showed a seven-yard completion with different
player positions. September 9 showed a tackle summary on Left and
defensive play selection on Right. All 32 runs reached field 3540
with active FM and DAC and zero unmapped Z80 transfers. Nine of the
sixteen pairs had different final pictures. The other seven give
no independent evidence of control at that point.

The two September 11 images and retail kept their pictures and
reports on both standard tapes. All 1,703 short scan reports matched,
as did the 6000-field pictures and sound counters for the four
regression games. This does not establish audio fidelity.

The August 1 and 5 builds originally failed with player input, respectively
at `$DC42` copying a name and at `$102` executing header bytes. Neither
used the same save window. See the [retest](#relocated-sports-saves). The
[August 17 Alt 1 call](#two-unresolved-address-errors) is also unresolved.

### Replaying the development cartridges

Use the [generated recordings](README.md#generate-the-regression-tapes)
from `--gameplay`. Each row of the [controller table](#assigning-a-controller)
uses the date of its first build. In order, the names start with
`nfl-aug10`, `nfl-aug30`, `nfl-sep01`, `nfl-sep02` and `nfl-sep06`.
For example, compare `nfl-aug10-left-1800.pad` and
`nfl-aug10-right-1800.pad` for the August 22 kickoff.
Keep the August 17 Alt 1 [address error](#two-unresolved-address-errors)
separate from the regular build below.

The following runs used the [mixed-width probe](https://github.com/CathedralOS/Nostalgia/pull/711)
on export NTSC revision zero. For the 5760 pair, continue the
83-field button pattern through field 5751. Leave horizontal input
neutral after joining until 5221, then steer through 5760. Each
comparison starts from reset.

| Fields | Interval | First steering difference | Any picture difference | Final picture difference |
| --- | ---: | ---: | ---: | ---: |
| August 1800, September 2010 | 30 | 1701 or 1901 | 16/16 | 16/16 |
| 3540 | 30 | 3451 | 7/16 | 7/16 |
| 5760 | 60 | 5221 | 15/16 | 14/16 |

The 3540 recordings match the archived input bytes. The earlier
nine final differences changed to seven. August 22, September 2,
September 5 Alt 1, September 7 and September 9 lost the difference.
August 30, September 1 and September 6 gained one. Separate September 2
`--frame 3540` runs reproduced the new matching picture and CPU
and sound counters. Sharing the prefix does not explain that change.

In the longer run, August 10 showed the ball carrier on opposite
sides of the field. September 8 showed a tackle summary on Left
while play continued on Right. September 2 differed only at 5340
during a tackle. Check multiple fields before inferring control.
All 96 branches had varying mixed output, active FM and DAC and
no unmapped Z80 accesses. Season saves and sound fidelity remain open.

#### August 17 stall

On the regular August 17 beta both 5760 streams stopped changing
after 3420. The Z80 interrupt count stayed at 3370 from 3540
through 5760. PSG output still varied. The CPU kept retiring
instructions while the play stayed frozen.

In a local diagnostic at field 3360, A6 held the VDP control port
`$C00004`. At 3420, 3540 and 5760 A6 held work RAM `$FFFFA4`.
The loop at `$2A7E` reads through A6 and tests bit 1 of the word.
The low word of D1 was `$0083` and the VDP had no pending fill or
transfer. Reproduce the loop with the 5760 Left tape and instruction
limits 31160402, 31160403 and 61131739. The stops are `$2A80`,
`$2A84` and `$2A7E`. The cause of the register change remains open.

To test another play, use `nfl-return-aug10` on August 17 or
`nfl-return-sep02` on September 2, with the same 5760 length and
60-field interval. Both add Right from 2461 through 2760 on the
common path. The direction comparison still begins at 5221.

* August 17 advanced beyond the frozen play. The two runs diverged
  at 5280 during a pass and matched again at 5580. Both returned
  to the field after play selection. The Z80 took 5756 interrupts.
* September 2 differed at every checkpoint from 5400 to 5760.
  At 5640 Left was between plays and Right showed the run summary.

The earlier input still triggers the stall. Keep both recordings.

## Truncated split dump

The file labelled **Beavis and Butt-Head (USA) (Beta)** reaches the
first million. Both [1800-field tapes](#controller-comparisons) stop
at PC `$1E4EE`. A tile transfer reads 2,097,152 words starting at
`$400000` before faulting at `$800000`. The first 512 KiB of this
2 MiB image match retail exactly. The stored checksum is `$A728`
on both. The computed sums are `$0FF3` for this file and `$A728`
for retail.

To reproduce the layout check, take each 16 KiB block of each
image and concatenate its odd bytes followed by its even bytes.
This reverses the [SMD decoder](../../media/cartridges/genesis_image.omg).
The resulting stream for the beta label has three embedded 512-byte
headers. Offsets below are relative to the stream before removal.

| Offset | First three bytes | Bytes at header offsets 8–10 |
| --- | --- | --- |
| `$080000` | `20 03 40` | `AA BB 06` |
| `$100200` | `20 03 40` | `AA BB 06` |
| `$180400` | `20 03 00` | `AA BB 06` |

Skipping those headers leaves exactly the first 2,095,616 bytes
of the retail stream. The missing 1,536 bytes belong to the even
lane of the final block. Of 1,703 inputs only this one had the
signature in the odd lane at a 256 KiB boundary past the start.
Keep the original payload and failure in the inventory. Classify
it as incomplete and leave the missing bytes unknown.

### Retail control

Retail showed the same title screen at field 1800 on both tapes.
With P2 released, pulse P1 Start for six fields every 90 fields
from 300 through 1020 and again from 1820 through 2540, inclusive.
Hold Right from 2650. The pair moved from the living room to the
bedroom by field 3160. At 4000 either continue Right or switch to
Left. At 4080 the Left run put both characters at the left edge of
the room. The Right run left them beside the bed. Both had FM and
DAC activity and zero unmapped Z80 transfers. Later objectives
and sound fidelity remain unverified.

## Periodic bus waits and Pac-Man 2

On Pac-Man 2 – The New Adventures (USA), release P2. Press P1 Start
for six fields beginning every 90 fields from 300 through 1020 and
every 150 from 2250 through 2700. On 2800–3199 hold Right and add B
when `field % 53 < 7`. From 3200 hold Left or Right alone. At 3300
the crosshair reached opposite edges of Village Way.

Previously the sound driver cleared its command queue at `$501C4`
during field 947. The first clear ran at master tick `$BAEE5` and
the last at `$BB1E7`. VINT intervened before `$501D4` could install
the empty markers. The interrupt handler read zero commands and
`$4F764` set the pause byte at `$FFC014`. The driver skipped channel
updates even while the Z80 kept polling the timer. With
[periodic bus waits](../../consoles/genesis/PROVENANCE.md#periodic-bus-waits)
the first clear ran after VINT at `$C9552`.

On the Right tape, FM key-ons since sound reset went from zero to 167
at 3300. Of the last 532,670 stereo pairs, 530,313 had a nonzero
sample, up from zero. For a longer check take the Left branch through
3300. Keep holding Left on 3301–4049 with B when `field % 60 < 10`
and C when `field % 150 < 10`. Switch to Left or Right alone on
4050–4200. The view scrolled to the house and the crosshair again
reached opposite edges. Both branches had 371 key-ons and 10,926
DAC writes. Puzzle progression and audio fidelity remain unverified.

The [Micro Machines speedboat](#sound-bus-transfer-time) now writes
`$08` to [YM2612 register `$21`](../../consoles/genesis/core/audio/YM2612.md#sound-limits).
Modeling phase reset cleared the one rejected write in the throttle
replay. The last ten seconds at 4600 had 530,956 active stereo pairs
out of 532,670. Steering still changed the picture at 3950 and the
race reached 5650 with FM activity and zero unmapped Z80 transfers.

All 1,703 first-million reports changed with the clock adjustment.
The same 1,694 reached the limit and the nine early stops kept their
categories. Both [explicit lane replays](#explicit-lane-replays)
still matched retail and the sixteen short NFL Left and Right pairs
still produced different pictures.

All four [6000-field movement tapes](README.md#longer-gameplay-checks)
changed picture. Each had active FM, DAC and PSG and zero unmapped
Z80 transfers. For the following checks keep P2 released.

| Game | Field 6000 | Follow-up |
| --- | --- | --- |
| Sonic | Green Hill loop, 28 rings | Left or Right alone on 6001–6080 moved to opposite sides of the loop |
| Ristar | At the ledge | Left or Right alone to 6080 gave the same picture. Add C when `field % 60 < 20` on 6001–6240 to reach the left edge or stay at the wall |
| Shinobi III | Forest, 3700 points, previously cave with 4650 | Left or Right alone on 6001–6080 scrolled to different sections of the woods |
| Gunstar Heroes | Defeat, previously still fighting | Release input after 6000. At 6080 the game asked to continue. Start on 6100–6105 restored play by 6400 while the control stayed at the prompt. Holding B with Left or Right on 6401–6530 kept the player near the start or advanced to the first enemies |

The earlier cave and combat outcomes remain replay differences.
These checks establish continued control. They leave the accuracy
of the changed timing and audio open.

## NHL All-Star Hockey 95

Use the existing `--gameplay` pair `seaquest-left-6000.pad` and
`seaquest-right-6000.pad` with `--pairs 120` and `--review 120`.
Retail and all 15 USA betas (September 14 to December 1, 1994,
including December 1 Alt 1) reached the ice. In retail the setup
screen showed Vancouver under computer control and New York under
P1. After the scouting report and faceoff the game clock ran.

The September 14, September 29, October 1, October 21 and November 7
betas previously stopped writing `$74C0` to `$C00004` at fields 1963,
2448, 2448, 2448 and 2453 respectively. This completed an external
[DMA command](../../consoles/genesis/core/video/VDP.md#memory-dma)
for 64 words from work RAM with no writable destination. All five
now continue through the faceoff. All 50 sampled pictures per branch
matched the earlier runs for the other 11 builds.

P1 first changes direction at 4300. All 16 pairs matched through
4200 and diverged at 4320. Skaters and scrolling changed with the
input. Thirteen pairs differed at every sample through 6000. October 1,
October 21 and November 29 differed at 14 of 15. Some branches reached
fights or goals. The November 28 Right branch ended on a blank picture
after visible play at 5880. All 32 branches had FM and DAC activity,
varying PCM at 6000 and zero unmapped Z80 accesses.

Continue the Right branch with `rink-left-9600.pad` and
`rink-right-9600.pad` at the same interval. The November 28 build
showed a faceoff again at 6120. The two tapes first differ at 7300.
Eleven builds diverged on the ice at 7320, September 29, November 28,
November 29 and retail at 7440, and November 21 at 7560. From that
point every sampled pair differed through 9600. All 32 branches
had changing pictures and varying PCM at 9600, active FM and DAC,
and zero unmapped Z80 accesses. Full games, other controllers and
sound quality still need checking.

## World Championship Soccer II

### Controller replays for all 20 USA builds

Generate the pairs with `--gameplay`. Append `-left-FIELDS.pad` and
`-right-FIELDS.pad` to each stem using the field count in that column.
Use interval 80 for both `--pairs` and `--review` when testing P1.
Repeat with the P2 pair at interval 50. P2 comparisons continue the
P1 Left run with P1 released. Dates refer to 1994.

| Builds | P1 stem | Fields | P2 stem | Fields |
| --- | --- | ---: | --- | ---: |
| January, February 22 and 23 | `kick-early` | 4320 | `kick-early-p2` | 5400 |
| February 28 through March 4, including March 3 Alt 1 | `kick-late` | 4720 | `kick-late-p2` | 5800 |
| March 9 through March 30 including both Alt 1 builds, plus retail | `kick` | 4320 | `kick-p2` | 5400 |

For the first three builds, use B at 1060 to enter team selection.
After selecting Sweden and Saudi Arabia, use B on both pads to
confirm formations. Skip the later Start presses used in the
[exhibition recipe](#two-player-exhibition). With those added,
the February 22 and 23 builds showed stationary players and neither
direction comparison changed the picture.

All 20 builds showed player movement and scrolling on the pitch.
P1 first differs at 4190 and P2 at 4321. Add 400 for the delayed
pair. All pictures before each input change matched. Both P1 samples
and all 22 P2 samples after the change differed on every build.
Check P2 at 4450 (4850 delayed) before the goal sequences. Retail
showed a 1–0 score on Right at 5400. All 80 runs had FM and DAC
activity and zero unmapped Z80 accesses.

For a second P1 check after a goal or goal kick, replace `kick` in
the P1 stem with `restart`. Use 8000 fields (8400 for `restart-late`)
and interval 100. Both tapes continue the corresponding P2 Left
branch. Tap B on both pads from 5610 every 90 fields for six fields
through the last press at 7500. Vary P1 direction from 6451. Apply
the same 400-field offset for the delayed pair. February 28 went
blank after a goal replay at 5800, showed a 1–0 score at midfield
at 5900 and resumed play before the new direction change.
All 20 builds matched up to the last sample before P1 changed
direction. The next 16 samples differed in every pair. Players
moved differently near the penalty area and some branches scored.
All 40 runs had FM and DAC activity and zero unmapped Z80 accesses.

### Earlier checks

Six USA betas from March 1994 produced single-color pictures at field
1800. All six recovered by 1920 without further input. On the March 3
and 4 builds the idle run showed players on the pitch. On March 14,
18, 23 and 24 the movement run showed the team menu. Use the dated
builds without Alt labels. The retail USA movement run had a dim menu
at 1800.

For both inputs press P1 Start for six fields every 90 fields beginning
at 300 through 1020. For movement only, add Right on 1350–1800 with
B when `field % 37 < 6`. Keep P2 released. Seeing the pitch with
both pads idle could be a demo, so check the controls separately.

### Two-player exhibition

Use the idle input through 1800. For retail and the four later builds
follow the table directly. On March 3 and 4, first play the first
two rows once, then repeat the entire table with 400 added to every
field number. Use the original field numbers for modulo calculations.
Leave both pads released outside the listed inputs. Each individual
press in the first six rows lasts five fields.

| Fields | P1 | P2 |
| --- | --- | --- |
| 1840, 2020 | Up | Released |
| 1900, 2110 | Start | Released |
| 2220, 2300 | Down | Released |
| 2400, 2520, 2650, 2790 | Start | Released |
| 3060 | Left | Right |
| 3170, 3280, 3400, 3520, 3640 | Start | Start |
| 3901–4189 | B when `field % 60 < 6` | Same as P1 |
| 4190–4320 | Hold Left or Right | Released |

Retail showed Sweden and Saudi Arabia, both marked PLR. At 3110
each controller appeared under the corresponding team. At 3900
both teams lined up for kickoff. Keeping P2 idle throughout left
retail at controller assignment and the March 3 build at the second
team's formation screen at the equivalent field.

Compare the pitch at 4320. P1's direction changed player positions
and scrolling in all seven builds. Continue each branch separately.

* After Left, release P1 and hold P2 Left or Right on 4321–4450.
  All seven builds responded to P2. In retail the Left run showed
  the penalty area and the Right run showed the center circle.
* After Right, hold P1 Left and P2 Right on 4321–4649. Add P1 C when
  `field % 67 < 6` and P2 B when `field % 71 < 6`. Release P1 and
  hold P2 Left or Right on 4650–4800.

In the second comparison retail, March 4, 23 and 24 showed different
play at 4800. March 4 showed a goal with Left and play continuing
with Right. March 3 showed the same instant replay. March 14 and 18
had blank frames on both branches. Extending P2 Right's tape with
both pads released through 5100 showed an instant replay in both.
Use the earlier P2 comparison to avoid these transitions.

All 42 runs comparing directions had FM and DAC activity and zero
unmapped Z80 transfers.

The February 28 build and March 3 Alt 1 also showed play by 1920
on the idle tape. Repeat the March 3 two-player recipe including
the 400-field offset. Both builds reached formation selection at
3510. P1 changed player positions and scrolling at 4720, then P2
did the same at 4850 after P1 Left. All eight direction runs had
active FM and DAC and zero unmapped Z80 transfers.
Full matches, tournament progression, extra
controllers and sound fidelity remain unchecked.

## Volatile cartridge RAM

The October 18, 1994 X-Men 2 – Clone Wars beta has a matching ROM
checksum and no RAM descriptor. It writes and reads back `$AA` and
`$55` at `$3FEFFF`, then tries `$1FEFFF` and `$0FEFFF` if necessary.
With ordinary ROM all three fail and the CPU branches to itself at
`$3E1E`. The first million instructions finish in that loop. Even
field 3600 was blank and silent. The local Genesis Plus GX comparison
also showed a blank picture there.

In a diagnostic build a 64 KiB writable window at the top of the
cartridge let startup proceed. The next write outside that window
was a longword at `$3EFCA4` from PC `$35DEC`. Use
[`--ram128`](../../consoles/genesis/core/SRAM.md#volatile-cartridge-ram)
to cover both locations with a single volatile 16-bit device.
This is a possible wiring for the prototype. The physical board
and exact capacity are unknown. Keep the ordinary ROM result.

Use export NTSC and a 288,000,000 instruction limit. Leave P2
released. Beginning at field 300, hold P1 Left or Right. At 600
the player stayed near the starting ledge or reached the high wall.
For longer runs hold Right from 300 and add the following presses.
For each target separately replace all P1 input with Left or Right
alone during the final fields shown.

| Targets | Added buttons before the fork | Final fields | Observation |
| --- | --- | ---: | --- |
| 2440, 4000 | C when `field % 61 < 16`, B when `field % 37 < 7` | 120 | Same picture at 2440. At 4000 the player was on the wall or back on the ground |
| 1320, 3100, 4800 | A when `field % 82 < 7`, C when `field % 73 < 40`, B when `field % 53 < 6` | 85 | Different positions and scrolling at each target |

The 4000 pair had FM, DAC and PSG activity. Both 4800 runs had FM
and PSG activity without DAC writes. All runs had zero unmapped
Z80 transfers. Level completion and sound fidelity remain open.
The default first-million reports for all 1,703 files and all four
6000-field anchor pictures and sound counters were unchanged.

## World Series Baseball batting

The local library has 37 USA builds across four releases. Use
export NTSC, a fresh cartridge state and the [gameplay recordings](README.md).
For each stem run `-take` and `-swing`, then `-late-take` and
`-late-swing`. Append `-FIELDS.pad` to each name. Take leaves P1
released at the comparison point. Swing presses C for seven fields
at a time. Both late tapes continue the complete earlier Swing tape.
P2 stays released.

| Builds | Count | Stem | Last opening Start | Fields / interval | Late fields / interval |
| --- | ---: | --- | ---: | --- | --- |
| Original, October 1993 through May 1994 and retail | 11 | `plate` | 1200 | 2700 / 60 | 5400 / 90 |
| '95, December 1994 | 3 | `plate95-dec` | 700 | 4500 / 60 | 9000 / 120 |
| '95, January 1 through 9, 1995 | 4 | `plate95-jan` | 1400 | 4500 / 60 | 9000 / 120 |
| '95, January 10 through February 14 including the February 9 alternate, plus retail | 17 | `plate95` | 1200 | 4500 / 60 | 9000 / 120 |
| '96 | 1 | `plate96` | 800 | 4500 / 60 | 9000 / 120 |
| 98 | 1 | `plate98` | 1100 | 4500 / 60 | 9000 / 120 |

### Original release

Nine betas and retail had identical pictures on the [extra Start check](#another-start-press-on-the-505-matches).
On `plate` all eleven builds first differed at 1380 after C at 1361.
All 23 samples from 1380 through 2700 differed. In the October 1 beta C
advanced the scoreboard before play. In the December 22 beta the
batter appeared, hit the ball and the camera followed the play into
the field. Retail showed the batter swinging against Chicago.

Change C again at 2791. Nine builds first differed at 2880. December
29 and January 3 were still following plays in the field. Their first
differences came at 3510 and 3330 respectively as C advanced the
scoreboard. Swing then returned to the diamond. All eleven pairs
still differed at 5400.

### Assigning the visiting team

In '95, '96 and 98 the game can pitch and hit with neither team
assigned to P1. Even C can change the pictures by dismissing a
scoreboard. Check [Player Control in the '95 manual](https://segaretro.org/images/archive/7/70/20180520123536%21World_Series_Baseball_95_MD_US_Manual.pdf#page=5).
Press Start for six fields every 100 fields from 300 through the
last opening press above. Wait on Player Control. Press Left at
1830–1839 and look for Player 1 under the visiting logo at 1920.
Both tapes press Start at 2100 and C at 2401 to leave the pause menu.

At 2640 both sides were at the plate. On all 26 builds the first
change to C at 2671 produced a different picture at 2700. The
released pad left the batter waiting while C started the pitch
sequence. All 31 samples from 2700 through 4500 differed.

For '95 and '96, continue pressing C together from 4591 through
5682 to get past the scoreboard. Change only C at 5707. Across
these 25 pairs seven first differed at 5760, seventeen at 5880 and
one at 6000. In both retail games the batter waited on Take and
swung again on Swing. The January 14 and 16 betas were still
fielding a hit at 5760. In those two builds C advanced the next
scoreboard and Swing returned to batting. In 98 make the change at
4591 while the batter is still at the plate. At 4680 Swing showed
the bat moving and Take did not. All 26 pairs differed at 9000.

The January 3 beta ended Swing on a black picture. Append 240
released fields to `plate95-jan-late-swing-9000.pad` and use
`--series 120 9240`. The first 75 pictures matched the shorter run.
At 9120 and 9240 the scoreboard showed Atlanta leading 3–0.

### Sound and remaining checks

Of 37 builds, 36 produced varying audio on both branches of both
tests. In retail '95 the opening Take and Swing runs recorded zero
and seven FM key-ons respectively. Both also wrote DAC samples.
The December 8 beta ran the Z80 for over 51 million instructions
on each late branch. Each recorded 60 YM data writes and 12 PSG
writes but no key-ons, DAC writes or active mixed sound. Compare
this build against hardware before deciding whether silence is
expected. See the separate [save switch checks](#world-series-baseball-95-save-switch).

These checks cover batting and some transitions between batters.
Pitching, fielding controls, full games, audio fidelity and league
progress after reloading still need separate tests.

## World Series Baseball '95 save switch

The December 8 and 14, 1994 betas omit the save descriptor. Both
switch between ROM and [odd-lane SRAM](../../consoles/genesis/core/SRAM.md#switched-backup-without-a-descriptor).
With ROM alone, the December 14 build could read player records
from ROM and execute `$4AFC` at `$3D3B0`. Vector 4 enters the loop
at `$7E4`. The earlier [field 1800 check](#vertical-scroll-mask-replays)
reported the instruction as a stop. With exception handling it
could run indefinitely with a blank picture.

With no input through 4800 the December 14 build now shows the
scoreboard and has FM and DAC activity. In a second check press P1
Start for six fields every 100 fields from 2300 through 4100. At
4200 the pause menu appeared. A trace counted 2,832 save writes
and 496 reads. Export the 32 KiB save, confirm it differs from a
fresh board, import it there, reset and export again. Both exports
matched. The December 28 and retail builds also passed this check.
December 8 made no save accesses on that route.

For a league check use six-field Start presses at 300, 390 and 480.
Hold Right on 535–540. Beginning at 590 press A for six fields every
115 fields. From 900 also press Start for six fields every 151 fields,
replacing A on overlaps. Release all inputs after 2800. Both early
builds wrote save data and passed the export check at 2800. December
14 previously faulted reading `$AA0666` from `$2B7E8`. It now shows
the April 6 schedule at 4000. December 8 still shows a blank screen
at 4000, identical to the previous run. Neither round trip proves
that a complete season can be resumed.

### Assigning the pitcher

Use export NTSC, P2 released and a 288,000,000 instruction budget.
Press P1 Start for six fields every 90 fields from 300 through the
last regular press in the table. Each additional Start and each
assignment press lasts six fields. Assign P1 with Right. For the
December builds also press A on 1625–1631 and 1690–1696. Compare
holding Left or Right alone for the last 120 fields.
Release all other inputs. Skipping assignment can leave both teams
under CPU control.

| Builds | Last regular Start | Additional Start fields | Assign | Compare at |
| --- | ---: | --- | ---: | ---: |
| December 8, 14 and 28 | 660 | 1320 | 1100 | 1840 |
| January 1, 3, 5 and 9 | 1020 | 1500, 1690, 2520, 2910 | 2340 | 3360 |
| January 10 through retail | 1020 | 1200, 1850, 2220 | 1570 | 2820 |

In all 24 builds the pitch target moved between the two sides of
the strike zone. Only the target area changed in each pair. All
48 runs completed with zero unmapped Z80 transfers. December 8 was
silent, January 1 had DAC activity and the other 22 had both FM
and DAC activity. These observations establish throwing control.
They leave full innings and sound fidelity open.

For longer checks on December 8 and 14, keep the same setup but
instead pulse A when `field % 65 < 7` from 1600 through 4070.
Hold Left or Right alone on 4071–4190. The fielder went toward
different bases. To bat instead, assign P1 with Left at 1100. At
1600 start holding Right and add B when `field % 37 < 8` and C
when `field % 43 < 8`. At 2700 December 14 showed the ball in
play and December 8 showed the batter swinging. Leaving P1 idle
after 1325 showed the scoreboard in both. The December 14 batting
run produced 700,930 nonzero stereo pairs. December 8 produced
none. Its audio and league progression remain unresolved.
The 1,703 default first-million reports and the four 6000-field
anchor pictures and audio counters were unchanged.

## Sub-Terrania and the internal H40 clock

Both US prototypes used register 12 value `$01`. The July 1993 build
stopped at `$485C` and October at `$4CCF8`, comparing the V byte at
`$C00008` with 100. Both now pass that wait with the
[internal dot clock](../../consoles/genesis/core/video/VDP.md#timing-and-limits).
Those stops occurred after the first million instructions.

For the first mission use export NTSC, 288,000,000 instructions and
P2 released. Press Start for six fields every 90 fields from 300
through the last press listed below. Pulse C for 16 fields every
60 fields from 2401 through 4081. Hold B on 4131–4200, add Left or
Right on 4147–4160 and add C on 4161–4200. Release all other inputs.
Only those 14 direction fields differ within each pair.

| US build | Last Start | Field 4200 | Nonzero stereo pairs with Left | Unmapped Z80 accesses |
| --- | ---: | --- | ---: | ---: |
| July 1993 | 1110 | Ship and shots travel toward opposite sides | 1,565,121 | 11 |
| October 1993 | 930 | Ship and shots travel toward opposite sides | 3,343,999 | 0 |
| Retail | 1020 | Ship and shots travel toward opposite sides | 3,118,149 | 0 |

All six runs showed scrolling terrain and active FM. July first
reported an unmapped access at Z80 address `$FFFF`. A local trace
of the Left run mapped all 11 accesses through the Z80 bank window
to `$7FF331–$7FF334` and `$7FFFFF` on the main bus. Sound fidelity,
the cause of those accesses and mission completion remain open.

For a longer run use the same Start sequence. Beginning at 2401,
repeat every 180 fields through the cycle starting at 5821. Hold B
for 63 fields and C for 75 fields starting 30 fields into each cycle.
Add 14 fields of steering starting 16 fields into each cycle, alternating
Left and Right starting with Left. Repeat the final 70 fields of the
first replay at 5931–6000. October and retail displayed scores of
1462 and 1200. July showed a transition and recorded 12 accesses
later traced to [empty expansion space](#z80-bank-addresses) on
the Right branch. No pair differed at field 6000, so use 4200 to
test steering.

The first-million scan still had 1,694 limits and nine earlier stops.
Fourteen reports changed timing. Replaying the previous and new builds
with Start on 300–305 and every 90 fields through 1020–1025, Right
on 1350–1800 and B for six fields every 37 fields beginning at 1369
gave ten identical pictures at 1800. Berzerk, Budokan, Exodus and
Populous showed different game positions or animation. No previously
active sound source went silent. Zany Golf was silent on both runs.
The four 6000-field anchor pictures and sound counters matched.

## Tony La Russa Baseball

The USA/Australia release stopped after 1,485,089 instructions at
`$4C9A0` while writing `$9329` to the control port. A VRAM fill at
`$E000` was still waiting for a trigger. Allowing the register write
to [interrupt the fill](../../consoles/genesis/core/video/VDP.md)
lets the game program the next transfer. The pitch menu at field 1800
agreed visually with a local Genesis Plus GX run.

Use export NTSC, 288,000,000 instructions, P2 released and no other
inputs. Press Start for six fields every 90 fields from 300 through
1020. At 1810 press Up for six fields. Holding Left or Right from
1824 through 1920 moved the pitch to opposite sides of the plate.

For the longer check keep the Start sequence. From 1810, repeat
this 150-field sequence and stop at 2800 or 4200.

| Offset from each cycle start | P1 |
| --- | --- |
| 0–5 | Up |
| 14–48 | Left |
| 49–56 | Left and B |
| 80–85 | B |
| Other | Released |

The batter hit a 93 mph pitch into play. The 4200-field run produced
2,933,841 nonzero stereo pairs. To test late fielding, replace the
final 60 fields with Left alone or Right alone. The field scrolled
at 2800. At 4200 only the selected fielder and marker changed, within
x 49–130 and y 34–65. All 26 frame checks finished with DAC activity
and zero unmapped Z80 transfers. Completing an inning, save behavior
and sound fidelity remain unverified.

The 1,703 first-million reports and all four 6000-field anchor pictures
and sound counters were unchanged.

## Odd-byte backup RAM

Two later stops came from missing [cartridge storage](../../consoles/genesis/core/SRAM.md#backup-ram-without-a-header).
Chao Ji Da Fu Weng wrote `$5A` to `$200FE9` at `$CB62`, read `$44`
at `$CBD2` and branched into the middle of a drawing routine. That
produced a rejected VDP command at `$CCF0`. NBA Action, January 4,
1994, stopped at `$BA64E` after a decimal conversion loop ran off
the bottom of work RAM. The earlier reads and writes at odd
cartridge addresses matched the range in January 16 and retail.
With 8 KiB of low-lane RAM both games completed the 1800-field
controller comparisons. Only Chao Ji Da Fu Weng changed its
first-million report. All four 6000-field anchors matched.

Use export NTSC and 288,000,000 instructions. Press Start for six
fields every 90 fields from 300 through 1020. Release P2 throughout
and leave other inputs released except as follows.

* **Chao Ji Da Fu Weng** — Pulse C for seven fields every 90 fields
  from 1150 through 2680. Hold Left on 2851–3100 and add C for seven
  fields at 2980 and 3070. At the junction hold Up or Down on
  3101–3208. Resume seven-field C presses every 75 fields from 3230.
  At 5200 the Up branch had reached another player's turn. Down was
  still at the junction.
* **NBA Action** — For a target field N, pulse C from 1150 every 90
  fields and B from 2400 every 47 fields. Use seven-field presses
  starting strictly before N minus 75. Hold Left or Right alone for
  the last 60 fields. At 4200 only January 16 showed a difference.
  At 6000 all three builds showed the player in different positions
  between branches, with play and the game clock advancing.

For the save check at 4200, use the NBA Left branch. For Chao Ji Da
Fu Weng use the same C pulses as NBA, omit B and hold Up for the last
60 fields. The four runs wrote data that differed from blank storage.
Importing into a freshly powered board, resetting and exporting again
returned the same 8192 bytes. The Chao Ji Da Fu Weng and January 4
captures contained 3,717,832 and 3,653,886 nonzero stereo pairs
respectively. In-game resumption, later progression and sound
fidelity remain open.

### Ten more cartridges with undeclared storage

The [backup mappings](../../consoles/genesis/core/SRAM.md#backup-ram-without-a-header)
cover ten distinct images and one duplicate of Slam. In the default
first-million scan only Madden and both copies of Slam changed timing
or PC. The same 1,694 files reached the limit and nine stopped early.
Sonic, Ristar, Shinobi III and Gunstar Heroes retained their field
6000 pictures and Z80 and sound counters.

Both [controller runs](#controller-comparisons) completed 1800 fields
on all ten images. With the Start-only input, Madden NFL 98 previously
faulted reading `$800000` after 4,350,212 instructions. NHL 96 hit an
address error at `$7C0001` after 9,624,313. Buck Rogers displayed
`000FE006 03` and now shows character creation. Barver Battle Saga
advanced from the title to dialogue.

On each Start-only run at 1800, export SRAM, power a fresh board and
check that the two saves differ. Import the first save on the new
board, reset and export again. All ten matched the original export
byte for byte, 32768 bytes for Madden and 8192 for each other image.
The instrumented runs matched the uninstrumented frames. Physical
capacity, loading progress from inside each game and sound fidelity
still need verification.

Use export NTSC with a 288,000,000 instruction limit for the following
replays. Press Start every 90 fields from 300 through 1020. Each
press lasts six fields. Release both pads otherwise and use only P1.

* **NHL 96** — Press C every 90 fields from 1100 through 2630.
  End at 3000 or 4200, holding Left or Right for the final 60 fields.
  Detroit's selected skater moved with the input at both checkpoints.
  The clock advanced from 4:26 to 3:57. The longer Right run had
  2,924,996 nonzero stereo pairs, including the full final second.
  In **Slam** the same inputs moved the controller assignment. The
  final second was silent and play on court remains unverified.
* **Tun Shi Tian Di III** — Press A every 60 fields from 1100 through
  2900. Hold Down on 3001–3060 and Left or Right on 3541–3600.
  Both versions showed the party outside the house at different
  map positions. **Shui Hu Zhuan** reached the doorway and **Barver**
  reached another conversation. Neither responded to that last
  direction during dialogue. Barver already reported unmapped Z80
  accesses before this change. At 1800 its Start-only run counted
  23,896, starting at `$8004`.
* **Madden NFL 98** — Press A at 1100 and 1280, Start at 1580,
  Left on 1770–1784 to assign Green Bay, Start at 1900 and A at
  2100. Press Start at 2700, 3100 and 3370, then C at 3500 and
  3700. Pulse B every 90 fields from 3900 through 4890. Keep the
  B presses and add Left or Right from 4541. At 4650 the returner
  moved toward opposite sidelines. For a separate run omit the
  direction, resume B every 90 fields from 5200 through 6280 and
  hold Left or Right on 6321–6480. The receiver went in motion
  before the snap. A third run ending at 5250 with Left only on
  5161–5250 had 4,091,996 nonzero stereo pairs. Both the 5250 and
  6480 Left runs had active FM, DAC and PSG with no unmapped Z80
  accesses.
* **College Football USA 96** — Stop the initial Start sequence
  after 750. Hold Right on 710–727 to assign Nebraska. Press Up at
  980 to select None for the records slot, Start at 1090, 1290 and
  1450, C at 1710, A at 1870 and B at 2180, 2270 and 2360. Hold
  Left or Right on 2471–2760. Both the June 21 beta and retail
  showed the return still in progress with Left. Right ended in a
  short gain at the right sideline. The default Start sequence
  leaves P1 unassigned and also shows a kickoff.

## Z80 cartridge registers

The Z80 trace for **Barver Battle Saga** started with a write to
`$400004` and a read of `$400006` through the same 32 KiB bank.
Later sample reads reached unmapped addresses including `$408018`.
With the [cartridge latches](../../consoles/genesis/core/SRAM.md#expansion-registers)
connected, the first four bank reads returned latch values. The
next four reads at Z80 PC `$0175` came from ROM at `$1E8520–$1E8523`.
The board still leaves `$408018` unmapped.

Use the [controller comparisons](#controller-comparisons) with
export NTSC and a 288,000,000 instruction limit. These are the
Start-only results at field 1800. The movement tapes gave the same
unmapped counts.

| Image | Unmapped before | Unmapped after | Audio comparison |
| --- | ---: | ---: | --- |
| Barver Battle Saga | 23,896 | 0 | DAC writes rose from 23,159 to 65,505. The final second's mean signed sample across both channels changed from −1167 to −13. |
| Meng Huan Shui Guo Pan – 777 Casino | 4 | 0 | Identical WAV. The driver reads all four fixed outputs. |
| Shui Hu Zhuan | 0 | 0 | Identical WAV and final frame. |

For longer runs start with the same nine Start presses, release
P2 throughout and leave unlisted inputs released. Use six-field
button presses and hold directions for the intervals shown.

* **Barver and 777 Casino** — Press A every 60 fields from 1100
  through 3680. Hold Left or Right on 4041–4200. Barver was still
  in dialogue. Its 213,167 unmapped accesses on each branch fell
  to zero. In 777 Casino the character moved between storefronts.
  On the Right tape the audio file remained identical for 777 Casino
  and changed for Barver.
* **Barver and 777 Casino** — Instead press A every 43 fields from
  1100 through 6346 and hold Left or Right on 6441–6600. Barver
  showed different positions in the bedroom. In 777 Casino, Right
  triggered a conversation and Left stayed on the street. The two
  Right captures had 5,850,942 and 5,840,546 nonzero stereo pairs
  respectively. Neither game reported unmapped Z80 accesses.
* **777 Casino** — After the nine Start presses hold Right on
  1801–1900 and Up on 2001–2100 to enter the slot room. Hold Left
  or Right on 2340–2389 and Up on 2400–2489. Press A at 2540 and
  2640. At 2800 Left was by the machines and Right had opened
  dialogue. The machines themselves still need testing.

On Barver at 6600 with Right and Shui Hu Zhuan at 1800 with Start
only, changed saves survived export, import into a freshly powered
board and reset. Both 8192-byte exports matched on the second read.
In-game resumption remains unverified.

Only Barver changed its first-million report across 1,703 files.
The same 1,694 reached the limit and nine stopped earlier. All
four field 6000 anchor images and sound counters matched. The
audio changes need a hardware comparison to establish fidelity.

## Retesting later stops

A sample of 1,013 pairs from the earlier FIFO sweep included 26 distinct
images that stopped on at least one [controller run](#controller-comparisons).
The retest at `a746c103` used matching payload and tape hashes, export
NTSC, 1800 fields and a limit of 288,000,000 instructions.

Of 50 runs that stopped earlier, 42 finished. The two successful
control runs also finished again. Both inputs reached
1800 on 21 images. These include 15 NFL '95 builds, the January 4
NBA Action beta, Chao Ji Da Fu Weng, Tenchi o Kurau III, both
Sub-Terrania betas and Universal Soldier. Finishing the replay alone
does not establish playability.

| Image | Input still stopping | Observation |
| --- | --- | --- |
| Command & Conquer (Unlicensed) | Both | At `$17F37C` the long read targets odd address `$186329`, beyond the `$186286`-byte payload. |
| [Beavis and Butt-Head beta](#truncated-split-dump) | Both | Word read at `$800000` from `$1E4EE`. |
| [NFL '95, August 1 and 5](#relocated-sports-saves) | Movement | August 1 read `$800000` at `$DC42`. August 5 stopped at `$102` on `$4741`. Both subsequently passed. |
| [Ship prototype](#remaining-groups) | Both | Read at `$C00000` from `$D002`. |

### Checking single-color frames

The next check covers six images with single-color frames on both
earlier runs. From power, use the same Start presses as the
[controller comparison](#controller-comparisons).
Leave P2 and unlisted inputs released. Press B for six fields every
70 fields from 1370 through 3890. Hold Left or Right on 3951–4200.
Use export NTSC unless indicated and the same 288,000,000 limit.

* The Pagemaster (USA) beta stayed black and silent. At `$30A` it
  reads the version register. Only bit 6 clears the flag at
  `$FFFFFAD4`. With the flag set execution loops at `$29E40`.
  Replaying **the same tapes with `--pal`** showed movement by
  the gravestones and active FM on both branches. The header lists
  all three regions. Keep PAL selection explicit for this beta.
* NBA Action '95, December 2, stayed black and silent in NTSC
  before the [save mapping change](#relocated-sports-saves).
  The first and third million instruction samples were in the
  `$23DA` wait for the byte at `$FFC03C` set by the level 6 handler.
  Both PAL attempts stopped in a string read at `$1DDB26` after
  56,197,152 instructions. The pointer had reached `$800000`.

For field 6000, retain Right on 3951–4200. In Roar of the Beast
only, also press Start for six fields at 4290, 4470 and 4650.
Press C for six fields every 90 fields from 4350 through 5610.
Compare Left against Right on 5881–6000. Keep PAL for The Pagemaster.

| Image | Field 4200 | Field 6000 |
| --- | --- | --- |
| The Pagemaster beta, PAL | Movement near the door and gravestones. | Direction still changes the character position in the same area. |
| The Death and Return of Superman | At the left edge versus approaching enemies. | Opposite sides of the fight with three lives left. |
| Zero the Kamikaze Squirrel | By the plane versus further along the beach. | Direction changed position again. The score rose to 50 and a life was lost. |
| Zombies Ate My Neighbors | Open lawn versus hedge corner. | Direction still changed the visible area and player location. |
| Beauty and the Beast – Roar of the Beast | Same story text. | Same cutscene. |

All five pairs had active FM and zero unmapped Z80 accesses at both
checkpoints. These runs establish directional control in four games.
Stage completion and sound fidelity remain open.

In Roar of the Beast, retain Right through field 6000, pulse Start
for six fields every 300 fields from 6600 through 10500 and hold
Left or Right on 11761–12000. Both runs showed the same room and
HUD at 12000 with identical frame hashes. Control remains unverified.

## Relocated sports saves

These eleven [development boards](../../consoles/genesis/core/SRAM.md#relocated-development-ram)
use larger or relocated storage. Compared with `f4aeb9e1`, all 1,703
first-million reports matched, including the nine early stops. All
four anchor pictures and sound counters matched at field 6000.

The two [standard tapes](#controller-comparisons) reached field 1800
on every revision below. In NFL '95, the movement tape now reaches
standings on both builds. August 1 had used an invalid roster index
before reading past the end of a name. August 5 divided by zero at
`$11A24` and entered the header through the empty exception vector.
The December 2 NBA Action '95 [single-color check](#checking-single-color-frames)
with Left now shows the court with sound at 4200 in both NTSC and PAL.
The December 30 pause display also changed, with time off the clock.

On the 1800-field movement tape, export the save, compare against a
newly powered console, import into that console, reset and export
again. All eleven saves differed from blank and matched byte for byte
after reset. The diagnostic build reproduced the regular pictures.
This checks transport of 64 KiB for August 5 and 32 KiB for each
other build. Restoring a season in the game remains unverified.

For the following pairs use export NTSC, a 288,000,000 instruction
limit and P1 only. Fields start at one. Pulses last six fields unless
specified. Leave unlisted buttons released.

### NFL '95, August 1 and 5

Press Start at 300, 390, 1030, 1220 and 1410. Press Right at 550
and 693, Down at 755, 805 and 855, then Right at 918. This selects
Exhibition and one controller with the Bills visiting the Cowboys.

* Pulse B at 1490, 1570 and 1650. Hold Left or Right on 1711–1860.
  Both builds moved the kick target from one sideline to the other.
* Omit B and the earlier direction test. Press C for seven fields
  every 75 fields from 1700 through 2450. Hold Left or Right on
  2911–3020. Both games advanced to first down and the choice of
  defensive plays changed. The ball was on the 27 and 41 respectively.

Both longer pairs had active FM and PSG. August 5 had no DAC writes.
August 1 had 14,812 DAC writes and originally reported 12,590
[unmapped Z80 accesses](#z80-bank-addresses).
The first came from PC `$0271` at banked address `$9A4A2C`.
Later reads include `$47E0AB` from `$0283`. Sample addressing
and fidelity remain open.

### NBA Action '95, November 18 through January 12

Press Start at 300 and 390. Use the additional Start pulses and
controller join below. Compare Left and Right only on the last
interval. The two branches have identical inputs before it.

| Revision | More Start pulses | Join | Other buttons | Final direction |
| --- | --- | --- | --- | --- |
| November 18 and 23 | 480 | Left 430–446 | None | 2311–2430 |
| December 2 and 9 | 570 | Left 470–485 | Alternating B and C | 2821–2940 |
| December 15 | 480, 660 | Left 560–575 | Alternating B and C | 2821–2940 |
| December 30, January 3, 8 and 12 | 480, 660, 750, 840, 930, 1020 | Right 560–575 | C | 3441–3560 |

For alternating presses start with B at 900, switch buttons every
100 fields through 2700 and hold each for eight fields. For C alone
hold seven fields every 90 fields from 1150 through 3400. For a
second check in the last row continue through 4120, skip the earlier
direction test and compare 4231–4350. On December 2 also try this
longer check with Right at 470–485 and Start at 300, 390 and 570.

For a pass attempt on these same five builds, join on the right,
keep C through 3400, then pulse B for eight fields every 100 fields
from 3500 through 4300. Compare Left and Right on 4441–4560.

* November 18 and 23 showed different player and camera positions
  at 2430. Joining as early as 430 gave identical pairs on the
  December 2 and 9 builds at that checkpoint.
* At 2940, December 2 only changed the offscreen indicator.
  December 9 moved the ball handler to opposite sides. December 15
  showed a blocking foul on Left and live play on Right.
* The final four builds needed more Start presses to clear the
  starters screen. December 30 and January 8 turned the inbound
  player at 3560. January 3 moved Webber across the court.
  At 4350, December 30 and January 3 showed different positions.
* The B presses put the ball back in play on December 2 and
  January 8. The selected player moved out of view to the right
  on one branch of each 4560 comparison.
* January 12 showed only an indicator change during a five-second
  violation at 3560. After the B pulses the 4560 branches showed
  different player positions under the basket after a score.

The NBA pairs above had FM, DAC and PSG activity and zero unmapped
Z80 transfers. On the Left branches, the nonzero stereo pair counts
were 2,270,897 on December 2 at 2940 and 2,616,189 on January 8 at
3560. The corresponding NFL counts at 3020 were 2,049,662 on August 1
and 2,336,715 on August 5. These are activity checks. Sound fidelity,
full games and season progress remain open.

## Z80 bank addresses

Use the [August 1 and 5](#nfl-95-august-1-and-5) Left tapes to
3020. The [probe](README.md#stereo-capture) distinguishes accesses
to an empty expansion window from unsupported bank transfers. The
August 1 frame and stereo stream matched `72201e95` byte for byte.
Of the 12,590 previously reported misses, 12,078 read empty space
starting at `$47B181`. The other 512 are still unsupported. This
change does not fix the sample playback.

On August 1 the 68000 supplies `$1A5627` as the sample table base.
The Z80 routine at `$1333` multiplies an index by 12, then copies
a descriptor to `$1421`. At `$13B7` it adds the three-byte offset
and two-byte skip to the base. The first offset is `$168`, enough
for 30 descriptors before the sample bytes. A local transfer trace
showed these source addresses in order after kickoff.

| Index | Descriptor address | First sample address |
| ---: | --- | --- |
| 24 | `$1A5747` | `$1B33AB` |
| 21 | `$1A5723` | `$1B0FE0` |
| 48 | `$1A5867` | `$9A4A2C` |
| 53 | `$1A58A3` | `$B98E67` |
| 69 | `$1A5963` | `$47B181` |

The final three addresses follow directly from interpreting sample
bytes as descriptors. The Z80's first reported address, `$CA2C`,
only identifies the offset within the selected bank. Why the
program selected those indices still needs investigation.
August 5 uploads the same `$1886` bytes of driver code. Its sequence
data differs. For example, command 22 selects a one-track record
on August 1, but the corresponding byte at `$1A2912` is `$33` on
August 5. No descriptors were fetched on the August 5 tape.

The [July Sub-Terrania](#sub-terrania-and-the-internal-h40-clock)
Right replay at 6000 had 12 empty bank reads starting at `$7FFFFF`
and zero remaining misses. The October build had neither. Both
pictures matched their earlier replays. At 1800 on the movement
tape, Sonic Crackers still had 320 local misses and Combat Cars
still had two rejected FM writes before the
[DAC test change](#combat-cars-pause-and-steering).

## Following single-color transitions

On the [standard movement tape](#controller-comparisons), The Tick,
Toy Story, Tyrants – Fight Through Time and WWF WrestleMania – The
Arcade Game had single-color pictures at 1800. For a separate pair
from power, use export NTSC, P2 released and the 288,000,000 limit.
Press Start for six fields every 90 fields from 300 through 1020.
Pulse B for six fields every 70 fields from 1370 through 3890.
Hold Left or Right on 3951–4200. Leave other inputs released.

| Retail build | Field 4200 |
| --- | --- |
| The Tick, USA | Characters moved to different positions on the bus. |
| Toy Story, USA | Woody moved between the edge of the room and the desk lamp. |
| Tyrants, USA | Different selection on the player screen. |
| WWF WrestleMania – The Arcade Game, USA/Europe | Fighters together at the corner versus apart. |

On The Tick, retain Left and press B for seven fields every 50
fields from 4300 through 4650. Compare Left and Right on 4751–4920.
Position and the HUD counters differed. On Toy Story retain Right.
From 4300 through 5800 start a 70-field press every 100 fields.
Hold Right with C on the first press, then Right with B and keep
alternating. Compare Left and Right on 5941–6060. Woody moved in
opposite directions near the shelves with three stars remaining.
The same long input on The Tick gave a black picture at 6060
and the Sega logo at 6840 after releasing the pad through 6690
and holding Left or Right for the final 150 fields. The reason for
that return is open.

For Tyrants, retain Right through 4200 and pulse C for seven fields
at 4310 and 4480. Hold Left on 4880–4959, Down on 5000–5025 and
B on 5190–5198. This selects Play Island. Hold Up on 5480–5488,
then B on 5550–5719. At 5780 the allocation had changed from
zero to 98, leaving two in reserve. Hold Up on 5800–5837 and B
on 5940–5948 to place the settlement. The island appeared at 6220
and the population had grown to 100 at 6840. Holding Left on 6260–6274 and
Down on 6320–6346 placed the cursor by the light bulb. Adding C
on 6460–6466 gave the same picture as leaving it released at 6840.
That comparison does not establish control of research.

All four 4200 pairs had FM and DAC activity and zero unmapped
Z80 transfers. These tests leave later progression and sound
fidelity open. The full 1,703-file short scan and all four anchor
pictures and sound counters at 6000 matched `72201e95`.

## Combat Cars pause and steering

The standard Start taps at fields 840, 930 and 1020 pause, resume
and pause the race. Both standard tapes end at the grid. The Z80 at
`$035F` writes `$20`, `$00`, then `$20` to bank 0 `$2C`. Selecting
[DAC test output](../../consoles/genesis/core/audio/YM2612.md#channel-six-dac)
eliminated both rejected writes. At 1800 the movement replay still
had 270 unused reads and now had zero unmapped transfers. Its last
second was constant on both sides, so the DAC activity counter alone
does not demonstrate audible playback.

Use six-field P1 Start taps every 90 fields from 300 through 750,
then hold B from 1020. At 2050 the car had crossed the bridge.
Separate A, C and neutral runs stayed at the grid. Adding Left or
Right from 2000 gave different positions and speeds of 34 and 56
at 2150. For the pause route, extend the Start taps through 1020,
tap again at 1530 and hold B from 1550. The 2520 stereo capture
matched the previous build from zero-based sample pair 1,359,977
to the end, with varying audio in the last second. Adding Left or
Right from 2680 gave speeds of 54 and 44 at 2850. Later laps and
hardware output levels remain unverified.

Sonic Crackers reached Time Attack. Use the same Start taps through
1020, then six-field B taps every 70 fields from 1370 through 3890.
Holding Left or Right from 3951 changed the scene at 4200. Continue
the Right run with 76-field Right presses every 100 fields from 4300
through 5800, adding C on alternate presses starting at 4300.
Branch to Left or Right at 5941. Both 6060 pictures showed different
positions, with FM, DAC and PSG activity. The 320 unresolved reads
start at `$7F00` in the Z80 sample loop. Instructions at `$0EF7`
and `$0F15` read the same byte for the high and low nibbles.
Their interaction with the VDP ports and the resulting audio remain open.

All 24 Combat Cars and six Sonic Crackers final pictures matched
`40be4aeb`. The 1,703 short reports and the four 6000-field anchor
pictures and sound counters also matched.

## Late direction tests

Use the [generated tapes](README.md#generate-the-regression-tapes) on
export NTSC with a 288,000,000 instruction limit. At `ce92e3fe` these
checks followed 16 images, including 15 that had at least one solid
picture at 1800 in the earlier FIFO sweep. The 4200 and 6060 pairs
use the [Sonic Crackers sequence](#combat-cars-pause-and-steering).
Inputs within each pair first differ at 3951 and 5941 respectively.
Compare positions and HUD values at equal times. Menu and cinematic
changes can also give different pixel hashes.

### Sonic 3D Blast

The August 31 and September 4 betas, retail and Director's Cut all
showed the Flickies introduction on `control-1800` and black on
`move-1800`. Continue the movement rule through 2700 (hold Right
and add B when `field % 37 < 6`). All four showed the river by the
wooden bridge. The black frame was a transition.

| Build | Rings at 4200, Left / Right | Rings at 6060, Left / Right |
| --- | --- | --- |
| August 31, September 4 and retail | 0 / 1 | 1 / 1 |
| Director's Cut | 0 / 3 | 5 / 3 |

At 6060 Left moved inland beside the wall and Right returned to
the water. All four had active FM, DAC and PSG. Each Right capture
at 6060 had 5,386,907 stereo pairs, with both sides varying over the
last second and no samples at either signed 16-bit limit. These checks cover
first-stage movement. Later progression and audio fidelity remain open.

### Other direction checks

| Image | At 4200 | At 6060 |
| --- | --- | --- |
| B.O.B. beta | Different corridors, timer 4:28 | Different corridors, timer 4:54 after losing a life |
| Blades of Vengeance | Left wall or enemies in the cave | Left wall or combat, one life left |
| Mickey Mania | Flagpole or crates | Deck under the beams or end of the dock |
| The Addams Family, beta and retail | Different positions outside the residence | Both on the retry screen |
| ESWAT Rev A | Different street positions | Game over on both |
| Universal Soldier | Left edge of forest or spike pit | Same transition on both. Release after Right through 6600 for the continue prompt. |

Five images still lack evidence of player control. At 4200 Bill's
Tomato Game showed a truck, Mary Shelley's Frankenstein and The
Pirates of Dark Water showed their titles, Minnesota Fats showed a
pool table and Phantom 2040 showed a city. At 6060 the pirate title
had faded to black. Phantom 2040's differences at both checkpoints
were confined to rows 105–132 of the skyline.

For those five, continue `right-4200` with six-field Start taps at
4201, 4510, 4870 and 5200. Tap B for six fields every 100 fields from
5360 through 5960. Hold Left or Right from 6021 through 6260. The
Pirates of Dark Water switched between control layouts 1 and 2.
Frankenstein moved a selection in a grid. Neither demonstrates
in-game movement. The [next sequence](#menu-follow-up) reached play
on all five.

## Menu follow-up

Generate the [gameplay pairs](README.md#capture-a-series-of-checkpoints)
with `build/replays/omega-program --gameplay`. Use export NTSC, 288,000,000 instructions
and the interval and target below. Each row compares two tapes with
identical inputs outside the indicated branch. Fields count from one.

| Image and tape prefix | Interval / target | Input branch | Observation |
| --- | --- | --- | --- |
| Phantom 2040, `phantom` | 300 / 5400 | Left or Right, 4701–5400 | The player moved to opposite sides of the guard on the rooftop. An extra Start at 1950 opened the inventory on an earlier attempt. |
| Mary Shelley's Frankenstein, `frankenstein` | 300 / 5400 | Left or Right, 4701–5400 | Left descended the stairs to another character. Right kept the player on the upper landing. |
| The Pirates of Dark Water, `pirates` | 150 / 6300 | Left or Right, 5551–5730 | Ren returned from dialogue and jumped the gap with B. Left turned back. Right led to a sword fight by 5850. |
| Bill's Tomato Game prototype, `tomato` | 175 / 4900 | Left or Right, 2450–2649 | The vine stage scrolled toward a bee or a flying pig by 2800. The opening truck scene had stayed still after the standard Start sequence. |
| Minnesota Fats – Pool Legend, `pool` | 150 / 7200 | Up or Down, 5401–5442 | A advanced the opening lag. At 5550 the cue angles differed. The ball positions diverged after the shot, then D. Wilson took a turn. |

For example, compare `pool-up-7200.pad` with `pool-down-7200.pad`
at pictures 37 and 40 (fields 5550 and 6000). The other pairs use
`left` and `right` in their names.

Across 34 exploratory and comparison runs, all 791 requested pictures
were complete with zero unmapped Z80 accesses. Each of the ten generated
tapes matched its single-frame run at the target, including the final
picture, retirement count and sound counters. Separate WAV runs used
Phantom Right, Frankenstein Left, Pirates Left, Tomato Right and Pool
Up. Both sides varied over the final second of each run. The sound
counters agreed with their picture series. These checks establish
early control. Later progression and hardware sound fidelity remain open.

## HardBall III

Al Michaels Announces HardBall III (USA, Europe) previously repeated
its initialization prompt even with a [board reset](README.md#schedule-a-board-reset)
at 901 or 1801. With the [odd-lane RAM](../../consoles/genesis/core/SRAM.md#backup-ram-without-a-header)
connected, no reset is needed. On export NTSC with both pads released,
the title was visible at 900. Resetting before field 1801 returned to
the publisher sequence at 1950, title at 3000 and attract mode at 4200.

For player control, start from power without a reset. Generate
`hardball-watch-3480` and `hardball-swing-3480` with
[`build/replays/omega-program --gameplay`](replays/main.omg). Both tap Start for six fields
every 90 fields from 300 through 1020, then B for six fields
every 120 fields from 1370 through 3050. Compare two runs with
`--series 12 3480` and 288,000,000 instructions. Keep both pads released
after those taps on one run. Hold B on P1 from 3232 through 3261 on
the other. At 3252 the Minnesota batter started swinging only on the
second run. At 3288 the control still held the bat back. Both went to
the fielding view, so the final picture alone misses the action.

Extending the six-field B taps through 3290 and sampling at 3600
recorded 31,078 writes and 59,236 reads in the save window. A local
diagnostic exported all 32,768 bytes, powered another board, imported
the data and reset it. The second board made two writes and 27,146
reads over 2400 fields with both pads released. The exported bytes
still matched. Season progress and in-game save selection remain open.
The 3600-field WAV varied over its last ten seconds. Its last second
was constant. FM and DAC counters matched the picture run.

Only this image changed its one-million-instruction report among
1,703 inputs compared with `5deb6f1d`. The four 6000-field anchor
pictures and sound counters matched.

## Region and menu checks

* Sensible Soccer - International Edition showed a region warning on
  export NTSC despite the UE header. Use `--pal --series 75 7350`,
  288,000,000 instructions and the `sensible-pal-left-7350` and
  `sensible-pal-right-7350` tapes from [`build/replays/omega-program --gameplay`](replays/main.omg).
  Both chose a friendly between Malta and Nigeria and matched at 4800.
  Steering from 4801 moved the view in opposite directions at 4875.
  Steering again from 5531 followed by B at 5760 put the ball near
  opposite corners at 5850. Play continued through 7350. A separate
  Right run through 6600 without the last B taps or third direction
  had varying FM and DAC output. Match completion and fidelity are open.
* Golden Axe III warned on export NTSC. With either `--japan` or
  `--pal`, the default `left-4200` and `right-4200` tapes matched
  at 3900 and moved the fighter to opposite sides at 4200. FM, DAC
  and PSG were active. Later stages remain open.
* Aerobiz and Aerobiz Supersonic were silent at 1800 on export NTSC.
  Both had FM and PSG activity by 4200. To continue past the intros,
  use six-field Start taps at 300 through 1020 every 90 fields and
  1850 through 4100 every 250. Tap C for six fields every 120 from
  4270 through 5350, then hold Right from 5551 through 5660. Leave
  both pads released otherwise. At 6600 Aerobiz showed player selection
  and Supersonic showed a map. The same tape reached the map in
  Asterix and the Power of the Gods. Strategy play and the first
  platform stage still need verification.

## Acclaim tournament boards

Blockbuster World Video Game Championship II previously drew blue
stripes at startup and stayed in the loop at `$80C` with no Z80
instructions. Both the 4 MiB tournament image and the 3 MiB standalone
NBA Jam Tournament Edition use the [same serial pins](../../consoles/genesis/core/SRAM.md#two-wire-eeprom).
Only Blockbuster changed its one-million-instruction report among 1,703
images compared with `55b04fa3`. Both versions reached the budget even
before the change. The four 6000-field anchor pictures and sound
counters matched.

Generate the pairs below with [`build/replays/omega-program --gameplay`](replays/main.omg).
Replace SIDE with `left` or `right`. Use export NTSC, 288,000,000
instructions and the indicated `--series` interval and target.

| Recording | Interval | Target | Observation |
| --- | ---: | ---: | --- |
| `blockbuster-SIDE-6300` | 90 | 6300 | Phoenix and Detroit matched at 5220. Johnson went to opposite sides at 5400. The camera followed different ends of the court at 5940. |
| `blockbuster-dredd-SIDE-18000` | 150 | 18000 | Both continued the Right run. Detroit won 16–0 at 12000. The tournament displayed the score at 12600 and loaded Judge Dredd. Start at 15380 entered the stage. |
| `jam-te-SIDE-9000` | 180 | 9000 | The standalone board reached Phoenix and Dallas. The runs matched at 7560, then diverged at 7920. Phoenix scored three on Right. An extra Start at 6300 paused play. |

In the second event the pictures matched at 16950. Left stayed at
the starting wall. Right moved along the platform, scoring 500 at
17100 and 2,000 by 17400. All three Right WAVs varied in the last
second and had FM, DAC and PSG activity over the run. Finishing the
second event, later standalone play and sound fidelity remain open.

In a separate 7200-field test, a local diagnostic counted 512 reads
and 524 writes at `$200000–$200001` on the tournament board. The
EEPROM stayed blank. The standalone board changed its 512 bytes of
save storage. Import into a fresh board, reset and 2400 fields with
both pads released preserved the exported bytes. In-game record
retrieval remains unverified.

## Delayed audio

The same generator, region and budget apply. These tests started
from recordings that had no sound activity at 1800.

* Use `foreman-williams-SIDE-6200` with `--series 200 6200`.
  In Foreman for Real both runs reached the exhibition at 5200.
  At 5600 the fighters were on opposite sides of the ring between
  runs. The timer advanced to 2:46 at 6200. The Right recording had
  FM and DAC activity. Later rounds remain open.
* Williams Arcade's Greatest Hits reached Defender with the same
  inputs. At 5600 the ships faced opposite directions. At 6200 the
  scores were 500 on Left and 325 on Right. Use the same interval and
  target with `defender-ii-SIDE-6200`, `joust-SIDE-6200`,
  `robotron-SIDE-6200` and `sinistar-SIDE-6200` for the other games.
  Each pair matched at 5200. At 6200 Defender II scored 200 versus
  150 and Sinistar scored 150 versus 450. The Joust riders were at
  opposite edges at 5600. Robotron showed Game Over on Right while
  Left was still active. Each Left run had DAC activity only.
  Later waves and two-player operation remain open.
* On both Zany Golf revisions press A to leave the Wacky Windmill
  instructions. Use `zany-pull-SIDE-3900` with `--series 60 3900`.
  The side names the pull, opposite to the initial ball motion.
  Both runs matched at 2040. At 2280 the balls were apart and four
  strokes remained. Each Right run had FM activity.
* Use `zany-second-SIDE-5700` with `--series 60 5700` to continue
  the Left putt. Both matched at 4020. Three strokes remained at
  4260 with the balls on different parts of the course. At 5700
  the Right pull had reached the lighthouse. Hole completion and
  later courses remain open.

All eight audio captures in this section had varying output in the
last second. Sound fidelity remains unverified.

Across the tournament and delayed audio checks, 49 runs completed
2,298 checkpoints with zero unmapped Z80 transfers. All 13 pairs
matched before the tested direction change and differed afterwards.
The 11 WAVs matched the picture runs' sound counters. No samples
reached the signed 16-bit limits.

## Virtua Racing

The USA cartridge used to stop at PC `$201F2` on a word write to
`$A15006` after 148,292 instructions. With the
[SVP board](../../consoles/genesis/core/svp/README.md), it reached the
million at `$FF0010`. This was the only changed report among 1,703
images compared with `b664cf15`. The Sonic, Ristar, Shinobi III and
Gunstar Heroes pictures and sound counters matched at 6000.

Generate the three tapes with [`build/replays/omega-program --gameplay`](replays/main.omg).
Use export NTSC, 288,000,000 instructions and `--series 90 4500` with
`virtua-left-4500` and `virtua-right-4500`. Both entered the Beginner
race and held B from 1700. All 25 pictures through 2250 matched.
Steer at 2291, 2911 and 3801 with a six-field A tap at 3500.

| Field | Left | Right |
| ---: | --- | --- |
| 2250 | 11th, 102 km/h | 11th, 102 km/h |
| 2340 | Turning toward the road | Turning onto the verge |
| 2610 | 14th, 244 km/h | 15th, 191 km/h |
| 3960 | Bridge, 166 km/h | Bridge, 220 km/h |
| 4500 | 129 km/h | 263 km/h |

Continue Right under power with `virtua-right-9600` and
`--series 300 9600`. All common samples through 4500 matched.
At 7200 the second lap was underway with a first lap of 1:27.40.
The timer expired and the result showed 16th place at 9000.
The Sega logo returned by 9600 after 2,299,979,859 DSP instructions.
Another tape with repeated Start presses showed pause and resume.

The 4500-field Right WAV contained 4,000,178 stereo frames. FM
and DAC were active. The last second varied and no sample hit the
signed 16-bit limits. SVP and Z80 reports matched the video run.
Five runs covered 182 pictures with no DSP instruction stop or
unmapped Z80 transfer.

For a local Genesis Plus GX comparison, keep the top three bits of
each RGB channel. The Right pictures matched exactly at 180, 900
(black), 1350, 1710, 2250 and 2610. At 1800, 2340, 3060, 3960 and
4500 they matched the preceding reference field instead. Timing,
audio fidelity, other courses and two-player operation remain open.

## Pause and character selection

Generate the [gameplay tapes](README.md#replay-two-controllers) with
`build/replays/omega-program --gameplay`. Use `--series 120 3600` with `resume-left-3600`
and `resume-right-3600`. Only Sonic Eraser needs `--japan` here.
The standard intro left the first three games paused. One more Start
at 1200 let play continue. The tapes first diverge at 2191 and
include a second direction hold with B at 2461.

| Cartridge | Visible response |
| --- | --- |
| After Burner II (USA, Europe) | The horizon banked in opposite directions at 2280. Both planes reached stage 2 by 3600. |
| Undead Line (translation) | Both runs showed Ready at 2280. By 2640 the player was on opposite edges. The final scores were 3,800 and 4,400. |
| Sonic Eraser (SegaNet translation) | The falling piece moved to opposite sides at 2280. Different stacks remained with 2:13 left. |
| The Adventures of Batman & Robin (USA) | Left kept Batman by the door. Right scrolled to the bins and into combat, scoring 300 by 2640. |
| Altered Beast (USA, Europe) | Both scored 400 before the split. Right took a hit at 2280 and stood among enemies at 3600 while Left was airborne. |

For **The Adventures of Mighty Max (USA)**, the standard 4200-field
tapes only changed character selection. Use `--series 150 6300` with
`mighty-max-left-6300` and `mighty-max-right-6300`. Both stood on the
same platform at 4500. Left reached a hint at 5100. Right moved toward
a gap and the timer reached 84 at 6300.

For **Alien Storm (World)** use `--series 150 3900` with
`alien-storm-left-3900` and `alien-storm-right-3900`. Both were fighting
near the left edge at 2550. Right reached the barrels at 2700 and
was still fighting there at 3900. Left stayed near the starting side.

## Phantasy Star II adventures

For all eight translated SegaNet adventures use `--series 150 4500`
and the `adventure-north-4500` and `adventure-east-4500` tapes on
export NTSC. Use C to advance the text. The only input difference is
a six-field Up or Right press at 3350 in Move. The first 22 pictures
matched in each pair. At 3900 one branch had moved while the other
still showed the original location. After B and Down, further C
presses exercised Look.

| Adventure | Direction | Observation on the advancing branch |
| --- | --- | --- |
| Amia | East | Passed the dome farm and examined the mountains. |
| Anne | East | Reached the passage with the pharmacy door. |
| Eusis | East | Entered the orphanage hallway and opened Look with Doors available. |
| Huey | North | Reached the crossroads and could inspect a sign. |
| Kinds | North | Reached a wall with an elevator to the north. |
| Nei | North | Entered Tree-lined Way with palm trees and houses in Look. |
| Rudger | North | Reached the road with the wall in Look. |
| Shilka | North | Left room 1457 and could inspect the floor. |

### Audio and replay checks

Across these 15 games the generated tapes matched all 30 local inputs
byte for byte. All paired screenshots matched before the first direction
change. Each pair differed during play at 2640, 4650, 2700 or 3900
as appropriate. No Z80 accesses were unmapped.

Repeat each Right recording with `--audio` at its full length. For
the adventures use East for Amia and Anne and North for the other
six, including the stationary branch for Eusis. All 15 WAV files
had varying samples in both channels in the last second. None reached
a signed 16-bit limit. The sound counters matched the picture runs.
All 15 used FM. The adventures also had PSG activity. These checks
cover early play. Later progression, saves and sound fidelity remain
unverified.

## Silent development builds

Use the default `right-4200` recording with `--series 600 4200`.
Run Fantastic Dizzy in PAL and the other seven in export NTSC.
All eight had zero FM, DAC and PSG activity. On a local Genesis Plus
GX comparison with the same inputs, audio peaked at 768 on the first
field. All samples after field six were zero, including the PAL run.

| Cartridge | Picture at 4200 |
| --- | --- |
| Combat Aces prototype | Player selection |
| Congo – The Game prototype | Boat on the river |
| Elite demo | Logo |
| Baby's Day Out (USA, Proto 1) | Help dialog |
| Fantastic Dizzy (USA, Europe, Beta) | Inventory in the treehouse |
| Lufia & the Fortress of Doom (USA, Proto) | Party near two chests |
| The Magic School Bus (USA, March 14 beta) | Moon blackboard |
| WWF WrestleMania – The Arcade Game (USA, Europe, Beta) | Wrestler selection |

Keeping the upper three bits of each RGB channel produced six exact
matches. Congo and Baby's Day Out showed the same scenes with 46,627
and 111 differing pixels respectively. These routes give no evidence
of missing sustained audio relative to the reference. Check later
gameplay before drawing conclusions about intended sound.

## SeaQuest DSV and CHK.W

Both 1800-field tapes on seaQuest DSV (USA) stopped at `$D55E`
after 9,208,938 instructions. The game doubles a word, checks it
against 64 with `CHK.W #64,D0` and uses the result to enter a
sequence of clears. With [Silicon's CHK.W](https://github.com/CathedralOS/Silicon/pull/168)
both runs completed 1800 fields and 18,557,925 instructions. The
original Start presses were too early to choose New Game.

Generate the [gameplay recordings](README.md#replay-two-controllers)
and use `--series 150 6000` with `seaquest-left-6000` and
`seaquest-right-6000`. The extra Start at 1200 opened the menu.
At 1800 the submarine entered the command simulation near Pearl
Harbor. The two runs matched through 4200 with 80% showing. Steering
at 4300 changed the heading by 4500. At 6000 the display showed
60% on Left and 55% on Right.

Both `--audio 6000` runs produced 5,333,571 stereo frames with FM,
DAC and PSG activity. The last second varied on both channels and
no samples reached either signed limit. Sound counters matched the
picture runs. Keeping three high bits per RGB channel, Right matched
a local Genesis Plus GX run at 600, 1200, 1800 and 2400. At 4200
the smaller craft was on the other side of the submarine. Later
timing, mission progression, passwords and sound fidelity remain open.

All 1,703 first-million reports were unchanged, including 1,695
instruction limits. The two explicit lane layouts still matched their
controls. The four anchor pictures and sound counters matched at 6000.

## From menus to controlled play

Run the following `--gameplay` pairs as `<name>-left-<fields>.pad`
and `<name>-right-<fields>.pad`. Only `dizzy-pal` needs `--pal`.
The last three pairs also vary vertical input, Up on Left and Down
on Right. The first direction in Congo is vertical.

| Name | Series interval | Fields | Last common sample before input | Observation |
| --- | ---: | ---: | ---: | --- |
| ninjas | 150 | 5400 | 4050 | 3 Ninjas Kick Back (USA) reached 60 points in the cave. Right reached 90 by 4350 and got a continue prompt at 5400. Left returned to the title. |
| dizzy-pal | 120 | 3600 | 1440 | Fantastic Dizzy beta left the inventory with Start at 1200. Left crossed the treehouse and reached the table. Right stayed at the door. |
| lufia | 100 | 3600 | 2400 | The Lufia prototype party moved down past two chests. Left turned toward the wall. Right crossed the cave toward a ladder. |
| congo | 100 | 3000 | 1000 | The Congo prototype boats separated by 1200. Left reached Game Over at 3000 while Right had returned to a publisher logo. |
| baby | 150 | 3600 | 2550 | Baby's Day Out prototype 1 split the screen. Left scrolled back to the stairs at 2700. Right stayed by the crates. |
| moon | 150 | 4200 | 2100 | The Magic School Bus March 14 beta left the Moon lesson with Start at 1200. Aiming moved the reticle to opposite edges. Both cleared the asteroids with scores of 50 and 40. |

Together with seaQuest these seven pairs covered 448 pictures. The
generated inputs matched the local recordings, the sampled pictures
matched before each split and no Z80 transfer was unmapped.

The Moon flight had FM, DAC and PSG activity after the earlier
[silent lesson](#silent-development-builds). The Right WAV still
varied in the last second. The longer ninjas Right route had FM
and DAC activity but ended in silence on Continue. Both WAV runs
matched their picture counters with no samples at the signed limits.

The other four routes had no active sound. Genesis Plus GX was
also silent after startup on Left for Congo, Dizzy and Baby's Day
Out and Right for Lufia. Dizzy and Lufia matched all six 600-field
picture samples after the same color conversion. Later levels and
intended sound remain unverified.

Combat Aces still cycled through player and connection choices.
The Elite demo reached a desk display but the tested directions
did not establish control. Two controllers reached an empty ring
in the WrestleMania arcade beta, also seen in Genesis Plus GX.

## Fighting game cartridge registers

Both original 1800-field recordings booted two unlicensed Taiwanese
fighters but stopped during round one. Both games reached the first
million with or without the [cartridge registers](../../consoles/genesis/core/SRAM.md#expansion-registers).

| Game | Previous stop | Observed change with the connected registers |
| --- | --- | --- |
| Soul Blade | Four empty reads beginning at `$400006`. The long read at PC `$9E6FE` used odd address `$37F03`. | The fixed outputs supplied the missing bytes. Both recordings reached 1800 with active FM and DAC. |
| Tekken Special | Writes at `$400000` and reads at `$400002` went to the empty window. A scan at PC `$A4C6C` reached `$800000`. | Reset and repeated input strobes populated the latch. Both recordings reached 1800 with active FM and DAC. |

Use `build/replays/omega-program --gameplay` and `--series 150 4500` with
`bout-left-4500` and `bout-right-4500` on export NTSC. Both pairs
matched through 1350. Starting at 1351, four horizontal holds
change direction. The same action buttons remain pressed on both
tapes. At 1500 the fighters were at different positions.

* Soul Blade Right showed a knockout at 2250 while Left was still
  fighting. Both played a second round. At 4500 Left showed a
  knockout and Right offered a continue.
* Tekken Special Left showed Time Up at 3300 while Right had
  started round two. Both were fighting at 4500.

The four WAV runs each produced 4,000,178 stereo frames. FM and DAC
were active and both channels varied in the last second. No sample
reached a signed limit. The sound reports matched the picture runs.
In a local Genesis Plus GX comparison all four matched at 600 and
750 after retaining the upper three bits per color channel. Combat
diverged later. For example, at 1350 Soul Blade already showed a
knockout in the reference. Round timing, sound fidelity, later
opponents and two-player controls need more testing.

The 12 local picture runs included four shorter 2400-field combat
checks. All 232 pictures were complete and no Z80 transfer was
unmapped. The 1,703 first-million reports, two explicit lane checks
and four 6000-field anchor pictures and sound counters were unchanged.

## Streets of Rage 3

Ten of eleven US images reached sustained Stage 1 combat and responded
to the second controller in Battle. Use `build/replays/omega-program --gameplay` on
export NTSC with `--series 150` and the length in the recording name.
The April 8 and later builds need longer to get through the introduction.

| Builds | Recording pair | Last matching sample | First different sample |
| --- | --- | ---: | ---: |
| March 8, 18, 28 and April 1, 4 | `streets-{left,right}-3600` | 2100 | 2250 |
| Same five | `streets-battle-{toward,away}-3600` | 1650 | 1800 |
| April 8, 11, 12, 13 and retail | `streets-{left,right}-4500` | 2700 | 2850 |
| Same five | `streets-battle-{toward,away}-4050` | 1950 | 2100 |

In Stage 1, changing pad one's horizontal holds changed Axel's
position and the ensuing fight. On March 18 his score at 3600
was 50 on Left and 200 on Right. In Battle, leave Axel's inputs
identical and change only Skate's horizontal direction on pad two.
Skate crossed the court and grappled Axel on Toward, scoring 80 or
150 depending on the revision. On Away the fighters stayed apart
and Skate scored zero. The 40 completed recordings yielded 1,050
pictures. All ten Stage 1 Right WAV runs matched the picture runs'
sound counters. FM, DAC and PSG were active, both channels varied in
the last second and no sample reached a signed limit. Later stages,
cooperative play and sound fidelity remain unverified.

### March 17 beta

On the local image with CRC32 `39AD962B`, both standard 1800-field
tapes stopped after 13,044,002 instructions. All four early recordings
above and separate selections of Blaze, Skate and Zan hit the same
address error. In Genesis Plus GX the standard control run matched
at 600, 750 and 900 after retaining the upper three bits per color
channel, then showed black at 1200 through 1800. The Stage 1 Right
run also showed black at 2400 and 3600.

At `$3647A` the program loads `$288C2A` into A1, adds the signed
word there, sets A2 to `$FFFFFA40` and calls `$22E2`. The word
is `$FFFF`, so `MOVE.L (A1)+,(A2)+` reads from odd address
`$288C29`. The entire range `$27DBE8` through `$2EFFFF` contains
`$FF`, even though the word sum from `$200` matches the header's
`$D333`. The other ten images use `$3534` at that offset and
read from `$28C15E`. The expected table is absent in this input.
Its origin is unknown. The address error remains visible.

## Completed FIFO sweep and retest

The earlier [FIFO](#retesting-later-stops) sweep finished with 1,643
distinct images after excluding duplicate payloads, firmware, utilities
and one truncated input. Of the two 1800-field recordings per image,
926 pairs ended on different multicolor pictures, 625 on identical
multicolor pictures and 54 had a single color on at least one tape.
Both tapes stopped on 36 images. Only movement stopped on two more.

At `91b6c75d` I replayed all 38 affected pairs on export NTSC with
matching image and tape hashes and a 288,000,000 instruction limit.
Of the 74 stopped runs, 58 reached field 1800. Both successful controls
also finished again, giving 30 complete pairs. The other eight stopped
on both inputs.

* The [two explicit lane layouts](#explicit-lane-replays) let both
  tapes reach 1800 for the Mortal Kombat and Phantasy Star IV betas.
* [Jurassic Park and NFL '95](#two-unresolved-address-errors) still
  hit address errors. Command & Conquer and the Beavis and Butt-Head
  beta still read [beyond their payloads](#retesting-later-stops).
* The [March 17 beta](#march-17-beta) lacks the offset table.
  [Ship](#remaining-groups) still reads the VDP data port in write mode.

The earlier successful pairs need separate regression coverage.
Differences at 1800 can be menu or demo changes. None of these
counts alone establishes control.

## Phantasy Star II

Use `build/replays/omega-program --gameplay` and `--series 150 6600` on export NTSC
with `mota-left-6600` and `mota-right-6600`. The July 28 beta,
original retail, Rev A and Steam Rev A all started a new game
with the default name. Rolf and Nei left home together. The first
31 samples matched within each pair. Five horizontal holds starting
at 4661 are the only differences in input.

* By 4800 the party was on opposite sides of the building.
  At 6450 Left was near the hospital. Its sign showed an H in
  the Steam release and a cross in the other three.
* Right left town and reached the world map. C opened the command
  menu in both locations. At 6600 all four Right pictures matched
  the corresponding local Genesis Plus GX runs after retaining
  the upper three bits per color channel. Some earlier samples
  differed, including the transitions during the opening.

All eight recordings completed with no unmapped Z80 accesses.
Each Right WAV had 5,866,928 stereo frames, active FM and DAC,
variation in both channels in the final second and no sample at
either signed limit. The audio counters matched the picture runs.

At 1800 all four images had initialized 8 KiB on the odd lane
from `$200001` through `$203FFF`. Each export differed from a fresh
board. Import into that board, reset and re-export matched byte
for byte, including after 2400 more fields with both pads released.
Restoring progress through Continue and sound fidelity remain unverified.

### Battles on Mota

Run the same four images on export NTSC with P2 released and the
[gameplay recordings](README.md#generate-the-regression-tapes). The
recordings extend `mota-right-6600`. All four pairs at each length
completed with FM and DAC activity and no unmapped Z80 transfers.

| Recordings | Interval | First P1 difference | First picture difference |
| --- | ---: | ---: | ---: |
| `mota-field-left-10500`, `mota-field-right-10500` | 75 | 7500 | 7575 |
| `mota-fight-12000`, `mota-wait-12000` | 150 | 8700 | 8850 |
| `mota-after-left-16200`, `mota-after-right-16200` | 150 | 14900 | 15000 |

For the first pair use a build with [startup blanking](#blank-pictures-before-mode-selection).
Left entered combat on the original release and both Rev A images.
The July 28 beta instead reached the item menu.

The next pair walks back and forth until the encounter. Both
recordings showed the same enemies through 8700. Only Fight taps C
starting at 8700. Wait remained at the battle prompt through 12000.
The beta faced three mosquitoes, Steam Rev A faced a mosquito and a
fire ant, and the other two builds faced three fire ants.

Both 16200 recordings continue Fight. On the beta, enemies were
gone at 12000 and the map was back at 12450. The other three were
already back on the map with a menu at 12000. After dismissing the
menus, steering from 14900 placed the party on opposite sides of
the trees in all four builds. Other battles and later areas remain open.

### Virtual Console Rev A

This image reaches the first million in the checksum loop. The
stored word at `$18E` is `$3792`, but adding the words from `$200`
through the declared end at `$CFFFF` gives `$BD58`. The branch
at `$250` takes the error path to `$2E6`, which fills the palette
with red and loops at `$302`. The Z80 never started. Both the probe
and Genesis Plus GX stayed red and silent through field 3600 with
the usual Start presses followed by six fields of B every 70 fields
from 1300 through 3470.

Retail Rev A ends at `$BFFFF` and sums to `$3792`. Within that
length only the declared end and 15 bytes starting at `$BFFF0`
differ in the Virtual Console image. The Steam version also has
a different sum, but its own code branches from `$232` to `$254`.
The probe leaves all three images unchanged.

## Direction changes before and after transitions

Use export NTSC, 288,000,000 instructions and the [recording comparison](README.md#compare-two-recordings).
The two new pairs come from `build/replays/omega-program --gameplay`. They reuse the
original inputs up to the indicated field, then add button presses
and vary only P1's horizontal direction.

| Pair | Series interval | Shared inputs | First direction change |
| --- | ---: | --- | ---: |
| `move-{left,right}-3600` | 300 | Starts with `move-1800` | 2701 |
| `{left,right}-6060` (default) | 300 | Starts with `right-4200` | 5941 |
| `late-{left,right}-7200` | 150 | Starts with `right-6060` | 6451 |

All five images below matched within each 3600-field pair through
2700 and differed at 3000, 3300 and 3600. The later comparisons
show why it matters when the player gets control.

* **B.O.B. Rev A** went back to the wall or fell into a pit at 3600.
  Both 6060 runs were respawning with two lives. At 6600 the new
  Left run stayed at the wall and Right scrolled into the corridor.
  Right was airborne at 6900. The beta still responded on both
  samples at 6000 and 6060.
* **Barney's Hide & Seek Game** found a child on Left or watered a
  flower on Right at 3600. The 7200 pair had already rescued one
  child. The balloon ride still matched at 6600. At 7200 Left was
  back near a tree and Right had found a second child above the log.
* **Captain America and the Avengers**, beta and retail, reached
  opposite sides of the street and scored zero on Left or 200 on
  Right at 3600. Both images also responded at 6060 and 6600.
  The beta had switched characters by 6000. P2 remains untested.
* **ClayFighter** showed 2,100 points on Left and 1,400 on Right
  at 3000. By 3300 Bad Mr. Frosty was standing on Left and down
  on Right. Both later pairs missed combat. The 6060 recordings
  ended on black after Continue, and the 7200 recordings returned
  to the menu.

The default 6060 pair also returned to startup in Alien Storm and
changed only the character selection arrow at 6000 in Mighty Max.
Use the [dedicated replays](#from-menus-to-controlled-play) for both.
Across 18 pairs the comparison checked 936 pictures. No pictures
differed before the input change and no Z80 transfer was unmapped.

The Right WAV runs at 7200 for B.O.B. Rev A and Barney, 6060 for
both Avengers images and 3600 for ClayFighter had FM and DAC activity
and both channels varied in the last second. A sixth run, ClayFighter
at 6060, ended in silence. All six matched the picture counters and
had no samples at the signed limits.

After retaining the upper three bits per channel, the final Right
pictures for B.O.B. Rev A at 7200 and both Avengers at 6060 matched
Genesis Plus GX. Barney also found the second child in the reference,
but the butterfly differed. ClayFighter showed the same score at
3000 with different animation timing. Later stages, timing and sound
fidelity need further testing.

## R.B.I. Baseball

Generate [the recordings](replays/routes.omg) with
`build/replays/omega-program --gameplay`. Run each Left/Right pair
on export NTSC with `--series 150` and a 288,000,000 instruction limit.
For example, the batting pair for R.B.I. 4 is `rbi4-left-4200.pad`
and `rbi4-right-4200.pad`. For pitching use `rbi4-pitch-left-11700.pad`
and `rbi4-pitch-right-11700.pad`. The beta uses the retail batting pair.

| Image | Batting prefix | Pitching prefix | Pitching target | First change to P1 while pitching |
| --- | --- | --- | ---: | ---: |
| R.B.I. 3 (July 18 beta) | rbi3 | rbi3-beta-pitch | 6900 | 4501 |
| R.B.I. 3 | rbi3 | rbi3-pitch | 6900 | 4501 |
| R.B.I. 4 | rbi4 | rbi4-pitch | 11700 | 9301 |
| R.B.I. '94 | rbi94 | rbi94-pitch | 14100 | 11701 |

The batting pairs first change P1 at field 1951. In the beta, Left
put the ball in play at 2250 while Right took an 89 MPH strike. The
retail pictures first differed at 2400. Left reached the bottom of
the first by 3750 while Right was still batting at 4200. In R.B.I. 4
the extra Start presses cleared pitcher selection. At 3450 Left showed
an out and Right showed the ball in play. In '94 the two positions
were visible for Polonia at 2100 and Easley at 3450.

The pitching pairs share the same batting inputs within each pair.
The first differing pictures showed the pitcher on opposite sides
of the mound at 4650, 9450 or 11850. In '94 the fielder was already
at the ball on Right at 12150 while still running toward it on Left.
All eight pairs matched at every checkpoint before the input changed.

The four Right batting runs had FM and DAC activity through the run
and zero unmapped Z80 accesses. The beta matched the reference at
4200, but retail 3 and 4 differed in timing. Full games, timing and
sound fidelity still need checking.

## J-Cart controller and serial reads

Run [paired captures](README.md#capture-paired-recordings-in-a-batch) with
`--pal --pairs 150`, `move-left-3600.pad` and `move-right-3600.pad`.
On `25f0b8c3` the early Pete Sampras Tennis image (MDST6636) had the
same picture from 300 through 3600, stuck on Challenge. Rev 1 reached
the court. The [cartridge port](../../consoles/genesis/core/SRAM.md#codemasters-and-j-cart)
replaces mirrored ROM reads on these boards.

With the port connected, all three Pete Sampras Tennis revisions and
Sampras Tennis 96 matched within each pair through 2700. P1 changes
at 2701. All six later pictures differed in each pair. At 2850 in the
first three games, the server moved toward the center on Left and
stayed by the right sideline on Right. In Sampras Tennis 96 the
players were in a rally at 15–15. Both branches of every game
reached 3600 with FM and DAC activity and no unmapped Z80 accesses.

Use the export NTSC [race inputs](#micro-machines-race-replays) with
300-field checkpoints. The first input change was at 3150. Each pair
first differed at 3300 and remained distinct through 4200. In Turbo
Tournament 96 the steered vehicle went into the water. In Military
the tank left the grid, and in Micro Machines 2 the vehicle reached
the edge of the rug. The released vehicles stayed at the grid. Super Skidmarks
changed a name on the registration screen. That comparison alone
does not show racing control.

The default NTSC million-instruction scan still reached budget on
1695 of 1703 images with all eight earlier stops unchanged. Only
eight reports changed, all on Codemasters boards (three Micro Machines
games, two Pete Sampras Tennis revisions, Sampras Tennis 96, Shane
Warne Cricket and Super Skidmarks). The early Pete Sampras Tennis
image needed a longer run to show the menu fix.

The four 6000-field anchors retained identical pictures and sound
counters. Multiplayer races, game-managed save persistence and
sound fidelity remain open.

### Super Skidmarks registration

Use the [four-controller replay](README.md#replay-four-j-cart-controllers)
on export NTSC with 150-field checkpoints through 4050. Keep
`left-4200.pad` on the console. For the cartridge use the two
`streets-battle-away-4050.pad` and `streets-battle-toward-4050.pad`
recordings from `--gameplay`. They vary only the horizontal input
on the second cartridge pad, starting at field 2011.

At 1200 the first and third rows accepted input while rows two and
four still prompted for Start. At 1500 the fourth row was active.
All 13 pictures through 1950 matched. At 2100 the fourth row showed
a preset name in the first run and a cursor in the second. The other
three rows still matched. All 14 pictures from 2100 through 4050
differed. Both runs produced FM and DAC activity with zero unmapped
Z80 accesses. This checks the two extra ports at registration only.

## Paired replay results

The pre-J-Cart [paired probe](https://github.com/CathedralOS/Nostalgia/pull/656)
ran two input recordings on each of 1,503 distinct cartridge payloads
from the local follow-up queues. These included 986 game candidates,
455 betas, 56 prototypes and six demos pending review. Exact copies
share one row. This subset excludes other images in the instruction
scan. It is not a retail compatibility percentage.

Use [paired captures](README.md#capture-paired-recordings-in-a-batch)
and [review each batch](README.md#review-a-batch) with the same inputs
and interval. The local manifests record the digest, inventory index,
path, region and argument order. The logs record both stops and sound
counters. The runs used export NTSC for 1,461 images, Japanese NTSC
for 27 and PAL for 15. The four Sonic Classic Collection images also
used `--jenesis`. P2 stayed released.

| P1 tapes | Checkpoint interval | First input difference | Images | Pictures differed | All matched | Incomplete |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `move-left-3600`, `move-right-3600` | 300 | 2701 | 1056 | 717 | 337 | 2 |
| `left-4200`, `right-4200` | 600 | 3951 | 447 | 68 | 379 | 0 |
| Total | | | 1503 | 785 | 716 | 2 |

The first pair came from `--gameplay` and the second from the default
[generator](README.md#generate-the-regression-tapes). In the 3600-field
group, 619 pairs differed at all three checkpoints after the first
input change, 59 at two and 39 at one. Comparing only the last picture
would miss 35 pairs. In the 4200-field group only the final checkpoint
followed the change. A different picture can be a menu selection or
a pause. Matching pictures can also mean the game needed another input.

### Pause and retry checks

The [reviewer](README.md#review-a-batch) exported a final picture for
each of the 716 matching pairs. Inspection suggested trying another
Start press on 124 distinct images, including 46 from the 3600-field
group and 72 from the 4200-field group on export NTSC. Six used
Japanese NTSC, two from the first group and four from the second.
These were candidates selected by eye. Revolution X, for example,
was showing opening text.

Use the [gameplay tapes](README.md#generate-the-regression-tapes)
with the intervals in the pause and retry table. With `resume`, 112
pairs differed at least once after field 2191. Of those, 96 differed
at all eight later checkpoints. All 248 runs reached 3600, recorded
some variation in mixed stereo and reported zero unmapped Z80 accesses.
The following follow-ups cover all 12 pairs that still matched.
Each row lists the first test here that produced a difference.

| Pair | Images | What changed |
| --- | ---: | --- |
| `resume-early` | 6 | Wings of Wor, Task Force Harrier EX and Insector X responded before the original comparison could catch them. Both Kid Chameleon builds moved in the woods. John Madden Football '92 first differed at 1890. |
| `flipper` | 3 | Crue Ball raised opposite flippers. Dino Land showed different scores and ball paths. At 1800 Hard Drivin' showed an off-road countdown on Left while Right stayed on the pavement. |
| `retry` | 1 | Revolution X reached the helicopter scene. The P1 crosshair moved to opposite edges. Both scores were still zero at 4500. |
| `assign` | 2 | The January 18 and 22 NBA Action '95 betas responded on court after [team selection](#nba-action-95-controller-assignment). |

In the original 1,503-image comparison, **909** now have a difference
on either the baseline or these pause follow-ups, **592** still match
on the baseline outside this selection and **2** had incomplete
captures. This tally excludes other follow-ups below. It measures
picture differences only. For example, Wrestle War differed on
`resume` at its continue prompt. With `flipper` the wrestlers were
still fighting on one side while the other offered a continue.

For **Kid Chameleon** (USA, Europe and the December 19 beta), both
`resume` inputs stopped varying the audio at 1441. The Blue Lake Woods
card stopped changing by 1620. Moving early delayed the card on Right
and kept Left in play through 3600. With `retry`, Start at 1800 cleared
the card. Both builds were back in play by 1890. The runs matched
through 2070 and differed at all 27 checkpoints from 2160 to 4500.
Right passed the bridge, while Left stayed near the opening trees.
Both branches still had varying stereo at 4500.

For a second control check, `resume-late` continues the same Right
recording before changing direction at 5041. Of 12 pairs, 11 differed
at all 12 checkpoints from 5220 through 7200. Ranger X had reached a
countdown followed by credits and matched throughout. Inspect the
late pictures before drawing conclusions.

* Both Jordan vs Bird images showed the red player on opposite sides
  again, with the clock running. NHLPA Hockey '93 and Rev A diverged
  in play. Rev A showed a goal on Right at 6660. Road Rash 3 steered
  toward different trees. Columns and its Sega Channel build stacked
  jewels in different columns. Shadow Dancer (World) scrolled toward
  the building on Right.
* X-Men 2 reached character selection on the common path. The late
  change moved the selection. Use `resume` for movement in the snow
  on retail and all 15 November 23 through December 16 betas.
* With `--japan`, Two Crude Dudes moved to different heights on the
  stairs before returning to the opening. The Sonic Eraser translation
  built different stacks and returned to the title, with the last
  varying audio at 6423 and 6363. The other 22 runs still varied at
  7200. Check the sound by ear before rating it.

### NBA Action '95 controller assignment

Use export NTSC, the named tape pair at 3600 and interval 90. Left
on the Controllers screen assigns P1 to the left team **on both
branches**. Without assignment, players can score while opposite
direction inputs produce the same pictures. A mistimed Left can
select a season instead. Check the screen before moving the pulse.

| Tape stem | Left fields | Extra Start after 1200 | Builds |
| --- | --- | --- | --- |
| `assign-early` | 550–557 | None | December 30, January 3, 8 and 12 |
| `assign` | 640–647 | None | January 18 and 22 |
| `assign-mid` | 550–557 and 730–737 | 1460–1465 | December 22, January 15 and 21 |
| `assign-late` | 905–914 | 1460–1465 | December 24, 29 and 31, January 24, both January 27 and both January 28 images, January 30, February 1 and retail |

All 20 builds matched through 2160. P1 first differed at 2191. The
players or camera then differed on court at every sample from 2250
through 3600. On January 18, different players drew a shot clock
violation at 3060. The January 22 Right branch showed a two-point
scoring message at 3600. The extra Start matters on the January 15
build. Without it, the pause menu was still up at 2160. All 40 runs
had varying stereo at 3600. This checks the opening quarter only.
Season play, saves and the earlier development builds' empty reads
remain separate checks.

### Coverage across follow-ups

The [coverage report](README.md#join-pair-logs-to-reviews) joined
the original 22 batches to their reviews and repeated the operation
on 190 local follow-up batches through the [Taz checks](#taz-frog-dude-and-the-flintstones).
The original counts reproduced exactly. The 632 follow-up pairs
included 627 complete captures and five invalid ones. They covered
261 paths and 260 distinct payloads, including games outside the
initial 1503. Multiple routes for one game count once per payload.

Of the 716 payloads whose original pictures all matched, **211**
showed at least one difference on these later recordings, including
the 124 pause checks. That brings the count with any difference to
996. The other 505 matches and two incomplete baseline pairs stay
separate. This comparison uses only these batches. It excludes
standalone retests, including the two [later fixes](#stops-during-longer-runs).
Menu responses and continue prompts are among the differences.

### Another Start press on the 505 matches

On the build before the [vertical scroll change](#outrun-and-top-gear-2),
repeat `resume-left-3600` and `resume-right-3600` at interval 120,
preserving the original region. The extra Start is at 1200 and the
first pad difference at 2191. Compare all 12 pictures from 2280
through 3600. Some games were also tested separately on other routes.

| Region | Pairs | Any difference | All matched | Incomplete |
| --- | ---: | ---: | ---: | ---: |
| Export NTSC | 491 | 188 | 302 | 1 |
| Japanese NTSC | 8 | 3 | 5 | 0 |
| PAL | 6 | 6 | 0 | 0 |
| Total | 505 | 197 | 307 | 1 |

Of the 197, 127 differed at every sample after the input split and
27 matched at the final sample. This brings the original 1503 to
1193 with a difference somewhere in the combined comparisons.
That includes menu changes and games with video defects. Of the
remaining 310, 307 matched again, one had an incomplete follow-up
and two had incomplete original captures.

Two later checks account for 16 of the 307 matching paths. The
[batting tests](#world-series-baseball-batting) covered nine original
betas, the original release and '96. The [street](#power-rangers-the-movie)
and [flight](#the-lawnmower-man) tests covered four more Movie builds
and The Lawnmower Man. The July 13 Movie beta had already differed.
Counting each original path once gives 1209 with some difference,
291 still matching and the same three incomplete comparisons.
These are replay coverage counts. They do not measure playability.

In [Legend of Wukong](#super-fighter-cartridge-replays) the probe
rejected the raster at field 480, row 206 of 224, before the input
split. A single-frame check repeated status 8. Interval 90 skipped
that checkpoint and both branches reached 3600 with the same village
conversation. The first varying audio field was 488. See the
[capture retest](#width-changes-during-blanking) below.

Of the 504 complete pairs, 16 were silent on both branches. Nine
images recorded dropped Z80 RAM writes. Both branches of each of
the nine still produced varying output. Check the individual
effects before treating these writes as lost sound.

| Images | Dropped transfers per branch |
| --- | ---: |
| Aquatic Games | 1 |
| Last Action Hero, The Smurfs Travel the World, Valis | 2 |
| European Club Soccer, World Trophy Soccer | 4 |
| Joe & Mac | 23 |
| Gain Ground retail and July 27 beta | 64 |

### Sound and display checks

All 3,006 branch reports recorded zero unmapped Z80 accesses. Both
branches of 33 images reported no active FM, DAC or PSG samples. In
26 of those 66 runs the Z80 retired no instructions. The other 40
executed Z80 code. In another 24 runs at least one sound source was
active despite zero retired Z80 instructions. Check both processors
and the displayed screen before classifying a sound failure.

For example, Sensible Soccer - International Edition reported six
key-ons in each run, the only two silent runs with key-ons. Both
showed a region warning, as did Golden Axe III. Asterix and the
Power of the Gods waited for a language choice on export NTSC.

Repeating the 4200 pair on PAL at `c255cc6b` restored FM and DAC
in Sensible Soccer and Golden Axe III. The former reached team
selection. In the latter the fighter moved to opposite sides and
PSG was also active. Asterix instead displayed a PAL/SECAM message
at all seven checkpoints and stayed silent. The [region test](#asterix-and-the-power-of-the-gods)
in that image rejects PAL. See the [region and menu checks](#region-and-menu-checks)
for longer routes. Sound activity does not establish the correct
instruments, pitch or synchronization.

Four of the 33 also had a single color at every sampled field on both
branches. These were Demolition Man (USA, Europe) beta, Richard Scarry's
Busytown (USA) August 26, 1994 beta Alt 1, Phantasy Star II (USA, Europe)
Rev A Virtual Console and Sonic Jam 6 (Taiwan). Demolition Man ran
the Z80 and wrote to the PSG four times per run. The other three
reported zero Z80 instructions. Two failed a cartridge checksum, one
needed [revision one](#revision-one-replays) and the Sonic Jam 6
cartridge remains unresolved. See the [startup checks](#startup-and-in-level-checks)
and [Virtual Console trace](#virtual-console-rev-a).

### Stops during longer runs

* NBA Live 98 (USA) reached setup at 2700. Left stopped at field 3316
  after 33,092,211 instructions. A separate `--series` run reproduced
  all 11 completed pictures and an address error at PC `$05E5D8`,
  opcode `$20D9`, address `$010201`. Right reached 3600. The same
  result persisted on `c255cc6b`. The [save window retest](#save-windows-after-a-cold-boot)
  cleared the stop.
* 16 Zhang Mahjong II stopped on both branches before the direction
  changed. The [cartridge fix](#partial-cartridge-outputs) on
  `c255cc6b` cleared this stop in a targeted retest. All 1,703
  default million-instruction reports matched the J-Cart build.

These counts preserve the original runs. The [J-Cart](#j-cart-controller-and-serial-reads)
and partial-output retests are separate. Confirm gameplay with a
repeatable action and an observable consequence in the game.

## Partial cartridge outputs

On 16 Zhang Mahjong II (Taiwan), use export NTSC, the `move-left-3600`
and `move-right-3600` recordings, and 300-field checkpoints. Both runs
previously stopped at 2381, before the inputs diverged. A separate
`--series` run on `2417db89` reproduced all seven completed pictures
and the read fault at PC `$1626`, opcode `$3039`, after 24,296,129
instructions. The board drives `$400004`. The CPU read `$400006`.

With [unconnected outputs](../../consoles/genesis/core/SRAM.md)
returning the prefetched word, each run logged one empty read at
`$400006` and reached 3600. The first nine pictures matched across
the pair. After P1 changed at 2701 the hand cursor pointed at
different tiles at 3000, 3300 and 3600. Both runs recorded FM, DAC
and PSG activity with no unmapped Z80 accesses. This demonstrates
tile selection movement. A completed hand and audio fidelity still
need verification.

## Save windows after a cold boot

NBA Live 98 (USA) tests `$203FFF` at `$0560FA`. With no save memory,
the fallback also fails and the game stores a negative base at
`$FFEF54`. The player record reader at `$054DF4` returns without
filling the destination. The caller masks a stale word to `$1FF`,
then uses the resulting table entry as a copy address. Connecting
the [cartridge RAM](../../consoles/genesis/core/SRAM.md#save-windows-detected-during-play)
lets both `move-left-3600` and `move-right-3600` runs reach setup
without changing 68000 address errors.

For each image below, run `move-left-3600` on export NTSC from blank
RAM. Export the save with `export_sram`, power the board again,
call `import_sram` before stepping, then repeat the same input.
Local bus counters count byte and word transfers separately. All
eight runs reached 3600 twice. The exported buffer, the reloaded
buffer and the final save had matching CRCs within each pair.

| Image | First run writes (odd byte / word) | After reload (odd byte / word) |
| --- | ---: | ---: |
| NBA Live 98 | 12 / 9329 | 12 / 441 |
| NHL 98 | 4 / 47976 | 0 / 0 |
| ATP Tour Championship Tennis, July 19 beta | 8192 / 0 | 0 / 0 |
| PGA Tour Golf, PGA07 | 56 / 5468 | 0 / 1454 |
| Might and Magic – Gates to Another World | 16304 / 0 | 0 / 0 |
| Starflight, original and Rev A, each | 4096 / 0 | 4096 / 0 |
| World Pro Baseball 94 | 0 / 4271 | 0 / 4271 |

Five images skipped some initialization on reload. Both Starflight
revisions and World Pro Baseball repeated their writes. The tennis
test below checks a changed record in the game. The other seven
still need the equivalent check.

All 1,703 default million-instruction reports matched `9aed446c`
with the same eight early stops. The four 6000-field anchor replays
also matched their previous pictures and probe logs.

## The Ooze and Sonic

We tested **42 images** with two independent direction changes during
play. The three-game lock-on bundle also ran with each alternate selection,
giving 44 cases. Each case used two pairs of [generated controller
tapes](README.md#generate-the-regression-tapes) on export NTSC with P2
released. Run `--pairs` and `--review` at the same interval. The second
pair starts from power-on and repeats one branch of the first pair exactly
before testing steering again. Only P1 direction differs within a pair.

All 176 runs reached their final field with varying stereo output, FM,
DAC and PSG activity and zero unmapped Z80 accesses. Mixed samples still
varied in the final field on 173 runs. The other three ended on the lives
screen in The Ooze, with the last variation at 6262 or 6265 of 6300.
These observations cover opening play. Sound fidelity, later levels and
loading saved progress still need separate checks.

### The Ooze

The original movements could switch Start to Options. Wait for each
confirmation through Toxic Dump, Part I and the DNA screen. The June 15,
19, 22 and 26 betas need one more Start press at 3860. Use `dump-beta`
and `dump-beta-late` for those four, and `dump` and `dump-late` for both
June 29 betas and retail. Sample every 90 fields.

* From field 4591, Left stayed by the rocks and Right scrolled away
  from the pipe. On Right, the first four builds reached a structure
  beside the water. The other three showed two lives left.
* Continue Left through 6300 and move Down. Changing direction at 6661
  changed how the ooze spread around the rocks beside the water.
  The camera stayed in the same area on this second test.

All seven differed at all 19 checkpoints from 4680 through 6300 and
all 26 from 6750 through 9000.

### Sonic platformers and Blue Sphere

Use `--jenesis` for the four Sonic Classic Collection images. Count
the Virtual Console three-game bundle once in the image total. Its
default, `--base` and `--slot2` runs matched the separate Sonic 3
combination, standalone Sonic & Knuckles and Sonic 2 combination
respectively, byte for byte across all 12 sampled picture streams.

| Pair and continuation | Cases | Images or selections |
| --- | ---: | --- |
| `resume`, `resume-late` | 12 | Sonic & Knuckles standalone (May 25, six June builds, retail and Collection), the separate Sonic 3 combination, the default bundle and its base selection |
| Same | 13 | Sonic 1 retail and Collection, Sonic 2 retail, Rev A, Rev B, the Rev A Virtual Console and Collection copies, September 18, 21, 22, both 24 builds and the undated September beta |
| `retry`, `retry-late` | 7 | Sonic 2 June, July, August 21 and September 14 betas, both Knuckles in Sonic 2 builds and the bundle's Sonic 2 selection |
| Same | 4 | Sonic 3 retail, Sega Channel and Collection, plus Sonic 3 Complete |
| `sphere`, `sphere-late` | 1 | Sonic & Knuckles with Sonic 1 attached |

For the **25 resume cases**, sample every 120 fields. All differed
at 12 of 12 checkpoints from 2280 through 3600 and 18 of 18 from
5160 through 7200. The May 25 build reached Angel Island after the
plane sequence. The June builds ran through Mushroom Hill. On Sonic 1
the later turn changed the route around the water in Green Hill.

For the **11 retry cases**, the extra Start at 1800 matters. In the
May 24 Knuckles beta the earlier tape even changed position and score
while the timer stayed at 0:04. With `retry` the timer advanced normally.
Sample every 90 fields. The three Sonic 3 releases first differed at
2700 after the introduction, the other eight at 2160. All remained
different through 4500 and again at all 30 checkpoints from 5490
through 8100. In Knuckles in Sonic 2, Right reached Game Over and
returned to the title while Left stayed in Emerald Hill. In Sonic 3,
Right progressed beyond the waterfall on Angel Island.

For **Blue Sphere**, sample every 45 fields. Both branches entered
the stage. The turns changed the paths through the spheres. Left
returned to the code screen while Right was still playing at 4500.
Repeating Right and then changing direction at 4591 changed when
the run ended. Pictures differed at all 47 checkpoints from 2430
through 4500 and all 38 from 4635 through 6300, including the code
screen after both runs ended.

### Spinball and the compilations

Use the same export NTSC setup with [generated pairs](README.md#generate-the-regression-tapes)
every 90 fields. Each continuation replays the original Right branch
before changing direction again.

| Images | Pair and continuation | Evidence |
| --- | --- | --- |
| Sonic Spinball, September 22 Sega Channel, October beta and retail | `retry`, `retry-late` | In all three, Left stayed by the water while Right entered the tables and hit a worm. On the next life Left showed 462,500 and Right 487,500 at 8100. |
| Sonic Classic Heroes | `retry`, `retry-late` | The team moved through Green Hill. Left restarted the act while Right kept going. |
| Sonic All-Stars and Sonic Compilation Rev A | `resume`, `resume-late` | Both ran Sonic 1. The second turn sent Left back toward the flowers while Right reached a loop. |

In Spinball the picture stayed common through 5940 after the second
change at 5401, then differed at all 24 checkpoints from 6030 through
8100. All three had FM and DAC activity with PSG writes but no active
PSG samples. Classic Heroes differed from 5490 through 8100. The other
two differed from 5130 through 7200. All 24 runs reached their target
without dropped sound RAM writes or unmapped Z80 accesses. Check the
other compilation selections separately.

## ATP Tour Championship Tennis

Use export NTSC and the [gameplay recordings](README.md#generate-the-regression-tapes).
Retail and the July 19, July 23, August 2, August 5, August 8 and
September 8 betas initialize four backup slots on a blank cartridge
and wait for C. The first four betas describe the slots as broken
and the last two and retail describe them as empty. Powering up with
the initialized 8192 bytes at field 301 skips this prompt on all seven.
The May 9 prototype goes straight to the introduction. The probe finds
no persistent device on that build.

### Exhibition singles

Use `--pairs 100` and `--review 100` on each pair. Append
`-left-FIELDS.pad` and `-right-FIELDS.pad` to the stems below.
The May prototype has an extra Practice entry. The first two
pairs use one player against the CPU on May 9, September 8 and
retail. July 19 through August 8 default to two human players.
P2 stays idle on the first two pairs.

| Builds | P1 at 6600 | P1 at 12600 | P2 at 14400 |
| --- | --- | --- | --- |
| May 9 | `serve-early` | `rally-early` | `return-early` |
| July 19 through August 8 | `serve` | `rally` | `return` |
| September 8 and retail | `serve` | `rally` | `return-retail` |

The first pair changes P1 at 4180. All eight builds matched through
4100 and differed at all 25 samples from 4200 through 6600. The player
at the near baseline moved to opposite sides of the court. The second
pair continues the Right recording with a new direction change at 6851.
All eight diverged at 6900. May 9 showed the scoreboard at 9700
and play resumed on the opposite end. September 8 and retail differed
at all 58 subsequent samples. On the five two-player builds the
branches differed from 6900 through 10500, then met at the same
stationary picture with P2 waiting to serve.

The third pair selects two players on every build. It continues
`rally-right` unchanged through 12600 on the five waiting builds.
P1 is identical across each pair. P2 moves at 12701 and presses C
from 12900. The near player moved to opposite sides, served and
advanced the score. All eight pairs matched through 12700 and
differed at every sample from 12800 through 14400. All 48
exhibition runs had FM, DAC and PSG activity and zero unmapped
Z80 accesses. Every P2 run had varying PCM after 14000.

### Saved player

Use two independent [cold boot runs](README.md#reload-a-cartridge-save-on-a-fresh-board)
on each of the seven builds with persistent storage.

~~~sh
build/genesis/omega-program --series 100 12000 game.zip build/empty.ppm 288000000 --reload 5401 --tape build/genesis/routes/tour-empty-12000.pad
build/genesis/omega-program --series 100 12000 game.zip build/saved.ppm 288000000 --reload 5401 --tape build/genesis/routes/tour-save-12000.pad
~~~

Both tapes create DEEDEE and allocate ten points to Serve Control.
Only the save tape presses C at 5030 and 5180 to confirm slot 1.
Both runs restore 8192 bytes and use identical input after power-on.
At 7000 the empty run shows four empty slots. The saved run lists
DEEDEE at rank 33 in slot 1. At 7600 it shows Serve Control 10.
Confirming the player leads to the tournament draw and a scored match.
All seven controls remained at the load screen. This verifies a player
record through the game's own menus. Later tournament saves, complete
sets, the four-player adapter and sound fidelity remain open.

## NBA Live 95 through 98

Use the [court recordings](README.md#generate-the-regression-tapes)
on export NTSC from a cold boot, sampling every 100 fields. Both
branches hold identical inputs through field 3700. P1 then holds
Left or Right for 140 fields, with the same button presses and
another five directional holds starting at 4430. P2 stays released.

Use `court-early` for 95. Its final Start press begins at 2690.
The longer setup opens instant replay in 95 and can leave the clock
at 4:57.3 while the pictures change. Use `court` for 96–98, with
the last Start at 3380. Stopping early in 96 leaves the player
choosing teams. In 98 it leaves the exhibition pairing on screen.

| Release | First differing field sampled | Different pictures out of 66 | Match evidence |
| --- | ---: | ---: | --- |
| 95 (USA, Europe) | 4500 | 22 | At 4900 Left showed a steal for Houston while Right had the marked guard moving upcourt. At 6600 the plays were at opposite baskets. |
| 96 (USA, Europe) | 3800 | 29 | After the Houston–Orlando tip the marked guard moved in opposite directions. At 6500 Left had the ball near the key while Right was inbounding under the basket. |
| 97 (USA, Europe) | 3800 | 29 | At 6600 Seattle led Chicago 2–0 on Left and 4–0 on Right. Different Chicago players had the ball. |
| 98 (USA) | 3800 | 29 | After the [save fix](#save-windows-after-a-cold-boot), Left ended with Seattle down 2–6 at 2:20. Right had Seattle ahead 4–0 at 2:24. |

All eight branches still showed motion at 6600. Each generated
5,866,928 stereo frames with FM and DAC activity and zero unmapped
Z80 accesses. These checks demonstrate control and scoring during
the first quarter. Audio fidelity, finishing a match, multiplayer
and restoring changed rosters remain open.

## Startup and in-level checks

Use the [paired recordings](README.md#generate-the-regression-tapes)
on export NTSC. All runs here used a released P2 and had zero unmapped
Z80 transfers. Sound counters cover the whole run. They cannot verify
the timing of a particular effect or the fidelity of the mix.

### Demolition Man

Use `--rev1` and `rooftops` for the USA/Europe beta and release.
The tapes extend the [revision one test](#revision-one-replays).
After the opening jumps both hold B for six fields every 37 fields.
At 3720 Left turns back and Right continues. In each build all 24
checkpoints through 3600 matched within the pair. The next 16 differed.
At 4200 Left was back by the previous roof and Right had reached the
health pickup area. At 6000 Left was still on the roof while Right
showed the continue prompt. All four runs had FM, DAC and PSG activity.

### Richard Scarry's Busytown

The local catalog labels seven USA betas and one release. With
`station`, the July 21, August 9, 15, 25 and regular August 26
betas and retail all entered the fire station. The August 17 beta
stayed paused on the town map. Use `station-resume` for that build,
adding Start at 4280–4285. In all seven successful pairs the pictures
matched through 5100 and differed at all 18 later checkpoints. At
6900 Left had reached the upstairs help phone and Right displayed
the fire hose label downstairs. All had FM, DAC and PSG activity.
The other activities and speech quality remain unchecked.

The August 26 **Alt 1** beta failed before the Z80 started. Its word
sum over `$200–$1FFFFF` is `$17B3`. At `$06B6` the CPU compares D1
with the stored `$8AA0`. The mismatch fills all 64 palette entries
with red and branches to itself at `$06D4`. At 5,500,000 instructions
the PC was still there with D1 equal to `$17B3`. All 69 checkpoints
on both branches were solid. The other August 26 image and retail
both sum to their stored `$7DB1`. Leave the images unchanged.

### Asterix and the Power of the Gods

The local (U) image reads `$A10001` at `$0B52`, masks with `$C0`
and branches to the warning if the result equals `$C0`. Export PAL
therefore shows the PAL/SECAM message and loops at `$0B9C`, confirmed
after 5,500,000 instructions. Export NTSC returns from the check.
This image sums to `$6309` against a stored `$6209`. The mismatch
alone does not establish a failed boot or the origin of the image.

On NTSC `station` selects different destinations at 5101. At 6000
Left showed the Roman camp at Laudanum and Right the Gaulish Forest.
Both reached their respective stages by 6900. Test direction again
*inside* each stage using the extensions below. The village route
enters separately. Each pair first runs right for 330 fields and
then changes only horizontal direction for 320 fields. All six runs
showed FM activity.

| Route | First changed input | First differing picture | Evidence of control |
| --- | ---: | ---: | --- |
| Village | 4131 | 4200 | At 4300 Left was on a platform by the roof while Right ran past the door. At 5500 the scores were 550 and 1070. |
| Camp | 7331 | 7400 | Left turned back past the lever while Right reached the gate. Seven samples differed through 8000. Both reached the same gate from 8100 onward. |
| Forest | 7331 | 7400 | At 7600 Left ran by the tree and Right reached the boar. At 8000 Right had lost a life. All 14 samples through 8700 differed. |

These checks leave stage completion, later maps and sound quality open.

## Interrupted sound driver uploads

Where in the World Is Carmen Sandiego can run the Z80 and accept
thousands of YM data writes without producing any sound. The startup
timing matters in both releases. Use export NTSC, revision zero,
`--series 120 1200` and a 288,000,000 instruction limit. Leave P2
released. On P1 press Start for six fields every 90 fields from the
indicated first press through the last press at or before field 1020.
The 300 run uses the first 1200 fields of `control-1800.pad`.

| Image | First Start | Dropped RAM writes | First address | Bank reads | FM key-ons | DAC writes |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| Brazil | 300 | 651 | `$A001B3` | 0 | 0 | 0 |
| Brazil | 130 | 0 | — | 13121 | 407 | 13118 |
| USA, Europe | 300 | 0 | — | 13121 | 407 | 13118 |
| USA, Europe | 130 | 645 | `$A001B9` | 0 | 0 | 0 |

In a local trace of the first run the MC68000 began the 1086-byte
driver copy at field phase 695832 master ticks. During vertical blank
the guest wrote zero to `$A11100` before resuming the copy. The next
write at phase 772559 targeted `$A001B3`. The remaining transfers
through `$A0043D` lacked a grant. The Z80 later executed zero-filled
RAM. With the earlier input, the copy started at phase 432560 and
finished without losing the bus. Both runs had zero unmapped Z80
transfers. The [probe](README.md) now counts the main CPU's dropped
RAM writes separately.

These are replay results on the current [bus timing model](../../consoles/genesis/PROVENANCE.md#sound-bus).
Whether the same interrupt overlaps the upload on hardware is open.
The four 6000-field anchors retained their pictures and sound reports.

### Witness interviews and flights

Generate the [investigation tapes](README.md#generate-the-regression-tapes)
and compare at 90-field intervals on export NTSC, revision zero.
Use `case-early` and `flight-early` for Brazil, `case` and `flight`
for USA, Europe. These start at 130 and 300 respectively, using the
two successful upload timings above. Enter a new detective, start
the assignment and open the investigation menu. At 3501 Up selected
the exit. Down led to a flight attendant in Buenos Aires and an
archivist in Moscow. Both Down runs advanced the clock from 9 to
11 a.m. and produced 884 fields with varying stereo output, compared
with 826 on Up. All 22 pictures from 3510 through 5400 differed.

Repeating Down and then changing the flight selection at 6211 gave
different destinations and local times by 7200.

| Starting city | Left | Right |
| --- | --- | --- |
| Buenos Aires | New York, 3 p.m. | Budapest, 4 p.m. |
| Moscow | New York, 4 p.m. | New Delhi, 2 p.m. |

Both pairs differed at all 31 checkpoints from 6300 through 9000.
The four flight runs each had 1070 fields with varying stereo output
and 38,581 DAC writes. None of the eight runs dropped sound RAM writes
or reported unmapped Z80 transfers. Warrant issuance, catching the
suspect, returning detectives and sound fidelity remain open.

## Where in Time Is Carmen Sandiego

Use the [time tapes](README.md#generate-the-regression-tapes) with
90-field checkpoints, export NTSC and P2 released. Take the elevator
to Personnel on floor two, sign up as a new detective and follow the
alert to Mexico. The two tests change only the direction at one point
in the case, keeping subsequent button presses identical.

* At field 10111 Left selected Travel. The detective went to France
  and learned about the suspect's hair from a witness. Right opened
  Data and changed a suspect detail while staying in Mexico. All
  48 checkpoints from 10170 to 14400 differed.
* Repeat Left through 14400. Reopen Search and change direction at
  14941. Up moved to Travel and the detective visited a different
  period in France. Down selected Informant and led to clues from
  a barber and a soldier. All 34 checkpoints from 15030 through
  18000 differed. Moving the pointer before reopening Search in
  an earlier trial changed only its position.

All four runs reached the target with varying stereo output through
the last field, active DAC and PSG samples, no dropped sound RAM
writes and no unmapped Z80 transfers. Completing the case and
resuming a career remain unchecked.

## Mixed output during replays

The [paired probe](README.md#capture-paired-recordings-in-a-batch)
counts video fields with variation in either mixed stereo channel.
These are observations from cold starts, with every field checked
even when the picture interval is longer. No audio files are needed.

Replaying all 33 [apparently silent images](#sound-and-display-checks)
with the original settings reproduced all 66 picture streams and
found zero varying fields on both branches. This covered 19 images
on the 3600 pair and 14 on the 4200 pair. There were no unmapped
Z80 transfers. The same 4200 pair on PAL instead of export NTSC
gave Golden Axe III 3683 varying fields from 289 through 4200 and
Sensible Soccer 3590 from 589 through 4200 on each branch. See the
[menu checks](#delayed-audio) for games waiting for other inputs.

### Sound bus checks on silent runs

Repeating those 33 pairs and ten audible comparisons with the
[sound RAM counter](README.md#capture-paired-recordings-in-a-batch)
preserved all 86 picture streams byte for byte. Only the
[Brazilian Carmen Sandiego release](#interrupted-sound-driver-uploads)
lost writes, 651 per branch starting at `$A001B3`. None of the 43
pairs reported an unmapped Z80 transfer.

The silent pairs fell into three groups. Each image gave the same
classification on both branches. Read these as final counters since
sound reset. A zero CPU count alone cannot rule out earlier execution.

| Images | Final report | Examples |
| ---: | --- | --- |
| 13 | Zero Z80 instructions, YM data writes and PSG writes | Frog Dude, both Dominus images, Ocean Flintstones |
| 5 | Z80 instructions but zero YM data and PSG writes | Batman & Robin April 6, Congo, Elite demo, Fantastic Dizzy beta, WWF WrestleMania beta |
| 15 | YM data or PSG writes with no variation in mixed output | March 9 Taz, R.B.I. 4, Golden Axe III on NTSC |

Only two silent pairs reported manual key activation or DAC data.
Golden Axe III wrote the DAC 782,775 times on each NTSC branch.
Sensible Soccer had six manual key activations on each. Both
reported zero active source samples on NTSC and varied on PAL.

In [R.B.I. 4](#rbi-baseball), `move` gave 746,885 YM data writes
per branch with no manual key activation or DAC data. At interval
150, `rbi4` cleared pitcher selection and gave 2775 varying fields
from 1426 through 4200 on both branches. The `rbi4-pitch` pair
also started varying at 1426 and gave 9429 / 8853 varying fields
through the 11700-field run. Both pairs had FM and DAC output.

### Gameplay and menu transitions

Use the [startup recordings](#startup-and-in-level-checks) with the
same region, revision and intervals. Both branches first varied on
the same field in each pair.

| Image and route | First | Varying fields, Left / Right | Last, Left / Right |
| --- | ---: | ---: | ---: |
| Demolition Man beta, revision one, rooftops | 243 | 5718 / 5578 | 6000 / 5860 |
| Busytown retail, station | 461 | 4944 / 4944 | 6900 / 6900 |
| Asterix (U), village | 1868 | 3519 / 3424 | 5500 / 5500 |

The continue prompt on the Demolition Man Right route coincided
with a quiet ending. In Asterix the first variation followed Start
at 1850. Repeating at interval 331 instead of 100 changed the shared
prefix from 4100 to 3972 fields but left both sound summaries and
instruction counts unchanged. All six original picture streams
matched the previous probe.

For the [four anchors](README.md#longer-gameplay-checks), use each
6000-field tape twice with interval 6000 to exercise full sharing.
Both copies of every final picture and all Z80 reports matched the
single-run baseline. Each signal still varied at field 6000.

| Image | First varying field | Number of varying fields |
| --- | ---: | ---: |
| Sonic The Hedgehog | 165 | 5551 |
| Ristar | 227 | 5394 |
| Shinobi III | 246 | 5712 |
| Gunstar Heroes | 682 | 5292 |

### Silent development images and comparisons

Use export NTSC, `move-left-3600` and `move-right-3600` at interval
300. The following early images had zero varying fields on both
branches. Each comparison image still varied at 3600. Both branches
agreed on the counts for each comparison. The menu timing and content
can differ by build. The numbers do not establish that an earlier
version contains or should play the same sound.

| Game | Silent image | Observed response | Comparison image | First / total varying fields |
| --- | --- | --- | --- | ---: |
| Adventures of Batman & Robin | April 6, 1995 | Debug X value reached `01E8` versus `0FE0`. | April 10 beta | 14 / 3578 |
| Barbie Super Model | June 30, 1993 | The driving scores diverged to 190 and 350. | USA retail | 344 / 3056 |
| F-15 Strike Eagle II | July 13, 1992 | The horizon banked in opposite directions. | USA retail | 404 / 3165 |
| Mighty Morphin Power Rangers | July 8, 1994 | At 3000 the ranger was standing on Left and knocked down on Right. | July 18 beta | 332 / 3269 |
| NBA Jam | April 1993 | The ball moved to opposite ends of the court. | USA/Europe original and Rev 1, each | 966 / 1956 |
| Puggsy | USA beta | Left climbed the stairs while Right stayed beside the ramp. | USA retail | 693 / 2771 |
| Wacky Worlds Creativity Studio | August 8, 1994 | Different positions on the planet selector. | August 17 beta | 325 / 2103 |

Frog Dude also scrolled in one direction while the other run stayed
at the bottom of the gap. Davis Cup World Tour Tennis 2 and both
Dominus images showed selection changes only. The March 9 Taz beta
remained on its actor status screen and the Ocean Flintstones
prototype showed the Quarry 1 password. Together with the seven
earlier images above, Demolition Man beta on revision zero and
Busytown Alt 1, these account for 15 of the 19 silent 3600 pairs.
The other four were Phantasy Star II Virtual Console, Sonic Jam 6,
R.B.I. Baseball 4 and [Where in the World Is Carmen Sandiego (Brazil)](#interrupted-sound-driver-uploads).
Check intended sound separately from the controller results.

### Taz, Frog Dude and The Flintstones

Use the [paired recordings](README.md#capture-paired-recordings-in-a-batch)
on export NTSC at interval 90 except for Quarry 1 at 30. Each second
pair preserves one complete first run, then changes P1 direction again.
The two picture columns give the first unequal field sampled in each
pair. The last column counts fields with varying mixed output in the
second pair, Left / Right. All dates for Escape from Mars are in 1994.

| Image | First pair → second pair | First picture | Second picture | Varying fields |
| --- | --- | ---: | ---: | ---: |
| Escape from Mars, March 9 | resume → resume-late | 2250 | 5130 | 0 / 0 |
| April 18 | resume-late → escape | 5130 | 7830 | 9498 / 9499 |
| May 9 | resume → resume-late | 2250 | 5130 | 6161 / 6172 |
| May 18 | resume → resume-late | 2250 | 5130 | 6565 / 6565 |
| May 23 | resume → resume-late | 2250 | 5130 | 6222 / 6235 |
| June 2 | resume → resume-late | 2250 | 5490 | 5358 / 5359 |
| June 7 | resume → resume-late | 2250 | 5490 | 5404 / 5404 |
| June 10 | resume → resume-late | 2250 | 5490 | 5401 / 5401 |
| June 14 | resume → resume-late | 2250 | 5130 | 6530 / 6529 |
| June 18 | resume → resume-late | 2250 | 5130 | 6525 / 6524 |
| June 20 | retry → retry-late | 2160 | 5490 | 6936 / 6944 |
| Taz in Escape from Mars, USA | resume → resume-late | 2520 | 5130 | 6349 / 6347 |
| Taz-Mania Beta 1 | retry → retry-west | 2160 | 5490 | 6396 / 6523 |
| Taz-Mania Beta 2 | retry → retry-west | 2160 | 5490 | 6385 / 6511 |
| Taz-Mania World | retry → retry-west | 2160 | 5490 | 6385 / 6511 |
| Frog Dude | resume → resume-late | 2250 | 5130 | 0 / 0 |
| The Flintstones, Taito November 5 beta | resume → resume-late | 2250 | 5130 | 6484 / 6484 |
| The Flintstones, Taito USA | resume → resume-late | 2250 | 5130 | 6497 / 6497 |
| The Flintstones, Ocean prototype | quarry → quarry-late | 1680 | 2820 | 0 / 0 |

Start at 1200 returned the March build to a grid of platforms.
Taz moved and spun on the grid. Neither branch produced a manual
key activation or DAC write through 7200 despite 4830 YM data and
432 PSG writes each. The April build was still showing the abduction
at 3600. By 5130 both paths were in the barred enclosure. Repeating
the direction test at 7741 moved Taz to opposite sides by 10800.

May 18 opened in a rocky landscape. Right descended from the ledge
while Left stayed near the starting point. May 9, May 23, June 14,
June 18 and USA retail scrolled along the barred enclosure. June 20
paused at 1200 and needed the additional Start at 1800.

**Visibility remains unresolved on June 2, 7 and 10.** Taz passed
behind striped tiles after the zoo sign. Left returned to the green
enemy by 7200 while Right stayed obscured. With `escape` continuing
Right, the next split at 7741 produced no visible difference until
9810. Taz briefly reappeared on Left at 10170. Check the same path
on a reference system before attributing the occlusion to the VDP.

In all three Taz-Mania builds, `retry-right` reached a continue
screen. Continuing Left instead kept the first area available.
Steering right at 5401 reached the waterfall again while Left
stayed on the starting side. The Taito games scrolled back to the
sign on Left and up to the wall on Right. Frog Dude returned to the
trees on Left and reached the pink passage on Right.

In the Ocean prototype, A launched Fred from the lower path.
Right crossed the gap on the second test and reached the slope
below the cliff before losing a life. Left returned to the dinosaur.
Both this prototype and Frog Dude ended with zero Z80 instructions
and zero YM data and PSG writes. Their intended audio is unknown.
These checks establish local control responses. Later levels, sound
fidelity and complete playability remain open.

### Davis Cup and Dominus

Use the same `resume` and `resume-late` pairs at interval 90.
In both the June 1993 Davis Cup Tennis beta and retail, the near
player moved across the baseline on clay. Pictures diverged at
2250 and again at 5130. The second pair produced 1872 / 1883
varying fields in the beta and 1935 / 1938 in retail. Verify a
return and point scoring separately.

On `resume`, both Davis Cup World Tour Tennis 2 and the July 28
Davis Cup II prototype stayed on the venue map. The two Dominus
images changed the chosen character on the council screen.
All four pairs remained silent through 3600. Match and campaign
entry remain open.

## OutRun and Top Gear 2

Both USA/Europe OutRun images, including the Sega Smash Pack version,
put sections of road in the sky. Use `resume` on export NTSC at
interval 120. At field 2160, the end of line 48 had plane B scroll
335, selecting row 383. The previous value 336 selected row 384.
The game decremented the offset again on successive lines. Reading
the [latched value](../../consoles/genesis/core/video/PLANES.md#vertical-scroll-during-raster-execution)
restored the blue sky above the palms. The car and HUD kept moving.

Use the following Left and Right pairs on both versions. Within each
row the recordings change direction with the same action buttons.
The counts and first differences agreed across the two versions.

| Pair | Fields | Interval | First input / picture difference | Unequal pictures | Varying sound fields, Left / Right |
| --- | ---: | ---: | ---: | ---: | ---: |
| resume | 3600 | 120 | 2191 / 2520 | 2 | 2769 / 2769 |
| resume-late | 7200 | 120 | 5041 / 5160 | 17 | 6289 / 6290 |
| virtua | 4500 | 90 | 2291 / 2340 | 25 | 3650 / 3660 |

At 2640 the cars hit palms on opposite sides. Continuing the same
Right input through 3600 and steering again at 5041 put one car
on the shoulder while the other was on the road at 5160. Both runs
eventually timed out. With B held from 1700 on `virtua`, steering
changed the road position and crash sequence through 4500. Check
the next stage and sound fidelity separately.

Top Gear 2 (USA) exercises a different boundary in 32-column mode.
The same `resume` check showed a black band above the horizon. An
intermediate implementation that sampled accepted CPU writes before
their FIFO slots produced streaks. At 2760 the sky is now continuous
behind the tachometer and course map. This is a demonstration with
Press Start visible. Skitchin' reached nickname entry and Turbo
OutRun paused at the start. The before and after processor and sound
reports for all three games matched. These pictures do not establish
race controls in those three games.

Across all 1703 files the default million-instruction reports matched
the [partial-output retest](#partial-cartridge-outputs). All four
6000-field anchor pictures and sound reports matched as well.

## Power Rangers The Movie

Use [the gameplay tapes](README.md) on export NTSC at interval 90.
On the July 17, 22 and 24, 1995 betas and USA retail, the black
picture at 3600 on `resume` is the fade after the opening crawl.
On retail `resume-late` the title appears before a two-player demo.
The July 13 beta instead has a stage selector. On `retry` the
directions can change the highlighted character without starting
a fight.

On all five builds `alley` presses Start at 1200 and every 180
fields from 1800 through 2880 after the usual introduction. Leave
P2 released. Both sides entered stage one. P1 first changes direction
at 3511. All 21 pictures from 3600 through 5400 differed. Left kept
the red player near the first storefront. Right scrolled down the
street to the purple enemies.

Continue Right with `alley-late`. After moving back toward the
enemies, vary horizontal direction at 6391 while keeping the same
vertical movement and A and C presses. In retail at 8370 an enemy
was down on Left and the player was airborne on Right. At 9000 the
player stood to the enemy's left on one branch and was being hit
against the right edge on the other.

| Build | First late picture difference | Varying audio fields through 5400 / 9000 on each branch |
| --- | ---: | ---: |
| July 13 | 6570 | 3864 / 7459 |
| July 17 | 6480 | 4018 / 7615 |
| July 22, July 24 and retail | 6480 | 4018 / 7608 |

All five still differed at 9000 with FM, DAC and PSG activity.
Check the stage exit, later fights, two-player control and sound
quality separately.

## The Lawnmower Man

On export NTSC the USA/Europe release paused at 1200 on `resume`.
The earlier recording showed vertical stripes across the Industrial
Zone. With [latched vertical scroll](../../consoles/genesis/core/video/PLANES.md#vertical-scroll-during-raster-execution)
the same scene shows a gray sky, dark obstacles and a white floor.
The 3600-field processor and audio counters matched the earlier run.

Omit the extra Start. Use interval 15 for `industrial-long-2250`
and `industrial-short-2250`. Both hold Down at 1051–1625, turn
right for 110 fields at 1081 and left at 1246. Long holds Left for
93 fields. Short releases it after 76. The first input difference
at 1322 changed the picture at 1335. At 2250 Long showed the zone
entry again and Short was still flying.

At interval 30, both `industrial-late` tapes continue Short. At
2251 steer Left or Right for 58 fields. The first different picture
was at 2280. At 2550 Left had returned to the zone entry and Right
was approaching another opening. Both eventually restarted.
FM and DAC were active on all four runs. Clearing the zone and
checking the side-scrolling stages remain open.

## Blank pictures before mode selection

On the original US Phantasy Star II, run `--frame 75` from power-on
on export NTSC with no input. All 224 rows were sampled, but the
probe used to stop at row zero with code 8. Both M4 and M5 are
clear while the display is off. The [background renderer](../../consoles/genesis/core/video/PLANES.md)
now produces a black 256×224 picture at 1,180,641 retired instructions.
It still rejects active output outside Mode 5.

The same stop interrupted a pair of 10500-field controller recordings
at their first 75-field checkpoint. With the change both runs completed
all 140 pictures per branch. All 70 pictures per branch sampled at
interval 150 on the previous build matched the even-numbered pictures
on the new one. The shared prefix changed from 7350 to 7425 fields.
Final CPU and sound counters agreed, as did the pictures and reports
from the four 6000-field regression runs.

## Width changes during blanking

On Legend of Wukong (World), the larger image, use export NTSC
and the `resume` pair with a 120-field interval. At 480 the field
opened at 320 pixels. Row 206 was a valid 256-pixel blank scanline.
The [probe](README.md) now writes that row's backdrop across the
picture. No change to the board or clock was needed.

The 320×224 black picture from `--frame 480` matched picture four
of `--series 120 600`. The five pictures matched the beginning of
the paired run. Both branches completed all 30 pictures through
3600 with 3071 varying sound fields each. Both reached the same
village conversation. At interval 90 both streams and the CPU and
sound reports matched the earlier build byte for byte. The four
6000-field anchor pictures and reports matched as well.

### Completing the earlier comparisons

Repeat the [two original stops](#stops-during-longer-runs) with
`move` at interval 300 on the same build. Both completed 3600
fields. The options menus in NBA Live 98 first differed at 3300.
In 16 Zhang Mahjong II the marker on the hand differed at 3000.
These stops had already been fixed separately. At interval 120
`resume` changed the NBA menu but left both Mahjong runs on a
portrait.

Keeping the earlier records and selecting one complete pair per
original path across these checks gives 1503 complete comparisons.
Of those, 1211 have at least one picture difference and 292 have
none. This combines multiple builds and routes. It includes menu
changes and excludes the other 200 library paths.

## Inventory comparison

Of 1703 paths, seven contain firmware and nine contain utilities or
peripheral software. Keep the other 1687 paths in scope, including
six demos pending review and one known truncated dump. The [original
1503](#completing-the-earlier-comparisons) and 39 further paths with
picture differences in earlier batches leave 145 to check.

On [the mixed-width build](https://github.com/CathedralOS/Nostalgia/pull/711),
use `--pairs 120` with the `--gameplay` recordings `resume-left-3600`
and `resume-right-3600`. P1 first changes between recordings at 2191.
Keep P2 released. Use export NTSC revision zero throughout, with
[`--md-tail` and `--block16`](#explicit-lane-replays) for the two split
images. [Join](README.md#join-pair-logs-to-reviews) each log to the
review of the same ordered batch. Of 71 game candidates, 50 betas and
24 prototypes, 81 pairs differed, 58 matched and six stopped.

All six stops came before the first input difference. They reproduce
the [earlier failures](#retesting-later-stops). The field is the
probe's reported stop field.

| Image | Field | What to check |
| --- | ---: | --- |
| NFL '95, August 17 Alt 1 | 3 | [Call beyond the image](#two-unresolved-address-errors) |
| Jurassic Park Rampage Edition, June 22 | 25 | [Misaligned data](#two-unresolved-address-errors) |
| Ship prototype | 411 | [VDP read while set to write](#remaining-groups) |
| Command & Conquer prototype | 456 | [Read beyond the payload](#retesting-later-stops) |
| Streets of Rage 3, March 17 | 1136 | [Missing offsets](#march-17-beta) |
| Beavis and Butt-Head beta | 1783 | [Truncated input](#truncated-split-dump) |

### Controls and sound

All 20 [Streets of Rage 3](#streets-of-rage-3) pairs on the other ten
builds reproduced the listed first differences at interval 150.
The final samples also differed in all 20. In retail Stage 1, Axel
was down on Left and standing among enemies on Right. In Battle,
changing only P2 brought Skate into a grapple or left him at the
opposite edge. Both branches of every pair had varying mixed output
and zero unmapped Z80 accesses.

Four of the 139 completed `resume` pairs had zero varying fields on
both branches. See the [silent development builds](#silent-development-builds)
for Combat Aces and Congo.
Keep the two other NTSC results alongside the following repeats.

* With `--pal`, The Pagemaster beta reached the Horror book map.
  The player moved toward the door on Right. Both branches had 2632
  varying fields.
* The October 18 X-Men 2 beta stayed blank and silent on PAL,
  Japanese NTSC and export NTSC revision one. With export NTSC
  revision zero and [experimental cartridge RAM](#volatile-cartridge-ram),
  `--ram128` gave different positions and scrolling with 3007 varying
  fields per branch. Physical cartridge wiring is unconfirmed.

Both repeat pairs first differed at 2280. A quiet ending on another
route can also reflect the input. Gunstar Heroes showed the same
paused scene and last varied at 1200 on `resume`. Its [dedicated
recording](#gameplay-and-menu-transitions) still had activity at 6000.

### Exact copies and totals

Group by SHA-256 of the uncompressed cartridge. Eight payloads each
had one path with a picture difference on `move` and another with
matching pictures on `resume`. Use `move-left-3600` and
`move-right-3600` with interval 300 on both copies. All 16 paths
differed between directions at 3000, 3300 and 3600. For a given
direction both copies produced identical picture streams in every
case. This adds eight paths and zero new payloads with differences.

Count each path once, retaining a complete pair with a difference
where available, then a complete match, then a stop. Repeat by
payload. Include the PAL and experimental RAM repeats above.

| Evidence across builds and recordings | Paths | Distinct payloads |
| --- | ---: | ---: |
| At least one picture difference | 1341 | 1306 |
| Complete but all sampled pictures matched between branches | 340 | 331 |
| Stopped | 6 | 6 |
| Firmware or utility, outside this comparison | 16 | 16 |
| Inventory | 1703 | 1659 |

Without the experimental X-Men 2 mapping, move one entry in each
column from differences to matches. These are comparison counts.
Menu selections, a pause or a changed demo can account for a
difference. Use game-specific recordings to check sustained play,
sound and required peripherals or saves.

### Following up the matching pictures

The [NFL '95 runs](#replaying-the-development-cartridges) give
differences on 16 previously matching paths. On the same build,
the following 15 pairs cover eight more. Use export NTSC revision
zero unless indicated. The interval is in fields.

| Image | Recordings and interval | Observation |
| --- | --- | --- |
| Golden Axe III | Default 4200 pair, 75, `--japan` | The fighter moved to opposite sides. Both runs had 3768 varying fields. |
| Sensible Soccer International Edition | `sensible-pal` 7350, 75, `--pal` | The view diverged at 4875. Both runs still showed play at 7350. |
| Demolition Man beta | `rooftops` 6000, 150, `--rev1` | Only Right showed the continue prompt at 6000. |
| Asterix | `camp` and `forest` 8700, 100 | Camp converged at the gate by 8100. Forest differed through 8700. |
| Lufia prototype | `lufia` 3600, 100 | The party reached different parts of the cave. Both runs remained [silent](#silent-development-builds). |
| Zany Golf, both revisions | `zany-pull` 3900 and `zany-second` 5700, 60 | Both putts changed the ball position. The Right pull on the second shot reached the lighthouse. |
| Williams Arcade's Greatest Hits | `foreman-williams`, `joust`, `defender-ii`, `sinistar`, `robotron` 6200, 200 | All five games differed after 5200 and produced varying output. Robotron showed Game Over earlier on Right. |

These 24 paths have 24 distinct payloads. With the same selections
as [above](#exact-copies-and-totals), 1365 paths (1330 payloads)
have a picture difference and 316 paths (307 payloads) still match.
The six probe stops are unchanged. The [August 17 stall](#august-17-stall)
is a separate failure within a completed recording. Retain that
failure even though a different sequence continues past it.

### Following up role-playing games

On the [eight SegaNet adventures](#phantasy-star-ii-adventures),
`adventure-north-4500` and `adventure-east-4500` differed at every
150-field checkpoint from 3450 through 4500. The four [Phantasy
Star II](#phantasy-star-ii) town pairs differed from 4800 through
6600. The [academy checks](#academy-save-and-cold-boot) added
seven more paths. All 19 pairs produced varying sound on both
branches and no unmapped Z80 transfers.

Each path had previously matched on the general recording. Adding
one difference per path and per distinct payload brings the
[comparison counts](#exact-copies-and-totals) to 1384 paths with
a difference (1349 payloads), 297 matches (288 payloads) and six
stops. Multiple battles and save tests on the same cartridge do
not increase the counts.

### Town movement and street combat

Generate the [gameplay recordings](README.md#generate-the-regression-tapes)
with `--gameplay`. Use export NTSC revision zero and `--pairs`
followed by `--review` at the same interval. Use Left then Right
for each direction pair. Fields start at one. The first picture
column gives the first sampled difference.

| Game | Recordings | Interval | First input difference | First picture |
| --- | --- | ---: | ---: | ---: |
| Phantasy Star III | `wedding-left-8100`, `wedding-right-8100` | 90 | 6500 | 6570 |
| Shining Force II, upstairs | `bowie-left-4500`, `bowie-right-4500` | 15 retail, 50 betas | 3250 | 3255 retail, 3300 betas |
| Shining Force II, outside | `morning-left-4800`, `morning-right-4800` | 30 | 4038 | 4050 |
| Shadowrun, hotel exit | `redmond-left-4800`, `redmond-right-4800` | 50 | 3101 | 3150 |
| Shadowrun, encounter | `redmond-fire-6300`, `redmond-wait-6300` | 50 | 3900 | 3950 |

**Phantasy Star III** reached the town on the USA/Europe/Korea
release and the Steam version. The hero walked in opposite directions,
turned south and continued along the trees. All 18 samples from
6570 through 8100 differed on each release. The two branches had
7504 fields of varying PCM each on the original and 7560 on Steam.

**Shining Force II** reached the bedroom on the US release and
the April 4 and June 7 betas. In the upstairs check, Left took
the stairs while Right stayed upstairs. At 3450 the hero was
missing from the upstairs picture on retail and June 7. A separate
`--frame 3450` with the Right tape reproduced both pictures. The cause of
that visibility issue is open. The outside pair
takes the stairs together, passes the conversation and leaves the
house. The hero moved to different positions by the trees.
All 26 samples from 4050 through 4800 differed on each build.

**Shadowrun** reached the street on both December betas (28 and
31), both January 25 betas and US retail. At the hotel, choose
Check Out and move up to Yes. Repeated confirmation alone can
leave the player changing attributes. Both street routes on
December 28 ended at the clinic, with 32 differences through 4700.
The other four builds differed on all 34 samples from 3150 to 4800.

For a separate combat check, follow the Left route and vary only
A from 3900. On retail the counter read 12 at 3900, 11 at 3950
and 10 at 4000 on Fire. Wait still had 12 at 4000. At 5500 all
five Wait runs showed the clinic message, while Fire stayed on
the street. Both recordings hold Down from 5500 through 5819.
All 48 samples from 3950 through 6300 differed on every build.
Retail had 4411 varying PCM fields on Fire and 3609 on Wait.

All 18 pairs completed with varying PCM on both sides and zero
unmapped Z80 transfers. Sound accuracy, saves and later progression
remain unverified. Adding one pair per distinct cartridge to the
[previous counts](#following-up-role-playing-games) gives 1394
paths with a picture difference (1359 payloads), 287 matches
(278 payloads) and six stops. These totals include menu changes
and the experimental X-Men 2 setting.

### Continuing all four anchors

Use the [gameplay generator](README.md#generate-the-regression-tapes)
and export NTSC revision zero. Run each pair with `--pairs` and
`--review` at the listed interval. Replace SIDE with `left` and
`right`. Both recordings extend the corresponding [6000-field
tape](README.md#longer-gameplay-checks). The original picture at
6000 matched in every case. Each pair differed at every checkpoint
from the first difference through the end. PCM counts give the
number of fields with changing samples on each branch.

| Game | Tape | Interval | First different picture | PCM fields | Control check |
| --- | --- | ---: | ---: | ---: | --- |
| Sonic The Hedgehog | `sonic-loop-SIDE-7200` | 40 | 6040 | 6751 | Left ran back from the loop and reached 33 rings. Right stayed at 28. |
| Ristar | `ristar-ledge-SIDE-7200` | 40 | 6040 | 6594 | Left moved back across the flowers. Right stayed near the ledge. |
| Shinobi III | `shinobi-woods-SIDE-7200` | 40 | 6040 | 6912 | Both started at 3700 points in the forest. Left finished at 3900 and Right at 4300. |
| Gunstar Heroes | `gunstar-return-SIDE-7800` | 50 | 6450 | 7072 | Both continued after defeat. Right reached the enemies first. Movement and firing continued through another direction change. |

For Gunstar Heroes both sides press Start at 6100 for six fields.
They first differ at 6401. All other pairs first differ at 6001.
All eight runs still had varying audio in the last field. The four
pairs had FM, DAC and PSG activity and zero unmapped Z80 transfers.
This checks ongoing activity and control. It leaves sound fidelity
and later stages open.

The general Gunstar Heroes recording paused. Seven more previously
matching paths had [gameplay recordings](README.md#generate-the-regression-tapes)
that reached different outcomes. Repeating them on the same probe
gave the following first differences.

| Recording | Interval | First different picture | Observation |
| --- | ---: | ---: | --- |
| `ninjas` 5400 | 150 | 4200 | 3 Ninjas Kick Back returned to the title on Left and offered Continue on Right. |
| `phantom` 5400 | 300 | 4800 | Phantom 2040 crossed the rooftop guard on Left. |
| `frankenstein` 5400 | 300 | 4800 | Only Left descended the stairs. |
| `blockbuster` 6300 | 90 | 5310 | The camera followed opposite ends of the court. |
| `jam-te` 9000 | 180 | 7740 | Phoenix scored three on Right. |
| `pool` 7200 | 150 | 5550 | The cue angles and subsequent ball positions differed on Up and Down. |
| `foreman-williams` 6200 | 200 | 5400 | The fighters changed sides while the clock ran down to 2:46. |

Add these seven pairs and Gunstar Heroes to the [town and combat
results](#town-movement-and-street-combat). The other three anchors
already had differences. The new totals are 1402 paths with a
difference (1367 payloads), 279 matches (270 payloads) and six stops.
These remain picture comparisons, including menu changes and the
experimental X-Men 2 configuration.

### Leaving the house and checking other controls

Generate the [gameplay recordings](README.md#generate-the-regression-tapes).
For each row, run `--pairs` then `--review` with the interval shown.
Use export NTSC revision zero. Compare Left with Right except for
the first row, which compares Door with Wait. Use `--md-tail` only
for the [Mortal Kombat World beta](#controller-checks-after-lane-conversion).
Each pair differed at every sample from the first listed picture
difference through its last field.

| Image | Tape prefix | Fields | Interval | First input difference | First picture difference |
| --- | --- | ---: | ---: | ---: | ---: |
| Pier Solar original and three reprints | `hoston-door`, `hoston-wait` | 9700 | 100 | 9200 | 9300 |
| Same four and the Extras copy | `hoston` | 15300 | 100 | 14050 | 14100 |
| Pier Solar beta | `hoston-beta` | 7050 | 75 | 4550 | 4575 |
| The Magic School Bus, April 25 and 28 betas and retail | `asteroids` | 4500 | 75 | 3151 | 3225 |
| Mortal Kombat World, World beta and Rev A beta | `kano` | 5250 | 50 | 4100 | 4150 |
| Technocop, September and September 12 betas and retail | `technocop` | 4200 | 50 | 1980 | 2000 |

* **Pier Solar** reproduced the [bed and doorway check](#t-5740-cartridge-replays).
  Continue from Door, trigger the conversation, then close the
  inventory. Left reached the village while Right stayed in the
  house. Reprint B and Extras gave identical picture streams for
  each direction. The beta uses A to advance dialogue. Left reached
  the doorway conversation while Right moved back toward the table.
* **The Magic School Bus** still showed the lesson with the March
  beta recording. Start at 2250 reached the flight to the Moon.
  The reticle moved to opposite sides and the asteroid fields diverged.
* **Mortal Kombat** started a one-player match against Sonya.
  Changing direction while continuing to attack changed the fight
  and the continue countdown. The World beta and retail produced
  identical streams per direction.
* **Technocop** displayed a dispatch while the car was stationary
  with A, B or C alone. Hold Up to accelerate. The steering sequence
  then changed collisions and the position of the car on the road.

For the four distinct [T-5740 releases](#t-5740-cartridge-replays),
run `--series 100 3700` twice with `--reload 2301`, once with
`pier-format-3700.pad` and once with `pier-skip-3700.pad`. Start
each run with blank storage. Use [the comparison tool](README.md#compare-two-recordings)
at interval 100. All eight runs restored 65536 bytes. With both pads
released after the cold boot, Format reached the title and Skip
asked for the language again. Character saves remain untested.

All 19 movement and combat pairs produced varying audio on both
sides with zero unmapped Z80 transfers. Later areas, other activities
and audio fidelity remain open. Counting the longer Pier Solar pair
once per path gives 15 newly different paths and 14 distinct payloads
across these four titles. The [comparison totals](#continuing-all-four-anchors)
now stand at 1417 paths with some difference (1381 payloads), 264
matches (256 payloads) and six stops. Menu changes and the experimental
X-Men 2 configuration are still included.

## Reproducing the six stops

Use export NTSC and `--pairs 120` with `resume-left-3600.pad` and
`resume-right-3600.pad`. All six stop before the first directional
input. Both branches agree with an independent `--series 120 3600`
run using the left tape and 288,000,000 instructions. The addresses
below are hexadecimal.

| Image | Field | PC | Opcode | Address | Reason |
| --- | ---: | --- | --- | --- | --- |
| NFL '95, August 17 Alt 1 | 3 | 00203300 | 4E75 | 001BBA69 | Address error |
| Jurassic Park Rampage Edition, June 22 | 25 | 001F59C0 | 2F74 | 00C0003F | Address error |
| Ship prototype | 411 | 0000D002 | 4279 | 00C00000 | Read fault |
| Command & Conquer | 456 | 0017F37C | 2028 | 00186329 | Address error |
| Streets of Rage 3, March 17 | 1136 | 000022E2 | 24D9 | 00288C29 | Address error |
| Beavis and Butt-Head beta | 1783 | 0001E4EE | 3A18 | 00800000 | Read fault |

To test the menu path, press Start at 300 and 550 for six fields each,
with Up for eight fields at 435. Ship selects one player and still
stops at 571, the same 21-field delay as the default two-player start.
Down in place of Up leads to a working options screen. Command &
Conquer stops at 616 with either direction, 66 fields after Start.
Using A or C instead of the second Start leaves the four landmarks
on screen through 2400. None of these menu paths demonstrates play.

## Leaving the opening areas

These pairs extend the [Super Fighter checks](#super-fighter-cartridge-replays)
beyond the opening conversations. Generate the [gameplay set](README.md),
use export NTSC with fresh saves and run `--pairs` and `--review` at
the indicated interval. For example, `castle` uses `castle-left-6300.pad`
and `castle-right-6300.pad`. The two inputs agree until the P1 field
shown. P2 stays released. Unlike the earlier manual inputs, overlapping
Start and C presses are held together.

| Pair | Fields | Interval | P1 | First picture difference | Images |
| --- | ---: | ---: | ---: | ---: | --- |
| castle | 6300 | 50 | 5410 | 5450 | Beggar Prince original, Rev 1 and Extras, Xin Qi Gai Wang Zi original, Alt 1 and beta |
| wukong | 9600 | 80 | 9170 | 9200 | Legend of Wukong World |
| wukong-short | 7800 | 60 | 7370 | 7380 | Legend of Wukong Extras, Wu Kong Wai Zhuan original and Alt 1 |
| surprise | 7500 | 50 | 6900 | 6950 | Star Odyssey release, Extras and January 16 beta |

* **Beggar Prince** — The character walks around the fountain.
  The original and the three Taiwan images reach the guards at
  the south gate. Left follows the wall toward a house. Right
  reaches the eastern corner. Rev 1 and Extras turn among the
  houses earlier and show different streets after the fork.
* **Legend of Wukong** — After the conversation, the character
  walks past the village houses and the display switches to a
  smaller world map. Left meets the trees next to the village.
  Right moves across open ground toward the water.
* **Star Odyssey** — Go above the desk, cross to the right and
  descend the stairs. C advances the birthday conversation but
  repeated presses open the item menu. B closes it. The character
  walks left through the dining room and down through the doorway.
  On the outdoor map Left approaches the fountain and Right heads
  toward the river.

Every sampled picture from the first difference to the endpoint
differed on all 13 pairs. Each branch produced varying stereo output
and logged zero unmapped Z80 accesses. The two Extras copies of
Beggar Prince and Star Odyssey matched Rev 1 and the USA, Europe release
respectively on both picture streams. Combat, sound fidelity and
in-game saves remain open.

These 13 paths represent 11 distinct payloads. Across the 1687
software candidates, 1430 paths now have some picture difference
(1392 payloads), 251 still match (245 payloads) and six stop. Keep
the 16 other inputs separate. The comparison
includes menu responses and the experimental X-Men 2 configuration.
It does not establish a playable game count.

## Timing the first controls

The 3600-field `resume` pair sometimes pauses play, sends directions
during a cutscene or misses the first chance to move before a loss.
For example, both Addams Family releases show PAUSE outside the
residence. The `porch` pair omits Start at 1200 and both respond.
Cliffhanger starts its fight with three late Start presses but pauses
on the fourth. Boogerman can change its title selection and then run
a demo. The `trash` pair selects the left bin and reaches Level 1.

Generate [gameplay recordings](README.md) and run export NTSC with
blank saves and P2 released. Use the interval below for both
`--pairs` and `--review`. The pair name and length specify the
files, for example `porch-left-3000.pad` and `porch-right-3000.pad`.
P1 gives the first field where the buttons differ.

| Pair | Fields | Interval | P1 | What changed during play |
| --- | ---: | ---: | ---: | --- |
| porch | 3000 | 30 | 1820 | Addams Family beta and retail move back toward the residence or out past the ghosts. Chiki Chiki Boys reaches different platforms. Marvel Land jumps toward the castle or past the hills. Wardner moves to opposite sides of the forest clearing. ESWAT Rev A reaches the raised platform on Right. Universal Soldier scrolls to different parts of the pit. |
| spikes | 4950 | 30 | 4431 | Aero the Acro-Bat lands on different sides of the ladder. |
| oasis | 5100 | 50 | 3650 | Beyond Oasis and the November 1 beta leave the beach. The player turns by the market stalls and approaches different sides of the building. |
| thaw | 4200 | 60 | 2950 | The April 26 Batman & Robin beta fights near different groups of enemies. Battletoads–Double Dragon moves across the ship and engages the first opponent. |
| cliff | 4500 | 50 | 2710 | In Cliffhanger the first opponent falls. Right reaches the next fight while Left stays near the edge. |
| yard-late | 5400 | 60 | 4080 | Aaahh!!! Real Monsters takes different paths along the slope after the lesson screen. |
| lagoon | 5100 | 60 | 3400 | Ariel the Little Mermaid and the Sega Channel image swim away from the reef or down beside it. |
| gallop | 3390 | 30 | 1400 | In Back to the Future III the horse jumps with B. The idle branch reaches the failure screen while the jumping branch is still riding at 3390. Neither shows a successful rescue. |
| rose | 9200 | 100 | 6980 | Belle's Quest returns to the house or enters town. In Roar of the Beast the player moves and fights after the retry prompt. Right scores 1250. |
| sortie | 2400 | 30 | 1140 | Elemental Master survives longer on Right. In Sagaia, both Sol-Deace releases and the July 22 Viewpoint beta the ship moves and scores diverge. In Lethal Enforcers II the sight moves across the bank and Right scores two. |
| mech | 2100 | 30 | 615 | In Final Zone the first visible difference comes at 1590. The mechs take different routes around a building as tanks approach. |
| trash | 4400 | 40 | 2900 | In Boogerman the character goes in opposite directions after respawning. Right reaches 200 points and loses another life. |
| sofa | 5800 | 50 | 4030 | In Beavis and Butt-Head both characters get up. Right reaches the bedroom while Left stays by the couch. |
| flippers | 3600 | 30 | 1380 | In Dragon's Revenge the ball travels through different parts of the table and the scores separate. |
| jetty | 10500 | 75 | 8600 | In Traysia, A accepts the save slot. Left walks past the Play House while Right leaves town and reaches the river. |

For `gallop` use **jump** and **idle** instead of left and right.
Only jump pulses B. For `flippers` use **hit** and **idle**. Both
launch with B and only hit operates A and C. The Lethal Enforcers II
test uses the controller sight. Light gun operation is still open.

All 30 images had differing pictures at the last checkpoint, with
varying stereo output and zero unmapped Z80 transfers on all 60
branches. Some end on a loss or continue screen. The movement,
combat and scoring observations rely on earlier checkpoints too.
Later levels, saves and sound fidelity remain unverified.

All 30 had distinct payloads. The [previous totals](#leaving-the-opening-areas)
now stand at 1460 paths with a difference (1422 payloads), 221 matches
(215 payloads) and six stops. These counts still include menu responses
and the experimental X-Men 2 configuration. Keep the other 16 inputs
separate from the 1687 software candidates.

## Checking audio during play

The [paired probe](README.md) recorded the first and last fields
with varying mixed output for 278 more paths. Repeat the original
`move` pair for 3600 fields at 300-field intervals (210 paths) or
the 4200-field left/right pair at 600-field intervals (68 paths).
Retain each image's original region.

* All 278 pairs still produced at least one differing picture.
  Across versions, both captured streams matched their earlier
  hashes for 249 paths. Both streams changed for 29 paths.
  Turbo Tournament 96 on PAL reached name entry instead of racing.
  Other changes include sky colors in the Nigel Mansell releases
  and a different timing of dialogue in Comix Zone. Exact visual
  fidelity remains open.
* For 259 paths both branches had varying output at or after the
  first input difference. For 16 the last variation was earlier.
  Baby's Day Out (Proto 1), the April 6 Adventures of Batman & Robin
  beta and the June 30 Barbie Super Model beta had none in either
  branch. Silence during a short recording needs a follow-up.

The short `resume` control shows why timing matters. On both branches
the last variation was at 3600 for Sonic, Ristar and Shinobi III, but
at 1200 for Gunstar Heroes, which paused. The longer Gunstar replay
went through 7800 with varying output at the last field.

### PAL races after the J-Cart changes

On PAL, replaying `move` through 3600 with 300-field checkpoints
changed the name in Turbo Tournament 96. The older recording
had reached a race. Repeating the [earlier PAL sequence](#micro-machines-race-replays)
with Start at 2700 paused Turbo Tournament 96 and Micro Machines 2.

Use `--pal` with `--pairs 75`. Compare `heat-idle-5400.pad` and
`heat-right-5400.pad` for those two games. Use `tank-idle-5400.pad`
and `tank-right-5400.pad` for Military. End Start presses at 2430 for
`heat` and 2160 for `tank`. Keep both B sequences through 2880.
At 3150 release the pad or hold B and periodically steer right.
The first differing sample was at 3225 on all three.

| Game | Different samples | Last difference | Observation |
| --- | ---: | ---: | --- |
| Turbo Tournament 96 | 30 | 5400 | The car enters the water and returns to the grass. The idle car stays at the grid. |
| Micro Machines 2 | 17 | 4425 | The cars take different paths across the rug. Both screens go black at 4500, then show a failed qualification at 4575. |
| Military | 25 | 5025 | The moving tank passes the bridge and reaches the hay bales. Both runs reach the standings. |

These runs exercise P1 only. They do not resolve the change in
timing since the earlier capture or verify the extra ports.

### College Football's National Championship kickoffs

In the first seven betas the 4200-field pair changed options.
Both branches last produced varying audio at 3374, before the
input change at 3951. To [assign P1](#assigning-a-player-in-college-football)
in all 20 builds, select the home side when the players emerge from
the tunnel. Check that the yellow ring moves to the right.
Automatic play can reach the field with both players unassigned.

Use export NTSC with `--pairs 50`, for example
`bowl-early-left-5100.pad` and `bowl-early-right-5100.pad`. The
setup is identical within each pair. Change direction at 3050.

| Builds | Pair | First different field sampled | On-field evidence |
| --- | --- | ---: | --- |
| April 13–May 11 (7) | `bowl-early` | 3500 | Different return paths, including fumble recoveries on Left in some builds. |
| May 17–June 7 (7) | `bowl-middle` | 3100 | Returns toward opposite sides, then different passing or rushing plays. |
| June 8–20 (5) | `bowl-late` | 3100 | The June 14 beta reaches a touchback on Left and an extra point on Right. |
| Retail (1) | `bowl-late` | 3200 | The play after the return ends at play selection on Left and an official on Right. |

Every football pair still differed at 5100. The last Left sample in
the June 18 and 20 builds was solid during a transition. Check the
previous plays too. All 46 branches across the 23 football and racing
images had varying output at the last field and zero unmapped Z80
transfers. Full games, saves and sound fidelity remain unverified.

The [picture comparison totals](#leaving-the-opening-areas) remain
1460 different, 221 matching and six stopped across 1687 candidates.
Using the play recordings above in preference to the earlier runs,
1189 paths have varying output on both branches, 22 have none, 470
completed without audio measurements and six stopped. These counts
describe the selected recordings.

## Audio coverage across the library

Repeat the export NTSC `move` comparison for 3600 fields at 300-field
intervals on the [remaining images](#checking-audio-during-play).
The last 471 pairs included 470 with missing measurements and one
NTSC comparison for Micro Machines 2, already measured on PAL.

* All 471 pairs still had different pictures after the P1 split.
  In 429 cases both streams matched the earlier hashes. In 41 both
  changed, and in Pete Sampras Tennis Rev 2 (MDSTEE13) one changed.
  Examples include sky colors in Lotus II and Lotus Turbo Challenge.
  Micro Machines 2 stopped at name entry instead of reaching the rug.
  Keep the [PAL race](#pal-races-after-the-j-cart-changes) as the
  selected pair. The change in NTSC timing still needs investigation.
* In 452 pairs the mixed output varied at or after the input change
  on both branches. In 14, variation ended earlier on at least one.
  Five had no variation on either branch. These were the July 13 F-15
  Strike Eagle II beta, July 8 Mighty Morphin Power Rangers beta,
  April NBA Jam beta, Puggsy beta and August 8 Wacky Worlds beta.
  Check [comparisons with other revisions](#silent-development-images-and-comparisons)
  before attributing missing audio to a shared hardware fault.

### Rechecking early silence with P1

On `resume` at 120-field intervals, 19 pairs had identical pictures
and stopped producing varying audio before P1 changed at 2191.
Several displayed a pause screen after Start at 1200. Use `--gameplay`
to generate the inputs below. With export NTSC unless specified,
pass the interval to both `--pairs` and `--review`. File names end in
the direction and length, for example `slope-left-3600.pad`.
The split is the first field with different P1 input. P2 is released.

| Pair | Fields | Interval | Split | What to check |
| --- | ---: | ---: | ---: | --- |
| porch | 3000 | 30 | 1820 | Battle Mania Daiginjou translation flies to opposite edges before game over. NBA Action '94 players move to different positions on the court. Both Super Fantasy Zone Genesis Mini releases scroll and fire in opposite directions. Use `--japan` for the Japanese version. |
| jetty | 10500 | 75 | 8600 | The January 22 Traysia beta passes the Play House on Left and reaches the river on Right. |
| slope | 3600 | 40 | 1950 | Hold A to accelerate. Race Drivin' leaves the road at different positions. MiG-29 steers off opposite sides of the runway. Check flight separately. |
| boulevard | 3150 | 35 | 1280 | Use `up` and `down`. The Barbie Super Model car changes lanes through traffic. |
| runway | 4200 | 50 | 1260 | In Winter Olympic Games, one skier hits the trees while the other passes a gate. Both are disqualified. Compare 1300–1750, before the results agree. |
| coin | 5400 | 60 | 3680 | Unnecessary Roughness '95 leaves the huddle. The Right run shows a fumble and the next lineup differs. |
| target | 3300 | 30 | 1340 | In Summer Challenge, Left with B releases arrows while Right with C waits at the line. The test changes both direction and button. |
| fairway | 7200 | 75 | 3910 | In PGA Tour Golf II and Rev A, Left hits water and prompts for a drop or rehit. Right stays in play. Rev A reports 132 yards. |
| agent | 6600 | 75 | 4470 | X-Perts leaves the station map. Left enters combat while Right stays by the airlock. |
| orbit | 6900 | 75 | 4720 | WarpSpeed leaves the hangar. The star field moves in different directions in the cockpit. |
| comic | 4050 | 45 | 2430 | In the May 26 Comix Zone beta the character moves on Left. On Right the last visible change is at 2610 despite varying audio through 4050. |

The same `comic` inputs on the May 30 beta and retail release reach
combat in the next room on Right. Both continue to change through
4050. This leaves the cause of the May 26 stall unresolved.

All 32 branches had varying audio after the split and zero unmapped
Z80 transfers. The two Tecmo Super Bowl builds stayed in setup and
the Pelé beta still showed its work-in-progress formation screen.
Keep these three pairs in the matching group. The short skiing run,
cockpit tests and first room leave sustained control open.

### When steering works but the clock stays still

The original `move` pair had three different pictures in each of
these four images. Yet OutRun 2019 stayed at READY with zero speed,
and the Lemmings clock stopped at 4:58 while its cursor still moved.
Holding A on `slope` or moving the cursor on `porch` reproduced the
early cutoff. Use shorter Start sequences on export NTSC.

* **OutRun 2019 beta and retail** — With `highway` through 4200 at
  interval 50, press Start every 90 fields from 300 through 660.
  Ending at 570 on `congo` left retail at stage selection. Hold B
  from 1560. Steering changes at 2340 and all 38 samples from 2350
  through 4200 differ in both builds. Cars leave the tunnel, enter
  traffic and hit different obstacles. The last audio variation
  moved from 1012 in the beta and 1009 in retail to 4200 in both.
* **Lemmings and Rev A** — Use `congo` through 3000 at interval 40.
  End Start at 570 and change P1 at 1001. The cursor moves across
  the level, the clock counts down and lemmings leave the hatch.
  Each pair first differs at 1760. Varying audio now runs through
  field 3000 instead of ending at 1037. Verify skill assignment
  and completing the level separately.

### Selected results after the audio checks

Use the 20 follow-up pairs above in preference to the earlier ones.
All 1681 completed pairs now have measurements on both branches.
The six stops lack a completed comparison. Continue to keep the
other 16 inputs outside the 1687 software candidates.

| Picture comparison | Paths | Distinct payloads |
| --- | ---: | ---: |
| At least one different picture | 1476 | 1438 |
| All pictures equal | 205 | 199 |
| Stopped | 6 | 6 |

Of the 1654 paths with varying audio on both branches, 1604 still
had variation on both at or after the input change. For 36 paths
both branches stopped varying earlier, and for 14 only one did.
The other 27 completed pairs had no variation on either branch.
These figures include menu responses and the experimental X-Men 2
configuration. They do not establish sound fidelity or sustained play.

## Six-button controls

Run the [two-pad six-button check](README.md#replay-six-button-controllers)
twice on export NTSC with `move-left-3600.pad` on both runs. Supply
`six-idle-3600.pad` and `six-x-3600.pad` as the respective extra inputs.
P1 presses X for six fields every 31 fields starting at field 1600.
P2's extra buttons remain released. Compare the two independent series
with the extra tapes in the input positions of `--compare`. Every pair
matched through field 1560, the last sample before the first X press.

| Image | First different field | Different pictures of 60 | Observation |
| --- | ---: | ---: | --- |
| Street Fighter II' Champion Edition, July 30 beta | 1680 | 33 | Ryu's attacks changed his score and the round progression. |
| Street Fighter II' Special Champion Edition, USA and Virtual Console | 1680 | 33 each | Ryu and Dhalsim moved to different parts of the stage. |
| Super Street Fighter II, USA and Virtual Console | 1740 | 32 each | The fights diverged against Dee Jay and Zangief respectively. |
| Mortal Kombat 3 | 1920 | 29 | The first difference came during setup. The two fights started at different times. |
| Mortal Kombat II | None | 0 | Both runs reached the fight. This route did not isolate an X response. |
| Eternal Champions | None | 0 | Both showed the introduction. |

Repeating the two matches with `resume-left-3600.pad` reached a fight
in Mortal Kombat II and the main menu in Eternal Champions. Both pairs
again matched at all 60 samples. The first 3600 fields of
`agent-left-6600.pad` also matched in both games. Mortal Kombat II
advanced to the next round and Eternal Champions reached Practice Options.
Try another extra button in the former and navigate past setup in the latter.

These are eight image paths. Five showed differences during a fight and
one responded before combat. All six still differed at field 3600. This
checks a single extra input. Other button bindings, latency and audio
fidelity remain open. Keep these checks separate from the three-button
inventory totals.

With three-button pads, the two `resume` runs at 3600 fields for Sonic,
Ristar, Shinobi III and Gunstar Heroes kept the previous picture hashes
and sound counters. The longer `gunstar-return` pair also matched its
baseline through field 7800. Both branches had varying PCM through the
last field and the first different picture after continuing was at 6450.

## Checking extra buttons during combat

Use [paired six-button captures](README.md#replay-six-button-controllers)
on export NTSC, every 40 fields through 4800. Compare `arena-idle-4800.pad`
against each of `arena-x-4800.pad`, `arena-y-4800.pad` and `arena-z-4800.pad`.
Each presses one P1 button for ten fields every 41 fields from 3110.
Both branches share the first 3080 fields. The counts below are per
button out of 120 pictures. The system tape stays the same within each pair.

| Game and system tape | First different field | X | Y | Z | Observed response |
| --- | ---: | ---: | ---: | ---: | --- |
| Eternal Champions, `spar-left-4800.pad` | 3160 | 42 | 42 | 42 | The fight diverged after the opening exchange. |
| Mortal Kombat II, `extra-default-4800.pad` | None | 0 | 0 | 0 | P1 stayed on Activator. |
| Mortal Kombat II, `extra-six-4800.pad` | 3200 | 40 | 41 | 41 | Liu Kang punched with X, blocked with Y and kicked with Z against Baraka. |
| Mortal Kombat 3, `agent-left-6600.pad` | 3160 | 38 | 38 | 38 | The second round had already started when the fighters diverged. |

Mortal Kombat II needs a selection in Options → Extra Controls.
The two `extra` tapes differ only by pressing Start for six fields
at 1260 to switch Port 1 from Activator to 6 Button. Both leave the
menus through Done and choose the same fighter. This explains the
earlier matching runs. The [controller guide](https://gamefaqs.gamespot.com/genesis/563224-mortal-kombat-ii/faqs/2802)
describes the port choices.

For the compatibility control, compare `arena-mode-4800.pad` against
`arena-mode-x-4800.pad`. These hold P1 Mode only on field 1, long before
the shared checkpoint. All 120 pictures and the sound counters matched
within each pair for Eternal Champions and Mortal Kombat II with
`extra-six`. The regular X runs on both games differed during combat.
PCM varied through 4800 on both branches for these games. In Mortal
Kombat 3 the last variation came at 4759 on idle and 4800 with each
extra button. This measures activity and leaves audio fidelity open.

The three-button Eternal Champions check uses `--pairs 40` with
`spar-left-4800.pad` and `spar-right-4800.pad`. Up at 2020 wraps from
the first practice option to Fight. Changing direction at 3800 changed
25 pictures from 3840 through 4800. Both branches had 3797 fields of
varying PCM, including the last one. A trial moving Down eight times
instead produced 25 differences while adjusting a menu option.
Only the in-fight route replaces the previous matching recording.

Three more previously matching paths responded at interval 80 through
4800. George Foreman's KO Boxing used the same three-button `spar` pair.
The boxers shifted position for four samples from 3840 to 4080, then
the pictures matched again. Justice League Task Force and WeaponLord
used `agent-left-6600.pad` with `arena-idle` against `arena-x`. The first
differences were at 3680 after the pause in Justice League and 3280
in WeaponLord. The pairs differed on 15 and 20 pictures respectively,
including the final picture. Both branches of all three checks had
varying PCM through 4800.

The `spar` pair still matched for Doom Troopers (dim scene from 3040),
the WWF WrestleMania arcade beta (silent character selection), the
June 29 Street Smart beta (already at Game Over) and Beast Wrestler
(last motion at 2080). Keep the earlier evidence for these four.

Replacing four rows in the [library comparison](#audio-coverage-across-the-library)
gives 1480 differing paths (1442 payloads), 201 matches (195 payloads)
and six stops. The audio totals are unchanged. Each image counts once
regardless of the number of controller configurations. These totals
still include menu changes and brief responses.

## Getting past setup and long introductions

These 23 images previously gave matching pictures. Generate the
[gameplay tapes](README.md#generate-the-regression-tapes) and use
`--pairs` with each stem's left and right files. For example,
`chapter` uses `chapter-left-10800.pad` and `chapter-right-10800.pad`.
Only P1 changes. Use NTSC except for Shane Warne Cricket (`--pal`).
The split is the first different input field. The last column gives
the first different sampled field and what changed in the pictures.

| Tape | Fields | Interval | Split | First difference and observation |
| --- | ---: | ---: | ---: | --- |
| congo | 3000 | 30 | 1001 | 1020 in the June 29 Street Smart beta. The fighters move and attack before both runs lose the opening match. The later `spar` split missed it. |
| lanes | 4200 | 40 | 2950 | 2960 in Championship Pool and Roger Clemens' MVP Baseball. The cue moves on the Freestyle table. In baseball one branch reaches fielding while the other stays with the pitcher and catcher. |
| innings | 4200 | 40 | 3100 | 3320 in Brian Lara Cricket and 3120 in Brian Lara Cricket 96 and Shane Warne Cricket. Down at 540 selects Quick Start. A advances into play. The deliveries differ, with 15, 28 and 24 different pictures respectively. |
| patrol | 4800 | 50 | 3170 | 3200 in Doom Troopers. Start at 2770 resumes play. Right climbs past enemies in the jungle while Left stays near the opening encounter. The last 33 pictures differ. |
| racket | 4800 | 60 | 3270 | 3300 in Wimbledon Championship Tennis and its beta. Start on P2 at 1130 and C on both controllers get through player selection. P1 changes position during play and scoring advances to the next game. |
| grass | 4800 | 60 | 3380 | 3420 in Andre Agassi Tennis, its August beta and Jennifer Capriati Tennis. The near player moves to opposite sides of the court. At 3480 in Championship Bowling the ball takes different paths. |
| bridge | 6200 | 50 | 5580 | 5600 in Super Skidmarks. With B held since 3400 and identical earlier turns, steering changes all 13 remaining samples in both NTSC and PAL. |
| chapter | 10800 | 120 | 7680 | 7800 in Ys III and its beta (street conversation versus walking past a sign), 7920 in Sword of Vermilion and its Sega Channel release (town versus stream), 8640 in Light Crusader and 8760 in its June beta (courtyard versus throne room). |
| courtyard | 16800 | 140 | 14030 | 14140 in the February Landstalker beta and 14840 in the US and Sega Channel releases. The shorter `chapter` runs ended during the story. Here one path returns toward the platform while the other stays near the cave. |

For Super Skidmarks, compare `bridge-idle-6200.pad` with
`bridge-drive-6200.pad` separately. B alone at 3400 changes 56 of
124 samples from 3450 in both regions. In NTSC the idle run stays at
Continue/Quit. In PAL it stays near the start while the car driven
with B crosses the bridge. Use the later steering test for the library
comparison. Brian Lara Cricket 96 also responds in PAL at 3120.
Count each file once.

Both branches of 22 images had varying PCM at or after the split.
In Jennifer Capriati Tennis the last variation on both sides was at
3173, before the split at 3380. The players and ball still moved.
Check sound during a return before drawing a conclusion. The WWF
WrestleMania arcade beta stayed silent with an empty ring and changing
lights on `racket`. The June X-Perts beta changed tactical selections
on `lanes`. Keep the previous rows for these two.

The [library comparison](#audio-coverage-across-the-library) now has
1503 differing paths (1465 distinct payloads), 178 matching paths
(172 payloads) and six stops. Of the 1681 completed pairs, 1603 had
varying PCM on both sides at or after the input split, 51 only met the
two-sided audio check earlier and 27 had no variation. The picture
totals include earlier menu responses. They do not establish sustained
play, correct sound or save support.

## FM detune and sound during play

The [FM phase increment](../../consoles/genesis/core/audio/YM2612.md#fm-output)
now includes the signed DT setting of each operator. Repeat the
[6000-field tapes](README.md#longer-gameplay-checks) on export NTSC.
Use the same file twice with `--pairs 6000`. Both final pictures
matched the earlier run in every case. MC68000 and Z80 instruction
counts, key-ons, DAC writes and DAC and PSG activity also matched.

| Game | Nonzero FM pairs before | After | Fields with varying PCM after |
| --- | ---: | ---: | ---: |
| Sonic The Hedgehog | 4538175 | 4538124 | 5551 |
| Ristar | 4742962 | 4742899 | 5394 |
| Shinobi III | 4961458 | 4962563 | 5712 |
| Gunstar Heroes | 4694271 | 4693429 | 5291 |

All four still varied at field 6000. Gunstar Heroes had one fewer
varying field in this check and in both `gunstar-return` runs (7071
through 7800, interval 50). The final 28 pictures still differed
between directions from 6450 onward. Both picture streams matched
their respective earlier runs. Sonic, Ristar and Shinobi III also
reproduced every picture of the [longer runs](#continuing-all-four-anchors)
at interval 40. Changing direction at 6001 affected all 30 samples
from 6040 through 7200 in each game. Audio still varied at 7200.
The four `resume` pairs through 3600
at interval 120 also reproduced every picture. FM activity measures
nonzero contributions, so these differences alone cannot establish
how closely the waveforms match the console.

### Serving and returning

In Jennifer Capriati Tennis the `grass-left` run went quiet after 3173
with the near player holding the ball. Run `toss-a` against `toss-b`
through 4800 at interval 30. Keep the same movement and C presses.
Add seven fields of A or B at 3760 and again at 3790. Both players
serve and the game calls a fault. The branches differ from 3810.
The last varying audio fields move to 3901 and 3897 respectively.

Keep pressing the same button every 30 fields from 3760 and change
only direction at 4900. Run left against right through 6600 with
interval 60. Both pairs show scoring and reach the third game of
the first set. The `lob` pair (A) differs on 22 samples from 4980
through 6600 with varying audio as late as 6424 and 6447. The
`volley` pair (B) differs on 13 samples between 4980 and 6240 with
audio variation through 6575 on both sides. These sound responses
were present before the detune change too.

### Resuming MUSHA

Use `patrol` at interval 48 in MUSHA. The pause indicator is visible
before Start at 2770. The ship resumes firing and moves to opposite
sides of the stage after the split at 3170. With `salvo` at the same
interval, stop pressing Start at 660. Change direction at 1950.
The first difference is at 2112. The score and number of lives diverge
and Right returns to the title while Left continues on the stage.
Both sides still have varying PCM at 4800.

### Checking for a pause with one Start press

Use export NTSC, 4800 fields and interval 60. Compare the `raid`
and `patrol` recordings for the same direction. They differ only by
six fields of Start at 2770 in `patrol`. Then keep that choice fixed
and compare Left with Right from 3170. This separates a pause from
a response to steering or attacks.

| Game | Pair | First different picture | Observation |
| --- | --- | ---: | --- |
| CutThroat Island retail and beta | raid | 3180 | Right leaves the cell door and fights guards. Left stays by the door. |
| The Punisher | raid | 3180 | The fight moves to opposite ends of the bar. |
| Super Thunder Blade | raid | 3300 | The helicopter moves across the road. The takeoff prompt remains. |
| Mega Bomberman | raid | 3660 | Right earns 100 points and Left stays at zero. Both lose a life and restart Area 1-1. |
| Goofy's Hysterical History Tour | patrol | 3180 | The game was already paused. Start resumes play. Right moves past the tree while Left stays near the beginning. |
| McDonald's Treasure Land Adventure | patrol | 3180 | Right advances past a platform and climbs the slope. Left stays near the start. |
| Stimpy's Invention | raid | 3180 | Right reaches the birds beyond the fence. Left stays near the opening building. |
| Greendog | raid | 3180 | Right crosses water and scores points. Left stays on the bank. |

In both CutThroat Island releases, The Punisher and Super Thunder Blade,
the additional Start left the scene stationary from 2820. In Goofy's
Hysterical History Tour and McDonald's Treasure Land Adventure,
omitting Start left the last varying audio at 2151. All nine selected
pairs still had varying audio on both sides at 4800. Keep the earlier
results for Trouble Shooter (weapon selection), DEcapAttack (map)
and Exo Squad (brief differences around the credits).

### Selected results after detune

Update the [library comparison](#audio-coverage-across-the-library)
with these nine paths, the four long anchor pairs, `lob` for Jennifer
Capriati Tennis and `salvo` for MUSHA. The two earlier audio cutoffs
moved past the input split with the revised controls. Of 1681 completed
pairs, 1605 have varying PCM on both sides at or after the split, 49
meet the two-sided check only earlier and 27 have no variation.

These are rolling results across builds. There are now 1512 differing
paths (1474 distinct payloads), 169 matches (163 payloads) and six
stops. The results include earlier menu responses. For a later check
that leaves the pro shop on both PGA Tour Golf revisions, see
[golf shots and putting](#golf-shots-and-putting). In Syndicate
`salvo` restored audio during the intro without demonstrating control.

## Team selection and live play

Repeating Start can leave both teams under computer control, pause a
game or skip past the controller screen. Use the [gameplay recordings](README.md#generate-the-regression-tapes)
on a fresh export NTSC board. For each stem, compare
`<stem>-left-<fields>.pad` and `<stem>-right-<fields>.pad` with
`--pairs` and `--review`. Sample every 60 fields except for `campus`
(every 40). The split is the first P1 difference. P2 stays neutral.
The last column lists the first different **sample** in cartridge order.
Every selected pair also differs at the final sample.

| Games or revisions | Stem | Fields | Split | First different sample |
| --- | --- | ---: | ---: | --- |
| Madden NFL 97 | `campus` | 4200 | 2471 | 2480 |
| Bill Walsh College Football, Bill Walsh College Football 95 | `scrimmage` | 6000 | 3570 | 3780, 3660 |
| College Football USA 96 (June 21 beta, retail) | `scrimmage` | 6000 | 3570 | 3720, 3720 |
| Madden NFL '94, Madden NFL 95 | `season` | 5400 | 3390 | 3420, 3480 |
| John Madden Football '93, Championship Edition | `runback` | 4800 | 3730 | 3960, 3960 |
| Tecmo Super Bowl (beta, retail) | `preseason` | 5400 | 3080 | 3360, 3240 |
| Tecmo Super Bowl III Final Edition | `snap` | 5400 | 3680 | 4020 |
| FIFA Soccer 97 | `dribble` | 4800 | 2870 | 2880 |
| Rugby World Cup 95 | `wing` | 4800 | 2870 | 3180 |
| FIFA International Soccer | `midfield` | 5400 | 3190 | 3240 |
| Mario Lemieux Hockey | `forecheck` | 6000 | 3950 | 4020 |
| NHL 95, NHL 98 | `blue-line` | 5400 | 2790 | 2820, 3240 |
| Tecmo Super Hockey | `faceoff` | 5400 | 3910 | 4860 |
| Tecmo Super NBA Basketball | `inbounds` | 5400 | 3650 | 3840 |

### What changed during play

- `campus` assigns P1 with Right at 710. The Madden NFL 97 returns
  head to opposite sides. The same pair also separates both Bill Walsh
  games and both College Football USA 96 images. For those four, use
  `scrimmage` to hold the return direction fixed and vary the next
  series. Bill Walsh 95 gives a sack on Left and a 32-yard first down
  on Right. Both College Football images show a two-yard loss before
  the second-down pass develops differently.
- Madden NFL '94 gives a ten-yard first down versus a sack. In 95 the
  runs gain three yards versus one. The earlier John Madden games
  change returners and gains. The '93 return gains three yards versus
  five and Championship Edition gains four versus three.
- In Tecmo Super Bowl, Down at 1210 moves from the preseason settings
  to player selection. B advances the play calls. The retail Left
  branch concedes a safety. In III the first pass falls incomplete on
  both branches, then the receivers separate on second down.
- The two FIFA games move play to different parts of the pitch.
  Rugby World Cup 95 sends one branch down the touchline. NHL 95
  follows play to opposite ends. NHL 98 calls tripping versus holding.
  Mario Lemieux Hockey diverges around a faceoff and the clock advances
  at different times. Tecmo Super Hockey separates only on the second
  direction hold at 4800. In Tecmo Super NBA Basketball the C sequence
  led to repeated five-second violations. Switching to A after setup
  lets play cross the court and the Right branch goes out of bounds.

Of 83 trials on 29 images, these 20 previously matching paths showed
responses during play. Keep the prior results for Madden NFL 96 and
98 and Tecmo Super Bowl II, where differences still involved setup.
College Football USA 97 returned to the title or paused. Tecmo Super
Baseball still needs a way through lineup selection.

All 20 had varying PCM on both sides after the split. Repeating the
two Tecmo Super Bowl tests on the same build with `resume` (3600
fields, interval 120) left both games in the menus. The beta and
retail image each had just 68 varying fields per branch, ending at
459 and 460 respectively. With `preseason` the last varying fields
were 5400 and 5227 for the beta and 5400 and 5393 for retail. The
extra audio followed progress into play without a chip change.

Across the [rolling comparison](#selected-results-after-detune), 1532
paths differ (1494 distinct payloads), 149 match (143 payloads) and
six stop early. Of 1681 completed pairs, 1607 have varying PCM on both
sides at or after the split, 47 only earlier and 27 have no variation.
The totals include earlier menu responses. These checks leave extended
play, sound accuracy, peripheral support and saves unverified.

## FM modulation checks

The [YM2612 oscillator](../../consoles/genesis/core/audio/YM2612.md#low-frequency-oscillator)
now changes pitch and operator volume. The [chip tests](../../consoles/genesis/tests/ym2612.omg)
exercise all eight rates, both halves of the waveform, the fractional
pitch bit, frequency wrap, bank selection and attenuation at a fixed
phase. A sensitivity change leaves the pitch latch and envelope intact.

Repeat the [detune checks](#fm-detune-and-sound-during-play) on export
NTSC with the same 6000-field files and the four longer input pairs.
Every captured picture matched its corresponding earlier picture.
The four 6000-field checks and the 7200 or 7800-field continuations
retained their instruction counts, sound activity counts and final
fields with varying PCM. All four long pairs still diverged in play.

For cases that do change FM output, compare `raid-left-4800` and
`raid-right-4800` at interval 60 with `--pairs` and `--review`.

| Cartridge | Nonzero FM pairs before | After | Fields with varying PCM on each side |
| --- | ---: | ---: | ---: |
| Spider-Man and Venom Maximum Carnage | 3785161 | 3785158 | 4260 |
| Venom and Spider-Man Separation Anxiety | 4075906 | 4075904 | 4586 |

The two directions gave the same results in each game. Maximum Carnage
was showing its cast and Separation Anxiety was cycling through demos.
Both still had varying PCM at field 4800. CPU counts, DAC and PSG
activity and the sampled pictures were unchanged. Repeat with
`salvo` for DEcapAttack and Trouble Shooter through 4800 and `resume`
for Streets of Rage 3 and Thunder Force III through 3600, all at
interval 60. The picture streams and activity counts matched in those
four comparisons. These counters cannot establish identical PCM or
accuracy against a physical console.

## Three-button pad release

DEcapAttack and Trouble Shooter drive TH low and switch it back to
input before sampling the pad. The port was immediately returning
C in the bit used to test Start. The [pad selector](../../consoles/genesis/core/ports.omg)
now stays on Start and A for 172 master ticks after that release.
TH itself reads high. The [board test](../../consoles/genesis/tests/board.omg)
forks a 68000 program after release. With Start held the successive
bytes are `$53` and `$7F`. With C held they are `$73` and `$5F`.

A temporary counter tracked P1 data reads during the delay in an
export NTSC run without input. With a limit of three million 68000
instructions per file, only three of the 1703 inputs had such reads.
DEcapAttack had 212 out of 1272. Each Trouble Shooter build had 182
out of 364. Longer runs can encounter other readers. On the retail
`resume` pairs the last such Start sample came 140 ticks after release
and returned `$53` in both games.

On export NTSC use `--pairs` and `--review` with the listed interval
and the [generated](README.md#generate-the-regression-tapes) left
and right files. Compare each pair on the same build. The last two
columns count differing pictures before and after the change.

| Cartridge | Pair | Fields | Interval | First P1 change | First difference after fix | Before | After |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DEcapAttack | `move` | 3600 | 60 | 2701 | 2760 | 0 | 15 |
| Trouble Shooter | `move` | 3600 | 60 | 2701 | 2760 | 0 | 15 |
| DEcapAttack | `ravine` | 6000 | 40 | 3490 | 3520 | 36 | 63 |
| Trouble Shooter | `sortie` | 6000 | 40 | 3150 | 3160 | 0 | 72 |
| Trouble Shooter (1991-09-12 beta) | `sortie` | 6000 | 40 | 3150 | 3160 | 0 | 72 |

- The old `ravine` run repeatedly opened the item screen. Now Left
  enters the passage, loses a life and restarts. Right keeps jumping
  against the wall. For a second approach use `raid` through 4800 at
  interval 60. Right clears the pit.
- Both Trouble Shooter builds cycled through the title on `sortie`.
  Both now reach the first stage. The Right branch reaches Game Over
  while Left is still flying at 5200. The beta already had an earlier
  comparison with different pictures. Count it only once.
- Both sides of all three long pairs had varying PCM at field 6000.
  Repeating the longer Sonic, Ristar, Shinobi III and Gunstar Heroes
  pairs from the [detune checks](#fm-detune-and-sound-during-play)
  reproduced every sampled picture, instruction count and sound
  activity count on each branch.

Across the [rolling comparison](#selected-results-after-detune), 1534
paths now differ (1496 distinct payloads), 147 match (141 payloads)
and six stop early. The 16 other inputs remain separate. Of 1681
completed pairs, 1607 had varying PCM on both sides after the split,
14 had it after the split on just one side, 33 had it only earlier
and 27 had none. Differences can include menus
or demos. These totals do not establish playability or audio fidelity.

## Holding Start on a three-button pad

Maximum Carnage and Separation Anxiety both read Start correctly in
the earlier six-field runs. A trace of the first poll during a press
showed four sets of `$7F` and `$13` at P1. Both programs decoded
`$80`, moved Start into bit 4 of a second word and incremented a
hold counter. The first count left Start clear in the input word
seen by the game. This suggested changing the press length.

Run [the gameplay generator](README.md#generate-the-regression-tapes)
and use export NTSC, `--pairs 60` and `--review 60`. Each pair starts
31 presses at fields 120, 175 and every 55 fields through 1770.
For each 5400-field run, the directions and B and C inputs are fixed
across durations. The Left and Right branches first differ at 2990.
The table shows the first different picture and how many of the
90 samples differed.

| Pair | Start fields per press | Maximum Carnage | Separation Anxiety |
| --- | ---: | --- | --- |
| `brawl-seven` | 7 | None | None |
| `brawl-eight` | 8 | 3000 (41) | 3000 (41) |
| `brawl` | 11 | 3120 (39) | 3000 (41) |

A six-field trial also stayed in the introductions or demos. Nine
and ten fields both worked. With eight, Maximum Carnage reached
New York Street. At 3000 the two jumps went in opposite directions.
The Right branch lost a life earlier. In Separation Anxiety, the
fighter moved away from the wall on Left and stayed near it on
Right. The attack and knockdown sequences diverged.

Both games had varying PCM at 5400 even in the seven-field runs.
Those runs had no active DAC samples. With eight fields, the
[probe](README.md) counted 42,270 and 41,530 DAC writes in Maximum
Carnage and 26,217 and 49,123 in Separation Anxiety. All four
branches had nonzero FM and DAC output and varying PCM at 5400.
This distinguishes sound during play from the earlier
[intro checks](#fm-modulation-checks). Audio fidelity is still open.

### Later movement and six-button controls

Compare the `melee` directions through 7800 at interval 60. They
use eleven-field presses and the same attacks and movement until
5110. The fighters in both games change position and take hits at
different times. All 45 pictures from 5160 through 7800 differ in
each game. Both branches have varying PCM through the last field.

The `melee-brief` pair shortens only the Start presses to seven
fields. To change pad types, use `--six-pairs 60` with
`melee-brief-left-7800.pad` as the common tape. Compare
`melee-idle-7800.pad` with `melee-x-7800.pad`, then
`melee-mode-7800.pad` with `melee-mode-x-7800.pad`. Use the two
extra-button tapes as the inputs to `--review 60`.

On the default three-button pads, `melee-brief` produces no
picture differences. The six-button pad gets into combat with these shorter presses.
Holding Mode on P1 at power-on brings back the cast sequence and
title in Maximum Carnage and the demo cycle in Separation Anxiety.
P2 is still a six-button pad in this Mode test. Separation Anxiety
has different instruction counts and pictures from the default run.
Pulsing X from 4560 changes the instruction counts only with the
six-button pad active. Neither game shows a picture change from X
alone in these runs.

### Leaving pause and inventory screens

Repeat `brawl` at interval 90. The `escape` files add a single
eleven-field Start press at 2000. The first direction change is still
at 2990. All counts below are out of 60 pictures.

| Game | Pair | Different | Observation |
| --- | --- | ---: | --- |
| Mega Man The Wily Wars (Genesis Mini) | `brawl` | 27 | In Cut Man’s stage Left moves away from the ladder. Right fires near the blocks. The extra Start opens the weapon menu. |
| Zero Tolerance (Rev A) | `brawl` | 27 | The two views turn in opposite directions, moving the window and planet across the viewport. Forward progress through the level remains open. |
| Flashback | `escape` | 27 | Left crosses to the next screen and reaches the bridge. Right stays near the ledge. Without the press, 12 changes came from inventory selection. |
| No Escape | `escape` | 26 | Play resumes in the jungle. The two routes through the pits reach the inventory at different times. |
| Hurricanes | `escape` | 27 | The forest brightens and the player moves between platforms. Left and Right lose lives at different times. |
| Judge Dredd (World beta) | `escape` | 27 | Left returns toward the parked vehicle. Right stays among the barrels. |
| Toys | `escape` | 27 | The camera status screen clears. Left passes the statue again while Right moves into open space. |

All seven pairs first differ at 3060. The extra press restores
varying PCM after 2990 on both branches in No Escape, Hurricanes,
the Judge Dredd beta and Toys. With `brawl` their last variation
came between 1771 and 1789. In Zero Tolerance that press opens
the map and stops audio activity at 2006.

Keep five other cases open. Exo Squad was still showing the story.
Coffee Crisis showed a fight but the direction change had no
visible effect. Pocahontas stopped at a tutorial prompt, Thomas
the Tank Engine returned to the title and Red Zone stayed on the
first mission briefing.

Nine formerly matching paths now differ during play, including one
beta. In the [rolling comparison](#selected-results-after-detune),
1543 paths differ (1505 distinct payloads), 138 match (132 payloads)
and six stop early. Another 16 inputs remain outside the candidate
set. The [audio totals](#three-button-pad-release) are unchanged.
This comparison includes menu and demo differences from earlier runs.
It cannot establish how many games are fully functional.

## Mission entry and steering

In 67 paired runs across 23 images, fifteen previously matching
images responded to a change in direction. Zero Tolerance also
showed forward movement after the earlier turn in place. These
runs used the same emulator and changed only the controller inputs.

**Exo Squad** provides a pause check on both the US release and
beta. Compare `patrol-plane` and `skyline` over 5400 fields, sampling
every 60. Both change direction at 3830. The only change between the
two pairs is a 14-field Start press at 3140 in `patrol-plane`.

| Pair | First different field | Different pictures (US, beta) | Last varying PCM field | Observation |
| --- | ---: | ---: | ---: | --- |
| `patrol-plane` | None | 0, 0 | 3142 | The view stays gray and the suit stays centered. |
| `skyline` | 3840 | 25, 27 | 5400 | The suit moves to opposite sides of the screen and the horizon tilts. |

For a second check use `squad` over 7200 fields, sampling every 80.
The last Start press at 5345 restores flight. Steering at 5630 changes
all 20 pictures from 5680 onward on each release. Both sides still
have varying PCM at 7200. This is the pair used in the totals below.

### Other controls

Generate the [gameplay tapes](README.md#generate-the-regression-tapes)
and compare Left and Right on export NTSC. Sample every 60 fields
except for `docking` (30) and `counter` (50). P1 is the first field
with different input. First is the first different sampled picture.

| Game | Pair | Fields | P1 | First | Different | Observation |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| F-15 Strike Eagle II (US and sample) | `bank` | 4200 | 2040 | 2100 | 36 each | The cockpit rolls in opposite directions. A later turn with `briefing` changed a view selector after PCM stopped varying at 2663. |
| Red Zone | `coast` | 6000 | 4480 | 4500 | 26 | Start at 2650 and 3040 gets through the briefing. The helicopter takes different paths over land and water. |
| Super Battletank | `turret` | 6000 | 4810 | 4860 | 20 | The target moves across the sights and the heading changes. |
| M-1 Abrams Battle Tank | `turret` | 6000 | 4810 | 5400 | 11 | After the briefing, the road and hills move in opposite directions. |
| Zero Tolerance (Rev A) | `docking` | 4200 | 2330 | 2340 | 63 | The map scrolls through the corridors. Right gets a shotgun and dies. Left is still moving at 4200. |
| Coffee Crisis | `counter` | 3000 | 925 | 950 | 42 | The fighters move and fall in different parts of the café. |
| Coffee Crisis | `cafe` | 4200 | 2120 | 2160 | 35 | A later turn during the fight also changes the outcome. Count the image once, using `counter`. |
| Rise of the Robots | `briefing` | 4200 | 3170 | 3240 | 17 | The fighters close the gap on one side and kick from farther apart on the other. |
| Flash Point (prototype) | `briefing` | 4200 | 3170 | 3180 | 14 | Pieces land in different columns. Both return to the Sega logo after 3960. |
| James Pond 3 | `ravens` | 4200 | 1870 | 1920 | 39 | The jumps take different paths across the slopes. |
| Pocahontas | `ravens` | 4200 | 1870 | 1920 | 39 | Right reaches the companion prompt earlier. Both stop there. Switching characters remains open. |
| Thomas the Tank Engine & Friends | `canvas` | 4200 | 3220 | 3240 | 17 | Yellow fills different areas of the picture. Driving a train remains untested here. |
| Cave Story | `window` | 4200 | 2870 | 2880 | 23 | Left enters water and starts the air countdown. Right stays on a ledge. |
| Fix-It Felix, Jr. | `coast` | 6000 | 4480 | 5460 | 10 | The later turn at 5440 moves Felix to opposite ends of the upper row of windows. |

All 16 selected pairs had varying PCM on both sides after the input
changed. This checks for sound activity only. The [audio totals](#three-button-pad-release)
are unchanged. In the [rolling comparison](#selected-results-after-detune),
1558 paths differ (1520 distinct payloads), 123 match (117 payloads)
and six stop early. Another 16 inputs remain outside the candidate set.
Earlier comparisons include menus and demos. These counts measure
responses to the selected inputs and cannot establish full playability.

## Pringles stage selection

Two local paths contain the same game bytes. Start at 335 brings up
stage selection. To isolate the next button, hold it for nine fields
at 431. Leave all other inputs fixed and compare the two directions
at 825 on export NTSC, sampling every 30 fields through 1800.

| Pair | At 540 | First different picture | Different pictures |
| --- | --- | ---: | ---: |
| `chips-b` | Opening logo | None | 0 of 60 |
| `chips-a` | Onion stage | 840 | 33 of 60 |
| `chips-c` | Onion stage | 840 | 33 of 60 |

The A and C runs gave identical picture sequences for each direction.
At 990 Left scored four and Right scored nine. Right returned to stage
selection before Left. Some of the later differences are in that menu.

On both paths the 3000-field `crunch` pair confirms with C at 431 and
changes direction at 650. The character bounces between different stacks
and the scores diverge. The first different picture is at 660, with 52
of 100 different in total. PCM varies through 2825 on Left and 2839 on
Right. Both runs return to stage selection. Longer play remains open.

Counting this response once per path moves the [rolling comparison](#selected-results-after-detune)
to 1560 differing paths (1521 distinct payloads), 121 matching paths
(116 payloads), six early stops and 16 inputs outside the candidate set.
The totals still include menu and demo responses.

## Menacer receiver

Use the [Menacer pair command](README.md#replay-a-menacer-receiver)
on export NTSC, with an interval of 60 fields. Keep both players'
buttons fixed between branches. Only the time of the falling TH edge
within a line changes. The first byte in the aim recording gives that
time. The second byte stays identical between branches.

The table gives tape stems. Append the field count and `.pad` to
each stem, for example `office-fire-4200.pad`. Scores follow the order
of the two aim tapes.

| Game | Fields | Buttons | Aim pair | First input change | First picture change | Different pictures | Final scores |
| --- | ---: | --- | --- | ---: | ---: | ---: | ---: |
| Menacer 6-Game Cartridge | 3000 | `tomatoes-fire` | `tomatoes-early`, `tomatoes-late` | 1601 | 1620 | 24 of 50 | 1000, 400 |
| Body Count | 4200 | `office-fire` | `office-left`, `office-right` | 2711 | 2760 | 25 of 70 | 343, 441 |
| T2 – The Arcade Game (US, Europe) | 5400 | `metal-start` | `metal-left`, `metal-right` | 3721 | 3780 | 28 of 90 | 500, 750 |

* The six-game cartridge reaches the tomato game. The crosshair shifts
  across the field, and the two runs finish with 17 and seven tomatoes.
  The other five activities still need checks.
* In Body Count, Right at 625 selects the receiver. Both runs reach the
  office and score 196 before the crosshair moves to different targets.
* T2 selects the Menacer with Start at 2700. The aim change separates
  the sights during the opening attack. The `metal-button` control
  replaces that press with A at 2750. It stays on the device menu and
  neither side has varying PCM after 2467.
* On the August 1992 T2 beta, `metal-start` leaves an empty battlefield
  on both sides. PCM stops varying at 2092. Keep the earlier controller
  comparison in the totals. This beta still needs investigation.

The three scoring pairs have varying PCM through their final fields on
both sides. A chip activity check cannot establish audio fidelity. The
replays exercise the [receiver pins and external interrupt](../../consoles/genesis/core/video/VDP.md#external-input).
Optical calibration remains open.

Body Count already had a controller response. The other two scoring
pairs move the [rolling comparison](#selected-results-after-detune) to
1562 differing paths (1523 distinct payloads), 119 matches (114 payloads),
six early stops and 16 inputs outside the candidate set. This includes
earlier menus and demos. The [audio totals](#three-button-pad-release)
are unchanged. The eight Sonic, Ristar, Shinobi III and Gunstar Heroes
picture series and all four paired execution logs matched the earlier
three-button runs byte for byte.

## Konami Justifier

On export NTSC run the [blue gun comparison](README.md#replay-a-justifier)
for 3000 fields, sampling every 30. Use the stems below with
`-3000.pad` appended. Both branches use the same buttons, scanlines and
offscreen intervals. Only horizontal timing changes at field 1221.
The score columns show the first player's score at field 1590.

| Game | Buttons | Aim pair | First picture change | Different pictures | Early score | Late score |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Lethal Enforcers (US) | `patrol-shots` | `door-early`, `door-late` | 1530 | 48 of 100 | 0 | 8 |
| Lethal Enforcers (US, August 13 beta) | `patrol-shots` | `door-early`, `door-late` | 1530 | 48 of 100 | 0 | 8 |
| Lethal Enforcers II – Gun Fighters (US) | `patrol-west` | `horse-early`, `horse-late` | 1350 | 53 of 100 | 10 | 0 |

The first game shows the impact on opposite sides of the bank. With
the later edge the enemy on the left drops his weapon. In both builds
the empty cylinder at 1560 is full again at 1590. In the sequel the
earlier edge hits the gunman on the left. Keeping that position also
hits a civilian later. The games use different [counter timing](../../consoles/genesis/core/video/VDP.md#external-input).
These comparisons cover the opening encounters. Later stages,
calibration and two-player play remain unverified.

All six branches had varying PCM after the aim change. This measures
activity only. The sequel already had a controller response. Adding
the two first-game results brings the [rolling comparison](#selected-results-after-detune)
to 1564 differing paths (1525 distinct payloads), 117 matches (112
payloads), six early stops and 16 inputs outside the candidate set.
This still includes menus and demos. The eight picture series and
four logs for Sonic, Ristar, Shinobi III and Gunstar Heroes matched
the previous runs byte for byte.

## Basketball tipoffs and controller assignment

Use [paired recordings](README.md#generate-the-regression-tapes) on
export NTSC. Append `-left-FIELDS.pad` and `-right-FIELDS.pad` to each
stem. Within a pair the two runs have identical setup, P2 inputs and
action buttons. Only P1 direction changes. The table gives the first
different input and sampled picture in fields.

| Image | Stem | Fields | Interval | Input | Picture | Different pictures |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| NBA Jam, original and Rev 1, each | `jam-te` | 9000 | 60 | 7701 | None | 0 of 150 |
| NBA Jam, original and Rev 1, each | `jump` | 9000 | 60 | 7701 | 7740 | 22 of 150 |
| NBA Jam, original | `whistle` | 9000 | 60 | 7701 | 7740 | 22 of 150 |
| NBA Jam, original and Rev 1, each | `timeout` | 12000 | 60 | 9431 | 9480 | 43 of 200 |
| NBA Hang Time | `jam-te` | 9000 | 60 | 7701 | 7740 | 22 of 150 |
| NBA Hang Time | `rebound` | 12000 | 60 | 9431 | 9480 | 43 of 200 |
| David Robinson's Supreme Court | `court-short` | 6600 | 60 | 3701 | 3720 | 49 of 110 |
| NBA Action '95, December 15 beta | `assign-dec` | 3600 | 30 | 1701 | 1710 | 64 of 120 |
| College Slam | `college-slam` | 7800 | 60 | 5461 | 5520 | 39 of 130 |
| NBA All-Star Challenge | `rival` | 5400 | 30 | 3721 | 3750 | 50 of 180 |
| Barkley Shut Up and Jam 2, beta | `phoenix` | 5400 | 30 | 2640 | 2730 | 90 of 180 |

In both NBA Jam revisions the [Tournament Edition](#acclaim-tournament-boards)
recording pauses the game at tipoff. PCM stops varying at 6161 and
the pause message appears at 6180 with 2:59 on the clock. The `jump`
pair removes only the six-field Start press at 6120. The `whistle`
pair keeps it and presses Start again at 6700 to resume.

The two longer recordings test another possession. In `timeout` both
branches replay `whistle-right` through 9000. Phoenix trails Dallas
2–4 at 9420 in both revisions. At 9480 Left stays under the basket
while Right takes the ball up the court. In NBA Hang Time, `rebound`
continues `jam-te-right`. At 11100 Chicago trails Vancouver 2–10 on
Left and 0–12 on Right.

* Supreme Court ends the Start sequence at 2230 to avoid pausing.
  At 6540 only Left shows a five-second violation.
* For the [December NBA Action build](#nba-action-95-controller-assignment),
  assign P1 to Detroit at 550 and finish the Start sequence at 570.
  At 3000 Right shows a five-second violation against West. The
  earlier `assign-mid` comparison moved the instant replay camera.
* In College Slam, move P1 to Team One at 1960 and confirm with A.
  At 5640 one run shows the paint and the other shows center court.
* In All-Star Challenge, Down at 2030 selects a different opponent.
  Bird moves to opposite sides of the key at 3750.
* In the Barkley beta, press Down twice to reach Exhibition. Both runs
  choose Tino before the split. At 3150 Left shows a pass while Right
  shows a player carrying the ball across half court.

Every responding pair has varying PCM in both runs after the split.
The Barkley pair last varies at 5395 and 5351. The other responding
pairs vary through their final field. The eight anchor picture series
and four execution logs matched the previous runs byte for byte.

Counting each image once brings the [rolling comparison](#selected-results-after-detune)
to 1572 differing paths (1533 distinct payloads), 109 matches (104
payloads), six early stops and 16 inputs outside the candidate set.
Earlier comparisons include menus and demos. These checks cover
opening play and sound activity. Full games, saves and audio fidelity
remain unverified.

## Compilation controls

Use the [gameplay recordings](README.md#generate-the-regression-tapes)
with export NTSC and 4800 fields at interval 60. The local paths
labelled Mega Games 3 and Mega Games 6 Vol. 3 have identical payloads.
Both show the same three choices at startup. Count them as two paths
and one payload. The latter filename gives no evidence of a separate
six-game cartridge.

| Selected game | Pair | P1 change | First different picture | Different pictures | Last varying PCM, Left and Right |
| --- | --- | ---: | ---: | ---: | ---: |
| Mega Games, Super Thunder Blade, each path | `raid` | 3170 | 3300 | 26 of 80 | 4800, 4800 |
| Mega Games, Super Thunder Blade, each path | `patrol` | 3170 | None | 0 of 80 | 4800, 4800 |
| Sega Sports 1, Wimbledon | `racket` | 3270 | 3300 | 22 of 80 | 4686, 4686 |

The [extra Start press](#checking-for-a-pause-with-one-start-press)
at 2770 leaves the helicopter on the lift. All four `patrol` series
match byte for byte and stop changing after 2820 despite continuing
sound activity. Without that press, the helicopter takes off. At 3600
the crashes occur on opposite sides of the road. At 3900 the helicopter
is on opposite sides under the takeoff prompt. Each direction gives
identical pictures across the two files. Longer flight remains open.

In Wimbledon, P2 joins with Start at 1130. P1 moves to opposite
sidelines at 3300. Both runs show a game won by the server at 3900
and continue into the next game. See [racing controls](#racing-controls)
for Super Monaco GP and [the third selection](#mega-games-and-worms-selections)
for Alien Storm. The other Sega Sports selections remain open.

Adding the three responding paths brings the [rolling comparison](#selected-results-after-detune)
to 1575 differing paths (1535 distinct payloads), 106 matches (102
payloads), six early stops and 16 inputs outside the candidate set.
These totals include menus and demos. A response in one game on a
compilation does not establish playability of the entire cartridge.

## Racing controls

Use [the gameplay recordings](README.md#generate-the-regression-tapes)
in export NTSC. Sample every 60 fields except for `rev-a` and `rev-b`,
which use 30. The P1 and first picture columns give field numbers.
Compare Left with Right within a pair, then check the speedometer,
track position and lap counter across pairs.

| Game | Pair | Fields | P1 change | First different picture | Different pictures |
| --- | --- | ---: | ---: | ---: | ---: |
| Kawasaki Superbike Challenge, retail and beta | `rev-a` | 3600 | 1691 | 1710 | 64 of 120 each |
| Both revisions | `rev-b` | 3600 | 1691 | None | 0 of 120 each |
| Retail | `brands` | 7200 | 4071 | 4140 | 52 of 120 |
| Beta | `brands` | 7200 | 4071 | 4080 | 53 of 120 |
| Ayrton Senna's Super Monaco GP II | `brazil` | 5400 | 3201 | 3240 | 37 of 90 |
| Same, later turn | `chicane` | 8400 | 5731 | 5760 | 45 of 140 |
| Newman Haas IndyCar featuring Nigel Mansell | `surfers-a` | 6000 | 3831 | 3900 | 36 of 100 |
| Same, stationary | `surfers-b` | 6000 | 3831 | 4140 | 20 of 100 |
| Top Gear 2 | `gear-b` | 6000 | 3891 | 3900 | 36 of 100 |
| Same, stationary | `gear-c` | 6000 | 3891 | 3900 | 36 of 100 |
| Same, earlier start | `gearbox` | 6000 | 2641 | 2700 | 56 of 100 |
| Mega Games, Super Monaco GP, each path | `monaco` | 4200 | 2301 | 2340 | 24 of 70 |
| Same, paused | `monaco-pause` | 4200 | 2301 | None | 0 of 70 |

* **Superbike** accelerates with A from 1050. With B both bikes stay
  at zero. Both `brands` runs continue `rev-a-right` through 3600.
  At 4800 the retail Left run shows 116 mph while Right is stopped.
  Each revision shows bike damage later in the lap.
* **Senna** uses A to advance to Brazil and B from 2500 to accelerate.
  At 4800 Left shows the starting grid while Right is still qualifying.
  Both `chicane` runs repeat `brazil-right` through 5400. At 8400
  Left shows the player in 16th on the grid while Right is still
  driving the preliminary race at 204 km/h.
* **IndyCar** reaches ninth place with A held from 2690. At 4140
  Left runs through the grass at 37 while Right stays on track at
  142. Substituting B leaves the car at zero even as the wheel turns.
* **Top Gear 2** uses Up at 825 to enter the race. Holding B or C
  from 2800 gives identical counts of differing pictures. Only B
  accelerates. In `gearbox` the last Start press begins at 1430
  and B starts at 1700. Right rolls over at 3900, recovers and
  reaches lap two by 6000. Left remains on lap one.
* **Super Monaco GP** on the [two matching compilations](#compilation-controls)
  uses Right at 160 and B from 1500. Both directions reach the
  preliminary results by 3960. Each direction reproduces the same
  pictures on both files. Adding Start at 1200 leaves the timer
  frozen and varying PCM ends at 1202. This selection sequence
  reaches Wimbledon on the local Sega Sports 1 image.

The other pairs in the table have varying PCM through their final
field, including the stationary controls. Sound accuracy and complete
races remain open. Count the five newly responding images once each.
The two Mega Games paths were already counted for Super Thunder Blade.
The [rolling comparison](#selected-results-after-detune) now has 1580
differing paths (1540 distinct payloads), 101 matches (97 payloads),
six early stops and 16 inputs outside the candidate set. This includes
menus and demos.

## Mega Games and Worms selections

Run [the gameplay recordings](README.md#generate-the-regression-tapes)
in export NTSC. Sample `storm-pack` every 30 fields and the other
pairs every 60. Each row gives the result per image. The first three
apply to both [Mega Games files](#compilation-controls). The last
two apply to both Worms (U) and the June 1995 USA beta.

| Game | Pair | Fields | P1 change | First different picture | Different pictures | Last varying PCM, Left and Right |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Alien Storm | `storm-pack` | 3900 | 2571 | 2700 | 41 of 130 | 3900, 3900 |
| Super Monaco GP | `grid` | 7800 | 5191 | 5220 | 44 of 130 | 7800, 7747 |
| Super Monaco GP | `grid-pause` | 7800 | 5191 | None | 0 of 130 | 4533, 4533 |
| Worms | `league` | 6000 | 3751 | None | 0 of 100 | 6000, 6000 |
| Worms | `league-start` | 6000 | 3751 | 3780 | 38 of 100 | 4621, 4620 |

For Alien Storm, press Right at 160 and 213 before playing the
standalone inputs. Both runs enter the first fight. At 3900 Left is
near the left edge and Right has moved toward the barrels. This
covers the third selection alongside Super Thunder Blade and Super
Monaco GP. Each Mega Games recording reproduces the same pictures
across the two files.

For Super Monaco GP, continue [`monaco-right`](#racing-controls)
through 4200. Start at 4270 enters the main race. Hold B from 4570.
By 7200 Left shows the drivers' standings while Right is still
driving. Right reaches Game Over by 7800. Adding Start at 4530
leaves the race clock at zero despite the changing pause display.

For Worms, choose League with A at 1350. Select two teams with A
at 1700, Down at 1830 and A at 1960. The prompt changes from exit
to play. At 2150 A leaves both runs in team selection. Start at
the same field begins the match. At 4800 the camera follows Wiz
on Left and Pete on Right. Both versions have the same difference
counts, but the picture series differ between versions.

For a separate check of later turns, extend `league-start-right`
from 6000 to 9000. Keep P2 idle. For P1 use Left throughout the
direction column on one run and Right on the other. Entries give
the first field and the number of fields to hold. Release all
buttons between holds.

| Up | Direction | A |
| --- | --- | --- |
| 6070 for 17 | 6131 for 14 | 6200 for 36 |
| 7150 for 20 | 7100 for 12 | 7280 for 54 |
| 8220 for 14 | 8160 for 24 | 8300 for 46 |

In both versions the first sampled difference is at 6180 and
48 of 150 pictures differ. A blast at 6360 leaves Wiz with 77
health on Left and 63 on Right at 6600. The later turns include
more sound activity. PCM last varies at 8387 and 8418 respectively.
This check covers damage and turn changes. Full matches and sound
accuracy remain open.

Only the two Worms images add to the [rolling comparison](#selected-results-after-detune).
There are now 1582 differing paths (1542 distinct payloads), 99
matches (95 payloads), six early stops and 16 inputs outside the
candidate set. The differences include menus and demos.

## Golf shots and putting

Use [the gameplay recordings](README.md#generate-the-regression-tapes)
in export NTSC at interval 60. P1 change and first different picture
are field numbers. Each comparison changes direction while keeping
the button timings fixed. Both continuations start from power.

| Game | Pair | Fields | P1 change | First different picture | Different pictures | Last varying PCM, Left and Right |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Arnold Palmer Tournament Golf, retail and Sega Channel Rev A beta | `stance` | 6000 | 2111 | 2160 | 65 of 100 each | 6000, 6000 |
| Chi Chi's Pro Challenge Golf | `shore` | 5400 | 2221 | 2280 | 48 of 90 | 5400, 5400 |
| Same, later approach | `shore-late` | 9000 | 6721 | 6780 | 34 of 150 | 9000, 9000 |
| Jack Nicklaus' Power Challenge Golf | `english-turn` | 5400 | 2541 | 2580 | 48 of 90 | 4909, 5171 |
| PGA Tour Golf, PGA07 | `sawgrass` | 9000 | 3731 | 3780 | 85 of 150 | 8962, 8928 |
| PGA Tour Golf, PGA09 | `sawgrass` | 9000 | 3731 | 3780 | 84 of 150 | 8910, 8910 |
| PGA Tour Golf III | `fairway` | 7200 | 3910 | 3960 | 54 of 120 | 6487, 6535 |
| Same, fringe putt | `fringe` | 10200 | 7501 | 7560 | 39 of 170 | 9212, 9212 |

* **Arnold Palmer** reaches the caddie with Start. Use A to advance
  to the tee. The 24-field spacing of A presses from 2250 allows
  repeated swings. At 6000 both revisions show shot eight with
  68 yards remaining on Left and 93 on Right.
* **Chi Chi's** shows water on Left while Right lands on grass.
  At 3360 Left has 390 yards left and Right has 295. Both later
  runs repeat `shore-right` through 5400. After the new direction
  change, the landing messages at 7260 show water on Left and a
  bunker on Right.
* **Jack Nicklaus** starts with no club members. Down at 1300 selects
  member creation. Advance with A and aim before the first swing at
  English Turn. At 4920 both players have reached the fourth stroke
  on the green, three feet from the pin on Left and 24 on Right.
* **PGA Tour Golf** opens Play with C at 1210, confirms with A
  and uses B for the swing, following the [Genesis manual](https://segaretro.org/images/e/e1/PGA_Tour_Golf_MD_US_Manual.pdf#page=3).
  At 4920 the second stroke shows 140 versus 156 yards remaining
  in PGA07 and 140 versus 170 in PGA09. Both PGA09 pictures are
  black at 6000. At 6060 Left shows the putter and Right shows the
  green grid. Both directions on both revisions play into hole two.
* **PGA Tour Golf III** reaches the fifth stroke at 7200. Left
  offers a fringe putt 34 feet from the cup. Right shows a ball in
  the rough 41 yards away. Both `fringe` runs continue `fairway-left`
  through 7200. C at 7320 closes shot selection. The later putts
  differ and both runs reach the second tee by 10200.

All 18 runs show varying PCM after the direction change and zero
unmapped Z80 transfers. FM is active in every run. Arnold Palmer also
uses PSG, Jack Nicklaus and both original PGA revisions use DAC,
and PGA III uses both. Full rounds, persistence and audio accuracy
remain open.

Four images move out of the matching group. The three PGA images
already had differences in the [rolling comparison](#selected-results-after-detune).
Counting each image once gives 1586 differing paths (1546 distinct
payloads), 95 matches (91 payloads), six early stops and 16 inputs
outside the candidate set. Earlier results still include menus and
demos.

## Football and soccer after kickoff

Use [the gameplay recordings](README.md#generate-the-regression-tapes)
in export NTSC at interval 60. The input and first picture columns
are field numbers. The counts apply separately to each listed image.

| Game | Pair | Fields | First input change | First different picture | Different pictures |
| --- | --- | ---: | --- | ---: | ---: |
| NFL Sports Talk Football '93 Starring Joe Montana, original and Rev A | `montana` | 5400 | P1 3821 | 4140 | 22 of 90 |
| Both revisions, later play | `montana-late` | 8400 | P1 6511 | 6840 | 27 of 140 |
| European Club Soccer and World Trophy Soccer | `first-half` | 8400 | P1 6161 | 6180 | 38 of 140 |
| ESPN Sunday Night NFL, USA and beta | `pontiac-a` | 7200 | P2 4681 | None | 0 of 120 |
| Same two images | `pontiac-b` | 7200 | P2 4681 | 5040 | 36 of 120 |

**Joe Montana.** Both revisions reach the line of scrimmage.
At 4620 Left shows live play and Right shows the formation screen.
Both longer runs repeat `montana-left` through 5400 before trying
a new direction. At 7860 in the original, Left shows first and ten
while Right shows third and one. At 7680 in Rev A, Left shows
fourth and five while Right shows third and one.

**Soccer.** Down at 1550 and B at 1820 select the second mode.
Start at 2070 joins P1. In World Trophy Soccer the opponent is
still being chosen at 4151. Keep the same direction through setup
so both runs play France against Japan. At 8400 the score is 0–1
on Left and 0–0 on Right. European Club Soccer has the same score
on both runs, but at 7920 Left shows midfield and Right shows
the goalmouth.

**ESPN.** P2 calls the coin toss. Repeating Start through 3370
can pause the game, so finish those presses before the toss.
Using A on both pads after the toss leaves the kicker waiting.
With B the kickoff and subsequent plays proceed. On both images
at 7200 Left shows fourth and 12 at the 28, Right shows fourth
and ten at the 30.

The local ESPN beta has **unresolved field corruption**. At 3120
white and green streaks cover the stationary field. They recur
during play at 5040. The play menus remain legible. Retail renders
the same scenes cleanly. Both 2 MiB images have identical headers
and first halves. Only retail matches the header checksum.
For each 64 KiB block in the second MiB, compare odd offsets in
the upper 32 KiB with the corresponding offsets in the lower 32 KiB.
All 262,144 comparisons match on the beta versus 96,007 on retail.
This suggests a dump fault. Verify against an independent dump
before drawing conclusions about the video hardware. Count the
input response but keep video unverified.

All 20 runs have varying PCM through the final field, including the
stationary kickers. Both soccer games still report four dropped
Z80 RAM writes per run, the first at `$A00000`. FM, DAC and PSG
are active. Individual effects, full matches and any persistent
state remain unverified.

These six paths bring the [rolling comparison](#selected-results-after-detune)
to 1592 differing paths (1552 distinct payloads), 89 matches
(85 payloads), six early stops and 16 inputs outside the candidate
set. Differences still include menus and demos.

## Track events and pitching

Use the [generated tapes](README.md#generate-the-regression-tapes)
with export NTSC, one controller, blank saves and a picture every
60 fields. Both runs in a pair use the same menu selections. P1
is the first different input field. Counts are per image.

| Image | Pair | Fields | P1 | First different picture at field | Different pictures |
| --- | --- | ---: | ---: | ---: | ---: |
| Olympic Gold, original and Rev A | `training` | 3960 | 2220 | 2280 | 29 of 66 |
| Both revisions, shared sprint | `finish` | 3300 | 2428 | 2460 | 14 of 55 |
| Olympic Summer Games | `atlanta` | 5460 | 3880 | 3900 | 27 of 91 |
| Same image, second event | `hurdles` | 6960 | 5460 | 5520 | 12 of 116 |
| Triple Play Gold Edition | `triple` | 6600 | 4950 | 4980 | 28 of 110 |
| Triple Play 96 | `triple` | 6600 | 4950 | 4980 | 27 of 110 |
| Gold Edition, later play | `triple-late` | 10800 | 6690 | 6960 | 64 of 180 |
| 96, later play | `triple-late` | 10800 | 6690 | 7200 | 56 of 180 |
| Tecmo Super Baseball | `maddux` | 6120 | 3450 | 3540 | 44 of 102 |
| Same image, later play | `maddux-late` | 10200 | 6330 | 6480 | 63 of 170 |

In Olympic Gold the training runner crosses the line sooner with
alternating A and B. The second pair starts both runners at the same
pace. Only one keeps pressing near the finish. The original records
11.75 versus 12.28 seconds and Rev A records 10.90 versus 12.23.
Read the track clock before the event selector returns.

Olympic Summer Games shows 15.48 versus 29.26 seconds for David
in the 100 m results. For the 110 m hurdles both tapes complete
the same first race and keep the same A and B cadence. Adding C
changes the runner's motion over the hurdles. Both reach the pole
vault prompt. The other events remain unchecked.

In Triple Play, Start accepts the teams. Earlier directional changes
on that screen picked a different opponent. Both longer runs repeat
`triple-left` through field 6600. In Gold Edition the right branch
shows a home run and Cleveland leading 2–0 while the left branch
reaches McDowell at the plate. In 96 the left branch shows Toronto
leading 1–0 while the right branch still follows a ball in the field.

In Tecmo Super Baseball, A gets past the pitch selection with Maddux.
One branch shows a ball in play while the other shows a called ball.
Both longer runs repeat `maddux-left` through field 6120. At field
7320 Conine is batting on the left and Sheffield on the right.

All 24 runs have varying PCM after the first different input and no
unmapped Z80 accesses. Olympic Gold has quiet stretches after the
finish. The final varying field on the right in the longer Tecmo run
is 9395 of 10200. Sound fidelity, complete games and saves still
need verification.

Counting these six images once brings the [rolling comparison](#selected-results-after-detune)
to 1598 differing paths (1558 distinct payloads), 83 matches
(79 payloads), six early stops and 16 inputs outside the candidate
set. Differences include menus and demos.

## Strategy turns and campaign saves

The [3600-field follow-up](#reproducing-the-six-stops) can back out
of a scenario with B or leave a game running with zero human players.
Start from blank saves on export NTSC with one controller. Run
[`--pairs` and `--review`](README.md#capture-paired-recordings-in-a-batch)
at the same interval. The pair column gives the common filename
prefix followed by the two suffixes in order. P1 is the first field
where the controller changes between recordings.

| Image | Pair | Fields | Interval | P1 | First different picture at field | Different pictures |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Liberty or Death | `congress` left / right | 4920 | 60 | 3450 | 3900 | 18 of 82 |
| Same, district orders | `ticonderoga` up / idle | 11520 | 120 | 7110 | 7320 | 36 of 96 |
| Genghis Khan II | `onon` transfer / return | 6600 | 60 | 3450 | 3480 | 53 of 110 |
| Same, later orders | `policy` left / right | 6720 | 60 | 4920 | 5520 | 21 of 112 |
| New Horizons | `lisbon` left / right | 9600 | 120 | 7870 | 7920 | 15 of 80 |
| Same, waterfront | `quay` left / right | 12000 | 120 | 10020 | 10080 | 17 of 100 |
| Romance of the Three Kingdoms III | `beiping` personnel / military | 6960 | 120 | 3430 | 3600 | 28 of 58 |
| Nobunaga's Ambition | `owari` left / right | 8760 | 120 | 4830 | 5880 | 25 of 73 |
| Operation Europe | `allied` attack / move | 11520 | 120 | 8050 | 8160 | 29 of 96 |
| Aerobiz | `tokyo` left / right | 12960 | 120 | 11300 | 11400 | 14 of 108 |
| Aerobiz Supersonic, setup only | `rome` left / right | 14640 | 120 | 12400 | 12480 | 19 of 122 |

* Liberty or Death allocates 0 or 100 to regiments in Congress.
  In the separate district run both reach Ticonderoga on July 1,
  1775. The extra Up taps lead to borrowing. The first loan raises
  funds from 187 to 297. The other branch selects parade officers.
* Genghis Khan II takes five points from the first labor row. Down
  moves those points to the second row, leaving 5 and 65 in place
  of 10 and 60. The policy pair accepts the same initial orders
  before changing the allocation on the next screen.
* In New Horizons, decline renaming João and finish the tavern
  conversation. Both waterfront tapes repeat `lisbon-left` through
  9600, walk south and then take opposite paths along the shore.
* Romance starts with one player in Beiping. A single Down input
  leads to choosing an officer to search while the other branch
  requests a military destination. In Nobunaga the left run saves
  in spring 1560. The right run taxes the province and reaches a
  summer battle in Mino.
* Operation Europe selects one player and assigns staff. On the
  May 10 map the attack order reports no enemy regiment. Move
  asks for a target. Unit movement and combat remain unverified.
* Aerobiz selects a human player and Tokyo, passes the business
  plan and reaches route selection. The origin and destination
  prompts react to the cursor. No operating route was verified.
  Supersonic reaches Rome and then the home base picker for the
  next airline. One branch selects Karachi. Keep this as setup.

### Reloading Beiping and Owari

Run [two independent series](README.md#generate-the-regression-tapes)
per game, interval 120 and 288000000 instructions each. Both
recordings have identical inputs after power-on for the second
boot. Only the save branch confirms the slot before that boot.

| Image | Pair | Fields | P1 | Reload before field | Bytes restored | Different pictures |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Romance III | `beiping` save / empty | 8280 | 4060 | 5401 | 32768 | 25 of 69 |
| Nobunaga | `owari` save / empty | 11280 | 6020 | 7801 | 8192 | 32 of 94 |

In Romance III open [Options with Start](https://segaretro.org/images/b/b4/Romance_of_the_Three_Kingdoms_III_MD_US_Manual.pdf#page=5),
then select Stop and Save. Field 6840 shows scenario 1, January 189
and Gongsun Zan on the saved branch. The campaign resumes and
requests a move destination. In Nobunaga field 9120 shows slot 1
in spring 1560. Loading it leads to the invasion prompt. Both
controls report no saved data at those same checkpoints. Only
cartridge storage crosses the power cycle. Other slots, later
campaigns and external file persistence remain untested.

All 22 ordinary runs have varying PCM in the final field and no
unmapped Z80 accesses. These checks leave sound accuracy open.
Counting each of the eight paths once brings the
[rolling comparison](#selected-results-after-detune) to 1606
differing paths (1566 distinct payloads), 75 matches (71 payloads),
six early stops and 16 inputs outside the candidate set. Differences
still include setup, menus and demos.

## Role-playing games and cartridge RAM

Generate the [gameplay tapes](README.md) and run each left and right
pair with `--pairs 120` on export NTSC. The last column counts differing
pictures through the end of each recording, per path. The input and
picture columns give the first differing field.

| Images | Tape stem | Fields | Input | Picture | Different |
| --- | --- | ---: | ---: | ---: | ---: |
| Might and Magic III prototype (two copies) | terra | 6000 | 2580 | 2640 | 28 |
| Brave Battle Saga translation and Barver Battle Saga | festival | 8880 | 6360 | 6480 | 21 |
| Tun Shi Tian Di III (both versions) | festival | 8880 | 6360 | 6480 | 21 |
| Nadia translation | festival | 8880 | 6360 | 6960 | 17 |
| Exile (retail and Sega Channel) | exile | 11280 | 9300 | 9600 | 15 |
| Might and Magic, Gates to Another World | middlegate | 7080 | 3720 | 3840 | 28 |
| Warsong (beta and retail) | baldarov | 10080 | 8190 | 8280 | 16 |

* On both copies of Isles of Terra, holding C at 1400 produced a
  battery RAM error before the [cartridge change](../../consoles/genesis/core/SRAM.md).
  Both tapes stayed at the title. With the low lane connected, the
  party enters town and turns down different streets. The right
  route reaches the fountain prompt.
* In both Battle Saga versions the character walks around the bedroom
  and the right route returns to conversation. Check leaving the
  house next. In both Tun Shi Tian Di III images the routes pass
  different villagers outside the house. In Nadia the same inputs
  advance the street dialogue before the player walks in opposite
  directions. In Exile wait through the introductory scroll, then
  compare the trees, buildings and town boundary as the party walks.
* In Gates the party leaves the inn at Middlegate. Left encounters
  monsters and reaches combat commands. Right encounters the spirit of
  Corak. In both Warsong versions the tapes place the commanders
  before turn one. Left selects Baldarov's Move command and a
  destination. Right scrolls the map. Check combat resolution next.

Run `terra-new-6720.pad` and `terra-empty-6720.pad` independently
with `--series 120 6720` and `--reload 3401`. Only the first presses
C at 1400. Both transfer 8192 cartridge bytes to a newly powered
board and select Load at 4820. At 5040 the initialized file gives
a party in town and the empty one reports invalid battery RAM.
The party can walk again. This verifies loading the initial record.
The visit to the tavern before power-off did not persist.

All 24 ordinary runs had varying PCM in the final field and no
unmapped Z80 accesses. Sound accuracy and longer progression remain
open. The [rolling comparison](#selected-results-after-detune) now
has 1618 differing paths (1577 payloads), 63 matches (60 payloads),
six early stops and 16 inputs outside the candidate set. These
figures include menus and demos. The power-cycle check adds no path.

## Feng Shen saves and other Taiwanese cartridges

Use the [gameplay set](README.md) on a fresh export NTSC board. Run
each pair with `--pairs` at the stated interval and check with
`--review`. Stems use `left` and `right` unless specified. P1 is the
first different input. Picture is the first differing sampled field.

| Images | Stem | Fields | Interval | P1 | Picture | Different per image |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Feng Shen Ying Jie Chuan | records (write, idle) | 7440 | 120 | 5250 | 5280 | 19 |
| Feng Shen Ying Jie Chuan | deploy | 9000 | 120 | 6460 | 6480 | 22 |
| Ya Se Chuan Shuo (both revisions) | pond | 15360 | 120 | 12600 | 12720 | 23 |
| Shui Hu Zhuan | festival | 8880 | 120 | 6360 | 7320 | 14 |
| Zhan Qi Chinese Battle Chess | festival | 8880 | 120 | 6360 | 6720 | 17 |
| Taiwan Daheng | taipei | 10560 | 120 | 6150 | 7080 | 26 |
| Devilish Mahjong Tower | discard | 8400 | 120 | 3610 | 3720 | 40 |
| Tenchi o Kurau III, Sangoku Gaiden | gaiden | 7200 | 60 | 3280 | 3300 | 66 |
| World Pro Baseball 94 | pro94 | 8520 | 120 | 4510 | 4560 | 19 |
| Link Dragon | coil (up, straight) | 2640 | 30 | 1370 | 1380 | 41 |

### Saving the first battle

Before the [backup RAM change](../../consoles/genesis/core/SRAM.md#backup-ram-without-a-header)
`records-write` stopped at field 5254. The MC68000 at `$7412`
executed `CMPI.B` through A1 and read `$544565` while drawing the
slot list. The idle tape finished. With 4 KiB of odd-byte RAM the
same write tape enters the list and repeatedly saves to slot one.
The idle run stays at the command menu. The `deploy` pair selects
the preceding command. Left accepts deployment, moves to the
battlefield and opens the unit commands. Right stays in preparation.

Run `fourth-save-13440.pad` and `fourth-empty-13440.pad` independently
with `--series 120 13440` and `--reload 6601`. Both enter the list
and select slot four. Only the save tape presses A at field 5880.
Each run transfers just 4096 bytes to a newly powered board.
At 10200 the save run shows a single record in the fourth row.
After loading, the character has 12/12 HP and 3/3 MP at 11640.
The control stays at the title before entering its demo. Later
battles and persistence through an external save file remain open.

### Checks beyond the menus

* Both Ya Se revisions leave the bedroom, dismiss the downstairs
  dialogue with A and reach the village. Left passes the pond.
  Right follows the houses and triggers a conversation in the second
  image. In Shui Hu Zhuan the two routes leave the building and
  scroll in different directions outside.
* In Taiwan Daheng both runs finish January. By February the routes
  show different locations and balances. In Mahjong the opening
  hand is the same. Different discarded tiles lead to different
  hands and battle sequences before returning to the title.
* Tenchi continues through a round transition. Compare the fighters'
  positions and health bars, then the timers at 5940. In World Pro
  Baseball the tapes get through the lineup, bat and put the ball in
  play. Check the next batter and the field view at 7920.
* In Link Dragon, Start at 1180 begins play. An extra Start can
  pause the game. The Up press at 1370 changes the path through the
  columns and delays the first collision.
* In Zhan Qi the inputs select different opponents and enter the
  hex map. This is setup evidence. Completing a player move and
  resolving combat still need a check.

All 22 ordinary branches had varying PCM in the final field and
zero unmapped Z80 accesses. Sound accuracy remains open.
Count Feng Shen once in the [rolling comparison](#selected-results-after-detune)
using deployment. This brings the totals to 1628 differing paths
(1587 distinct payloads), 53 matches (50 payloads), six early stops
and 16 inputs outside the candidate set. Differences include menus
and demos.

## Stadium battles and campaign orders

Generate the [gameplay tapes](README.md#generate-the-regression-tapes)
and use `--pairs 120` with each pair on the Taiwanese releases. Use
the left and right suffixes except where indicated. P2 stays released.

| Game | Pair | Fields | First P1 change | First different picture | Different samples |
| --- | --- | ---: | ---: | ---: | ---: |
| Pokémon Stadium | stadium | 7920 | 1840 | 1920 | 51 / 66 |
| Pokémon Stadium | stadium (retry, expire) | 10080 | 7020 | 7080 | 26 / 84 |
| Sangokushi V | wu-order | 9720 | 5550 | 5640 | 35 / 81 |
| Sangokushi V | wu-amount | 9720 | 6750 | 6840 | 25 / 81 |

The earlier [combat check](#lk3-cartridge-replays) missed a write to
`$660031`. With the faster button sequence both branches stopped
at PC `$1B88` on the bank-only model, at fields 2730 and 2451
respectively. With the [LK3 registers](../../consoles/genesis/core/SRAM.md#lk3-cartridge-boards)
connected, both battles advance. At field 7920 the left branch is
counting down on Continue while the other still shows combat.

The longer pair repeats the left battle through a knockout. Pressing
Start during Continue returns to the matchup by field 7200 and a new
battle with 150 HP by 7680. With Start released the countdown expires,
Game Over appears and the title returns. Both runs receive the same
B presses from 8100.

In the October 201 campaign, `wu-order` opens the city map on one
branch. The other spends one gold and leaves 10099. For `wu-amount`
both take the same route into the amount editor. At field 8880 the
left branch has 10040 gold and two actions remaining. The right
branch returns to the map at 9000 with the initial 10100 and three
actions. Both show 23600 food.

All eight runs had varying PCM in the last field and no unmapped
Z80 accesses. Sound accuracy and longer campaign play remain open.
Count only the first Stadium pair and `wu-amount` in the
[rolling comparison](#selected-results-after-detune). There are
1630 differing paths (1589 distinct payloads), 51 matches (48 payloads),
six early stops and 16 inputs outside the candidate set. The differing
paths include menus and demos.

## Flight, jumping and hex movement

Use the [gameplay tapes](README.md#generate-the-regression-tapes)
with `--pairs 120`. Each pair uses the left and right files. P2
is released throughout.

| Image | Pair | Fields | First P1 change | First different picture | Different samples |
| --- | --- | ---: | ---: | ---: | ---: |
| Herzog Zwei, USA and Europe | herzog-units | 7440 | 3000 | 3120 | 35 / 62 |
| Herzog Zwei, USA and Europe | herzog-flight | 9480 | 4290 | 4320 | 44 / 79 |
| Tanglewood, root copy | nyn | 8880 | 5120 | 5400 | 30 / 74 |
| Tanglewood, Extras | nyn | 8880 | 5120 | 5400 | 30 / 74 |
| Master of Monsters, USA | daimyou | 9840 | 5500 | 5520 | 37 / 82 |

* In Herzog Zwei, B at 1260 followed by three C presses selects
  the map and difficulty. In `herzog-units` the unit selections
  differ and the left run crosses the river while the right stays
  near the base. For `herzog-flight` both leave the base along the
  same route. The next turn changes the terrain and encounters.
  At 8760 the left run is back at the base and the other is still
  over open ground.
* In both Tanglewood builds the character wakes up in the tree.
  Hold direction from 5120 through 8499 and pulse C for 28 fields
  every 93 from 5180. The left run reaches the wall on the slope.
  On the right, repeated jumps change height against the opposite
  wall. Getting onto the ledge remains open.
* In Master of Monsters select Camp-1. On a fresh board Continue
  reported a data error. After four Down presses in the setup menu
  confirm Start and select Move. The two routes move the commander
  to opposite sides of the castle, confirm OK and then scroll the
  map in different directions. Combat and saving still need checks.

All ten branches had varying PCM after the input change with no
unmapped Z80 accesses. The last active fields were 8848 and 8795
in the root Tanglewood copy, 8658 and 8772 in Extras and the final
field in both strategy games. These checks leave sound fidelity open.

Use `herzog-flight`, `daimyou` and both `nyn` results in the
[rolling comparison](#selected-results-after-detune). The Extras
copy already differed. There are now 1633 differing paths (1592
distinct payloads), 48 matches (45 payloads), six early stops and
16 inputs outside the candidate set. Differences include setup and
demos.

## Remaining groups

Ship (World) (Proto) selects VRAM write at `$A800` then executes
`CLR.W` at `$D002` on the data port. Both 1800-field runs stopped
on the read half after 3,683,639 instructions. [Sega's manual](https://gendev.spritesmind.net/files/md/tech/Genesis%20Software%20Development%20Manual%20%5BVersion%202.0%5D%20%5B1991-07-09%5D.pdf#page=12)
describes a missing DTACK in this case. The probe reports a read
fault instead of waiting indefinitely. Genesis Plus GX progressed
on the same input. Hardware playability remains unverified.

Sonic Jam 6 reaches the limit but both 1800-field pictures have
one color and no active sound. Its [alternate cartridge entry](https://github.com/mamedev/mame/blob/master/hash/megadriv.xml#L28513-L28523)
matches the local CRC. After two writes in the `$40xxxx` range and
one at `$649000`, the startup call goes to `$1A2000`, outside the
first MiB. Line A at `$1A2274` then dispatches to the loop at
`$200`. The 64 KiB selector above would leave that call target
unchanged. The cartridge wiring remains unresolved.

Of eight NTSC files stopping early, one is firmware and three are provisionally
classified as utilities or peripheral software. The other four have beta
labels. Using the [verified lane layouts](#explicit-lane-replays) on two
of them raises the instruction-limit count from 1,695 to 1,697.
All images loaded, including duplicates and firmware. These counts
do not establish gameplay.
