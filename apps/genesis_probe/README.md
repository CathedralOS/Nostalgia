# Genesis cartridge probe

Build from the repository root with the sibling [Silicon dependency](../../consoles/genesis/README.md).
See the [compatibility runs](compatibility.md) for library totals, video-port fixes and controller checks.

~~~sh
omega build --offline --compare-tests --build-dir build/genesis apps/genesis_probe/build.omg
build/genesis/omega-program game.md 100000
build/genesis/omega-program game.zip 100000
build/genesis/omega-program --batch 100000 game.md second.zip third.bin
build/genesis/omega-program --frame 60 game.zip build/frame-60.ppm
build/genesis/omega-program --frame 2 game.md build/frame-2.ppm 50000
build/genesis/omega-program --frame 900 game.zip build/start.ppm --tape build/start.pad
build/genesis/omega-program --frame 3 game.md build/release.ppm 100000 --tape build/start.pad
build/genesis/omega-program --audio 900 game.zip build/start.wav --tape build/start.pad
build/genesis/omega-program --pal --batch 1000000 game.md second.zip
build/genesis/omega-program --pal --frame 1800 game.zip build/pal.ppm 96000000 --tape build/start.pad
build/genesis/omega-program --japan --frame 900 game.zip build/domestic.ppm
build/genesis/omega-program --rev1 --frame 3000 game.zip build/rev1.ppm 288000000 --tape build/rev1.pad
build/genesis/omega-program --base --frame 1800 bundle.zip build/base.ppm 96000000 --tape build/start.pad
build/genesis/omega-program --slot2 --batch 1000000 bundle.zip
build/genesis/omega-program --ram128 --frame 600 prototype.zip build/prototype.ppm 96000000 --tape build/prototype.pad
build/genesis/omega-program --jenesis --frame 3600 collection.zip build/collection.ppm 288000000 --tape build/play.pad
build/genesis/omega-program --md-tail --batch 1000000 split.zip
build/genesis/omega-program --block16 --frame 1800 grouped.md build/grouped.ppm
~~~

Region selection comes first and applies to the whole invocation.
The default is export NTSC. Use `--pal` for export PAL or `--japan`
for domestic NTSC. Each selects the board clock, video timing and
version register pins at power. Region selection is explicit because
cartridge headers can disagree with the program. Record the setting
with each replay and watch for region warnings that run to the limit.

The default board reports revision zero. Use `--rev1` after any region
option and before slot or image options to select
[revision one](../../consoles/genesis/PROVENANCE.md#revision-one-io)
for the entire invocation. This sets the low version bit and gates
VDP access on the two TMSS words. The probe starts at cartridge
reset and does not run system firmware. Some programs never write
those words and will fault on video access in this mode. Record
the `rev1` report label with the tape. The fleet runner uses revision
zero.

Use `--ram128` after any region and revision options to supply
[volatile cartridge RAM](../../consoles/genesis/core/SRAM.md#volatile-cartridge-ram)
at `$3E0000–$3FFFFF` for a linear image missing its RAM descriptor.
It applies to the entire invocation. Choose it separately from slot,
opcode and lane options. Existing RAM or EEPROM declarations, special
mappers and conflicting ROM ranges give error 3. The default follows
the cartridge wiring and header. Record the `ram128` label with the
input tape because an ordinary ROM can run a different program path.

Batch mode takes an explicit instruction limit followed by one or more paths.
It processes them sequentially in one process. Every cartridge gets a fresh
board and the full per-image budget. Output contains one line per input, in
argument order. Store the ordered path list alongside the results. A file
error prints `error=N` with the same numeric code as single-image mode and
the scan continues. Exit 0 means the batch finished, even if some files
failed. An invalid invocation or unreadable argument exits 2. Split large
lists to fit the host command line.

The [probe](main.omg) runs the board with no expansion, both controllers released by default and a cartridge mapped from address zero. For a single report the optional decimal instruction limit is 1 to 10,000,000. The default is 100,000. The report gives the reset vector, retired instruction count, CPU-derived master ticks, stop PC, opcode, access address and reason. Reaching the budget can indicate an idle loop.

Input files are limited to 16 MiB. Linear images normally fit the 4 MiB cartridge window. A complete [extended ROM](../../consoles/genesis/core/SRAM.md#extended-linear-rom) can occupy up to 8 MiB. [Sega banked images](../../consoles/genesis/core/SRAM.md#rom-pages) can contain up to 8 MiB. [T-5740](../../consoles/genesis/core/SRAM.md#t-5740-cartridges) uses an 8 MiB image and SPI saves. ZIP32 uses the [shared reader](../../media/cartridges/zip_reader.omg) and verifies the member CRC. Existing cartridge suffixes have priority. If no such member exists, a single .md, .gen or .bin member of at least 512 bytes or a block-aligned .smd member is eligible. Selection alone does not establish a valid cartridge. Unidentified mappers and add-on systems remain unsupported. Firmware may execute without its required hardware.

For raw or archived [SMD images](../../media/cartridges/genesis_image.omg),
the probe and fleet runner look for a split SEGA identifier after the
512-byte copier header. Each 16 KiB block stores odd bytes first, then
even bytes. The loader restores complete blocks into at most 4 MiB
and checks the resulting system field. A linear Genesis header takes
precedence. See [block layout](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/loadrom.c#L216-L230)
and [copier header size](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/loadrom.c#L666-L680).

## Lock-on selection

For [packed lock-on images](../../consoles/genesis/core/SRAM.md#lock-on-cartridges)
the default uses the first attachment, if present. Use `--base` for an
empty connector or `--slot2` for the second attachment in the 5.25 MiB
bundle. Put the option after any region and revision flags and before the
command or path. It applies to every path in a batch. A selection
unavailable in the image returns error 3. Use the same slot for every
part of a replay. The fleet runner uses the default selection.

## Explicit byte lane layouts

Some images have a conventional header followed by data in another
order. Use at most one format option after any region, revision and
slot options. The choice applies to the entire batch. The default
probe and fleet runner never infer these layouts from a title, suffix
or failed checksum.

* `--md-tail` leaves the first half linear and interleaves the second
  half from contiguous odd bytes followed by even bytes, using the
  [MD byte order](https://github.com/franckverrot/EmulationResources/blob/master/consoles/megadrive/genesis_rom.txt)
  on that half alone. The file size must be divisible by four and
  the linear half must include the header.
* `--block16` expects complete 1 MiB regions. In each, leave the first
  16 KiB block linear. Read the odd lanes of the remaining 63 blocks,
  then their even lanes. Fill successive blocks with pairs of those
  lanes, even first. See the [layout check](compatibility.md#phantasy-star-iv-layout-check).

The [decoder](../../media/cartridges/genesis_lanes.omg) requires a
recognized Genesis header, a backed reset address and a declared ROM
range from zero through the last byte. Error 3 includes an already
matching checksum or a mismatch after conversion. The source stays
intact and only the private scratch buffer is reordered. A 16-bit
checksum alone cannot establish file identity. Compare the complete
result with a known image where available. Record the mode printed
in the report and retain the original hash.

## jEnesisDS branch encoding

Use `--jenesis` only for images known to use the
[jEnesisDS branch encoding](https://gbatemp.net/threads/sonic-classic-collection-dumps-and-opcode-fixes.565585/).
Place it after any region, revision and slot options and before the command or
path. It applies to every image in a batch. Reports label these runs
`jEnesisDS`. The fleet runner and the default probe use native opcodes.

The [decoder](../../media/cartridges/genesis_image.omg) treats a leading
A or F in a cartridge opcode as a 6. No bytes change in the input or
the borrowed image. Data, extension words, DMA and work RAM retain their
original values. On ordinary software the option could turn intentional
line A and line F exceptions into branches. Keep these
[replays](compatibility.md#jenesisds-collection-replays) separate from
hardware compatibility counts.

## Image normalization

The [Genesis loader](../../media/cartridges/genesis_header.omg) restores
swapped byte lanes in the private image buffer when the system field
starts with the word-swapped form of SEGA GEN or SEGA MEG. Hash the
unmodified payload when comparing scans. For headerless input this
Genesis-specific probe checks for a zero or aligned work RAM stack and
even cartridge addresses for reset and the level 4 and 6 handlers.
All three must point past the vector table to a complete word in the
supplied image. These checks are a heuristic. Automatic platform
identification and save detection still require the normal header.

The probe and [fleet runner](../../tests/genesis_fleet/README.md)
also read three [addressed development layouts](../../media/cartridges/genesis_records.omg).
A record begins with
`$01`, a little-endian 32-bit address and a little-endian 32-bit
length, followed by the payload.

* Files with 24 or 2,056 linear bytes end in a single zero. Their
  data ranges must be disjoint.
* Files with 1,852 linear bytes begin their stream with two adjacent
  load ranges. They end in `$02` and a little-endian 32-bit entry
  point matching the reset PC in the linear prefix, optionally
  followed by one zero byte. Later records overwrite earlier data
  in file order. This is an assumption for overlapping builds.

The first records at known offsets distinguish these layouts from
linear ROMs. See the [replays](compatibility.md#addressed-development-images)
for the observed variants.

The decoder checks record bounds before placing bytes in
the header's declared ROM range. It rejects writes into the prefix,
empty records, missing reset instructions, truncated or trailing data
and outputs over 4 MiB. Unwritten locations read as erased ROM
(`$FF`), an assumption for these builds. Input hashes cover the
original member. Neither the archive nor its extracted bytes are
rewritten on disk.

In single-image report mode exit 0 indicates an emulation report, including fault reports. Codes 1 through 5 mean file read failure, invalid arguments, unrecognized or oversized image, allocation failure and ZIP selection or extraction failure, respectively. The probe never modifies the source or writes save files.

## Offscreen frame capture

Use `--frame <field> <image> <new.ppm> [instructions] [--reset N|--reload N] [--tape <file>]`.
Count fields from 1 through 18,000 after reset. Frame mode allows 1 through
288,000,000 instructions for the entire run, defaulting to 40,000,000. The [frame
driver](frame.omg) advances one native [raster](../../consoles/genesis/raster.omg)
at a time. Earlier fields advance with no row buffer. The target must wrap
and supply 224 visible rows (or 240 in 30-row mode). Each row must be
256 pixels (H32) or 320 (H40). The first enabled row sets the output
width and every other enabled row must agree. When the display is
disabled, the writer repeats that row's sampled backdrop across the
output width. This covers [width changes during blanking](compatibility.md#width-changes-during-blanking)
without stretching graphics. Before the VDP selects a mode, a
[disabled display](../../consoles/genesis/core/video/PLANES.md) produces black.
An entirely blank field uses the first
row's width. The board samples by scanline and
a complete field can be entirely blank. Inspect captures alongside CPU
reports before drawing conclusions about progress.

The [writer](picture.omg) creates the requested file exclusively after
validation. Use an existing directory and a new name. Binary PPM (P6)
stores RGB triples from the top left, expanding levels 0–14 (including
shadow/highlight) linearly to the nearest 8-bit value. This is a digital color reference
without aspect correction or analog filtering.

Frame mode exits 0 after closing the image successfully. Codes 1–5 retain
the meanings above. Code 6 indicates an early CPU stop and 7 an exhausted
instruction budget. Code 8 indicates incomplete or unsupported rows,
invalid widths or conflicting widths on enabled lines. The diagnostic
uses zero-based rows. Those failures create no image.
Code 9 indicates a create, write or close failure. A failed write or close
can leave a partial new file.

### Check the cartridge processor

Frame, series and audio runs with an [SVP cartridge](../../consoles/genesis/core/svp/README.md)
print an additional `SVP` line before the Z80 report. Check the DSP
retirement count, word PC, command and flags. An `unsupported` word
indicates the DSP stopped even if the main CPU reached its limit.
The [race comparison](compatibility.md#virtua-racing) uses the
`virtua-left-4500` and `virtua-right-4500` tapes.

### Schedule a board reset

In frame, series or audio mode, use `--reset N` for a single
[board reset](../../consoles/genesis/console.omg) immediately before
field N. Choose 2 through the target field inclusive. Supply the
instruction limit first if present and the tape last.

~~~sh
build/genesis/omega-program --series 300 4200 game.zip build/restart.ppm 96000000 --reset 1801
~~~

This example captures field 1800, reloads the MC68000 vectors, then
captures fields 2100 through 4200 on the same board. RAM and cartridge
save storage persist. Controller input continues at pair 1801. The
instruction limit, reported retirements and audio sample timeline span
the entire run. The CPU's own cycle counter restarts. The probe reports
the reset when reached. Exact external reset pulse timing remains open.

### Reload a cartridge save on a fresh board

For frame or series capture use `--reload N` in place of `--reset N`.
Immediately before field N, the [frame driver](frame.omg) exports
the committed cartridge save, powers the same image with the same
region, slot, revision and opcode settings, and imports the bytes.
Work RAM, mapper registers, CPU and device state start fresh. The
save stays in memory for this run. No save file is read or written.
Exit 13 means no persistent device or a failed save transfer.

~~~sh
build/genesis/omega-program --series 100 900 game.zip build/reload.ppm --reload 301
~~~

Fields 1–300 run from a blank device. At 301 the tape and instruction
budget continue while hardware clocks and sound counters start over.
The reported retired instruction total spans both boots. Compare the
game's own load screen or record before and after power-on. The
`restored_bytes` count gives the capacity copied, including unused
bytes. Initialization alone does not demonstrate restored progress.

### Capture a series of checkpoints

Use `--series <interval> <target> <image> <new.ppm> [instructions] [--reset N|--reload N] [--tape <file>]`
to inspect a route from power-on without replaying the introduction for
every picture. Choose an interval from 1 through the target field.
The [driver](series.omg) samples every multiple of the interval and
always includes the target once. For example, 600 and 1500 capture
fields 600, 1200 and 1500. The whole run shares one instruction limit
and one continuous controller recording. The summary reports the last
picture's dimensions and the cumulative sound counters.

The output is a stream of consecutive P6 images. Each has its own
header and may differ in dimensions. Some viewers only show the first
image. The [splitter](replays/capture.omg) writes one file per image in
order, beginning with `00001.ppm`. Use new destinations for both steps.

~~~sh
omega build --offline --build-dir build/replays apps/genesis_probe/replays/build.omg
build/replays/omega-program --gameplay build/genesis/routes
build/genesis/omega-program --series 300 5400 phantom.zip build/route.ppm 288000000 --tape build/genesis/routes/phantom-right-5400.pad
build/replays/omega-program --split build/route.ppm build/genesis/checkpoints
~~~

Use `--gameplay` for the [early and late direction checks](compatibility.md#direction-changes-before-and-after-transitions),
[five menu follow-ups](compatibility.md#menu-follow-up),
[HardBall III](compatibility.md#hardball-iii),
[NFL '95 controller assignment and later plays](compatibility.md#replaying-the-development-cartridges),
[Sensible Soccer](compatibility.md#region-and-menu-checks),
[Blockbuster and NBA Jam TE](compatibility.md#acclaim-tournament-boards),
[Virtua Racing](compatibility.md#virtua-racing),
[delayed audio checks](compatibility.md#delayed-audio),
[pause and character selection](compatibility.md#pause-and-character-selection),
[Phantasy Star II adventures](compatibility.md#phantasy-star-ii-adventures),
[Phantasy Star II in town and on the world map](compatibility.md#phantasy-star-ii),
[Phantasy Star II combat](compatibility.md#battles-on-mota),
[Phantasy Star III, Shining Force II and Shadowrun](compatibility.md#town-movement-and-street-combat),
[Phantasy Star IV movement and saves](compatibility.md#academy-save-and-cold-boot),
[Pier Solar, Mortal Kombat, The Magic School Bus and Technocop](compatibility.md#leaving-the-house-and-checking-other-controls),
[seaQuest DSV](compatibility.md#seaquest-dsv-and-chkw),
[NHL All-Star Hockey 95](compatibility.md#nhl-all-star-hockey-95),
[ATP Tour Championship Tennis](compatibility.md#atp-tour-championship-tennis),
[World Championship Soccer II](compatibility.md#world-championship-soccer-ii),
[Soul Blade and Tekken Special](compatibility.md#fighting-game-cartridge-registers),
[Streets of Rage 3 Stage 1 and Battle](compatibility.md#streets-of-rage-3),
[six further control checks](compatibility.md#from-menus-to-controlled-play)
and [R.B.I. Baseball](compatibility.md#rbi-baseball)
in place of the default ten recordings. Use `--pal` for Sensible Soccer and Fantastic Dizzy
and `--japan` for Sonic Eraser. Store the output
locally. A 320×224 picture occupies 215,055 bytes. The splitter needs
the same disk space again. The probe creates the stream only after
validating the first checkpoint. Later CPU, budget or raster failures
leave earlier checkpoints on disk and return the corresponding frame
exit code. A write failure can leave a partial picture. The splitter
reports an incomplete header or pixel payload and keeps complete images.

### Capture paired recordings in a batch

Use `--pairs <interval> <first.pad> <second.pad> <new-directory> <image> ...`
to run two equal-length recordings on each cartridge. The tape length sets
the target. Region, revision, slot and format options apply to every image.
Group images by those settings. Each starts from a newly powered board.

~~~sh
build/replays/omega-program --gameplay build/genesis/pair-inputs
build/genesis/omega-program --pairs 300 build/genesis/pair-inputs/move-left-3600.pad build/genesis/pair-inputs/move-right-3600.pad build/genesis/pairs game.zip revision.zip
build/replays/omega-program --compare 300 build/genesis/pair-inputs/move-left-3600.pad build/genesis/pairs/00001-a.ppm build/genesis/pair-inputs/move-right-3600.pad build/genesis/pairs/00001-b.ppm
~~~

The [paired driver](pairs.omg) writes shared pictures to both files up to
the last checkpoint before either controller changes. It copies the board
and the remaining instruction budget at that checkpoint. Each branch gets
288,000,000 instructions including the shared part. In the example, inputs
first differ at 2701. Each cartridge requires 4,500 simulated fields
instead of 7,200. Identical tapes share the entire run, including a partial
last interval. Use two independent `--series` runs to test determinism.

In argument order, `00001-a.ppm` holds the first image's first recording,
`00001-b.ppm` its second, and `00002-a.ppm` starts the next pair. Keep
the log for the image names, branch status and sound counters. The probe
reserves the files before opening each cartridge. A failed pair may leave
empty or partial output. Later images still run and the batch returns 11
if any pair failed. A new invocation requires a fresh directory.

For a CPU stop (`status=6`), the branch line includes the PC, opcode,
access address and reason from the single-run report. A stop before
the fork appears on both lines. After the fork check each line
independently. `--coverage` accepts older logs without these details
and leaves the failed branch's PCM field count empty in either case.

Successful `First` and `Second` lines also summarize the
[mixed stereo output](activity.omg). These measurements cover the
shared prefix and every completed video field on that branch,
including the fields between picture checkpoints.

* `pcm_fields` counts video fields where either channel changed
  between samples within that field.
* `pcm_first` and `pcm_last` give the first and last such field,
  numbered from one. Both are zero when the count is zero.

Constant output on either channel can raise a chip's active sample
counter without producing a varying signal. These measurements ignore
steps exactly between fields, count even a one-unit change and cannot
tell whether the output is audible or correct. Use the
[mixed output comparisons](compatibility.md#mixed-output-during-replays)
to distinguish a silent menu from a later loss of sound.

### Review a batch

Use the same interval and tapes, the numbered directory and the expected
number of cartridges. For the two-image example above, run

~~~sh
build/replays/omega-program --review 300 build/genesis/pair-inputs/move-left-3600.pad build/genesis/pair-inputs/move-right-3600.pad build/genesis/pairs 2 > build/genesis/review.csv
~~~

The [reviewer](replays/review.omg) checks pairs 1 through the supplied
count. Match the `number` column to the probe's image log. Missing,
truncated or malformed pairs and changes before input diverges produce
an `invalid` row and a nonzero exit after all rows have been written.
Check the log for failed writes and CPU stops as well.

* `p1` and `p2` are the first fields with different inputs for each pad.
  `differences` counts unequal pictures between branches. The first
  and last such fields are in `first_difference` and `last_difference`.
* For each branch, `last_motion` is the last field whose sampled picture
  differs from the preceding one. The first picture has no predecessor.
  Field zero means no change was observed.
* `solid_count` counts single-color pictures, including nonblack frames.
  `final_solid` is 1 if the last picture has only one color.

These columns help select captures for inspection. A moving menu or a
fade can change every picture. Verify movement in play and listen to
the sound before assigning a compatibility rating.

To inspect pairs with zero differences, append a new directory path
after the count. The reviewer copies the final P6 picture from each
complete matching pair at its original resolution. The extra `still`
column maps the original pair number to the file in that directory.
For example, `still` 3 means `00003.ppm`. Numbering starts at 1 and
skips differing pairs (0) and invalid pairs (empty). A write failure
marks this and subsequent matches `error` and makes the command fail.
Keep these pictures local. Check `p1` and `p2` before interpreting a
match, since identical tapes can also produce identical pictures.

### Join pair logs to reviews

Save the probe's standard output from each `--pairs` invocation. Keep
it together with that run's `--review` CSV. Pass the two paths in that
order for each batch, using UTF-8 without a byte order mark.

~~~sh
build/replays/omega-program --coverage first.log first.csv second.log second.csv > coverage.csv
build/replays/omega-program --coverage --audio first.log first.csv second.log second.csv > timing.csv
~~~

The [coverage report](replays/coverage.omg) keeps one row per pair,
including invalid captures. It adds the log path, image path, system,
pair status and each branch's count of fields with varying mixed
output. A blank PCM column means the log lacks a measurement. Zero
means measured silence or constant output. The optional `still` column
stays in the original review. Paths may contain commas. Double quotes
and line breaks in paths are unsupported.

The command checks batch lengths, row order, branch results, field
counts and input timing. It requires both branch reports even for
failed pairs. On error, discard partial output. Check `pair_status`
and `status` before counting responses. A successful join can include
failed captures. Two runs with the same dimensions and input timing
can pass these checks even if their reviews were swapped. Keep the
original manifests, tapes and log paths to verify identity. Compare
payload digests locally when paths or editions differ. Keep the
combined report local too.

Pass `--audio` immediately after `--coverage` to include four columns
after the two PCM counts. `pcm_first_a` and `pcm_last_a` are the first
and last fields with varying output on the first recording. The
corresponding `_b` columns describe the second. Fields start at one.
Both endpoints are zero for measured constant output and blank for
missing timing. Counts alone cannot locate the signal.

Compare the last active field with the first controller change (`p1`
or `p2`, ignoring zeros). If both recordings go quiet before then,
check for a pause or a menu in the pictures. A late active field
can also be an isolated effect. These ranges do not imply continuous
music, correct levels or accurate reproduction. The join rejects
incomplete ranges, endpoints outside the run and counts that cannot
fit between the endpoints.

### Compare two recordings

Use the [replay tool](replays/main.omg) with the capture interval
and two pairs of tape and series files. Use the same image, probe,
region and reset options on both runs. For this comparison each tape
must run exactly to the target. The two bytes per field determine
the expected picture count, including the last partial interval.

~~~sh
build/replays/omega-program --gameplay build/genesis/checks
build/genesis/omega-program --series 150 7200 game.zip build/left.ppm 288000000 --tape build/genesis/checks/late-left-7200.pad
build/genesis/omega-program --series 150 7200 game.zip build/right.ppm 288000000 --tape build/genesis/checks/late-right-7200.pad
build/replays/omega-program --compare 150 build/genesis/checks/late-left-7200.pad build/left.ppm build/genesis/checks/late-right-7200.pad build/right.ppm
~~~

The JSON records SHA-256 for the tapes and series in argument order,
the first changed field per pad and every sampled field with different
picture bytes. It rejects malformed streams, missing or extra pictures
and differences before the first changed input. The files contain no
field numbers or cartridge IDs. Keep the probe reports with the result
to check the run settings. Inspect the scenes themselves for player
control. Menu changes and delays can also cause differences. The tool
holds both series in memory during comparison. Allow about 21 MiB per
100 pictures at 320×224 for each file.

## Stereo capture

Use `--audio <field> <image> <new.wav> [instructions] [--reset <field>] [--tape <file>]`
with the same limits as frame mode. The [WAV writer](wave.omg) records
from power through the requested field as 16-bit stereo PCM at 53,267 Hz
for NTSC or 52,781 Hz for PAL. The [board](../../consoles/genesis/console.omg)
rounds the master clock divided by 1,008 to the nearest Hz for the WAV
header. Drawing is skipped. The
output path must be new. A CPU stop or exhausted budget creates no file.
An output failure returns 9 and can leave a partial new file.

If the 68000 accesses the empty expansion window, a separate line
reports `empty_reads`, `empty_writes` and the first byte address of
each in decimal. Zero for an address means no such access occurred.
Check unexpected traffic for missing cartridge registers or bad pointers.

Both capture modes report Z80 instructions, PC, accepted interrupts,
bank reads, accepted YM data writes and PSG writes from the Z80.
`unmapped` counts unsupported Z80 memory transfers and `first` gives
the first such address in decimal. The CPU count restarts on sound reset.
When present, `unused_reads` counts reads from the Z80's undriven
`$6000–$7EFF` range separately. `rejected_fm` is the subset of
`unmapped` caused by unsupported YM writes. `first_fm_address` and
`first_fm_value` give the first rejected nine-bit register and byte
in decimal. A missing counter means zero on this build.

`dropped_ram_writes` counts MC68000 write transfers to Z80 RAM at
`$A00000–$A03FFF` without a sound bus grant. Each byte or aligned word
counts once. `first_dropped_ram` is the original 24-bit bus address in
decimal, including the mirror bit. The count survives sound and CPU
reset and clears at power-on. Check this separately from `unmapped`
when a [driver upload](compatibility.md#interrupted-sound-driver-uploads)
leaves the Z80 running but silent.

`bank_misses` counts the banked subset of `unmapped`.
`first_bank_miss` records the first such 24-bit address in decimal,
using the bank selected at the transfer. The earlier `first` field
still uses the Z80's 16-bit address and can refer to a local fault.
`empty_bank_reads` and `empty_bank_writes` count [unused expansion
space](../../consoles/genesis/README.md) separately from `unmapped`.
`first_empty_bank` gives the first address of either kind in decimal.
Check both groups for unexpected sample pointers, as in the
[NFL '95 trace](compatibility.md#z80-bank-addresses).

YM `key_ons` counts writes raising at least one manual key.
`csm_edges` counts chip sample edges with [automatic channel 3 keys](../../consoles/genesis/core/audio/YM2612.md#automatic-channel-3-keys)
asserted, including adjacent edges. `dac_writes` counts DAC data
writes from either CPU. All three reset on sound reset. Each
`*_active` counter counts stereo pairs with a nonzero contribution
from that source before final mixing. The sources can overlap.

## Replay two controllers

Pass `--tape` followed by a local file path in frame, series or audio mode. The [reader](tape.omg)
loads a headerless binary file containing two bytes per field, P1 then
P2. Pair one applies after power-on, before the first CPU instruction. Each
following pair takes effect at the start of the next raster call, including
fields skipped for drawing. All polls within the same field see the same
buttons. The guest controls TH selection and port direction as usual.

Each byte matches the [three-button port](../../consoles/genesis/core/ports.omg)
with a set bit indicating a press. Bits 0 through 7 are Up, Down, Left, Right,
B, C, A and Start. For example, the six bytes `00 00 80 10 00 00` (hex)
release both pads in field 1, press P1 Start and P2 B in field 2, then
release both in field 3. Store the bytes themselves without separators.
Omitting the option leaves both controllers released throughout.

The file must contain whole pairs through the target field. Extra complete
pairs are allowed up to 18,000 fields (36,000 bytes) so the same replay can
be inspected at several points. Exit 10 indicates an unreadable, empty,
incomplete or oversized tape and creates no output. Use identical cartridge
bytes and tape when comparing runs.

### Replay six-button controllers

Use `--six <system.pad> <extras.pad>` in place of `--tape <file>` in frame,
series or audio mode. The first tape retains the ordinary P1 and P2 inputs.
The second has one byte per player in the same order on every field.
Add 1 for Z, 2 for Y, 4 for X and 8 for Mode. Bits 4 through 7 must be zero.
Both files must cover the target. The probe ignores any later fields.

Holding Mode on the first field or the field of a cold reload selects
three-button mode independently for each pad. A board reset or a series
boundary preserves that choice. J-Cart inputs remain released.

With the `--gameplay` recordings in `build/routes`, repeat this command with
`six-x-3600.pad` and a fresh output name to isolate the effect of P1 X.

~~~sh
build/genesis/omega-program --series 60 3600 game.zip build/idle.ppm 288000000 --six build/routes/move-left-3600.pad build/routes/six-idle-3600.pad
~~~

Use `--six-pairs <interval> <system.pad> <extras-a.pad> <extras-b.pad> <new-directory> <image> ...`
to isolate the extra buttons across several cartridges. The two extra
tapes must have the same length. The system tape drives both runs and
must cover that length. Both inputs on both ports participate in deciding
whether a checkpoint can be shared. The first field of each run sets its
own Mode configuration, which survives the shared checkpoint.

~~~sh
build/genesis/omega-program --six-pairs 40 build/routes/spar-left-4800.pad build/routes/arena-idle-4800.pad build/routes/arena-x-4800.pad build/spar game.zip > build/spar.log
build/replays/omega-program --review 40 build/routes/arena-idle-4800.pad build/routes/arena-x-4800.pad build/spar 1 > build/spar.csv
build/replays/omega-program --coverage --audio build/spar.log build/spar.csv
~~~

Use the extra tapes in the same order for `--review` and `--compare`.
See the [combat checks](compatibility.md#checking-extra-buttons-during-combat)
for the Mode control and menu sequences.

### Replay a Menacer receiver

Use `--menacer BUTTONS AIM` in place of `--tape` for a frame, series
or audio capture. The first file contains ordinary P1 input and the
Menacer buttons in the P2 byte. Use the pad masks for A (trigger),
B, C and Start. The [receiver](../../consoles/genesis/core/lightgun.omg)
drives the four input bits active high. P2 direction bits have no effect.

The second file gives the falling TH edge for each field, as two bytes.
The first byte is a fraction of a scanline measured from the HINT edge.
The second is a zero-based scanline. Use 255 for an offscreen shot.
For a line of `period` master ticks, the edge occurs at
`1 + floor(fraction * period / 256)` on that line. These are receiver
timings. The [counter wraps](../../consoles/genesis/core/video/VDP.md#external-input)
inside the line and games apply their own offsets, so a larger
fraction can put the crosshair farther left.

Generate the [gameplay recordings](#generate-the-regression-tapes) in
`build/routes`. Use `--menacer-pairs` to vary the two aim recordings
with a shared button file. Use the aim files for the review too.
Here the review columns P1 and P2 refer to the first different
fraction and scanline respectively.

~~~sh
build/genesis/omega-program --menacer-pairs 60 build/routes/tomatoes-fire-3000.pad build/routes/tomatoes-early-3000.pad build/routes/tomatoes-late-3000.pad build/range menacer.zip
build/replays/omega-program --review 60 build/routes/tomatoes-early-3000.pad build/routes/tomatoes-late-3000.pad build/range 1
~~~

See [Menacer results](compatibility.md#menacer-receiver) for the
corresponding Body Count and T2 controls.

### Replay a Justifier

Use `--justifier BUTTONS AIM` for a frame, series or audio capture.
Port 1 keeps its pad. The second button byte drives the blue gun on
port 2 with A (64) for the trigger and Start (128). Leave both bits
clear to release the buttons. The [port](../../consoles/genesis/core/lightgun.omg)
converts them to active-low inputs. The probe leaves the optional
pink gun disconnected.

Use the same [fraction and scanline format](#replay-a-menacer-receiver)
as the Menacer. A scanline of 255 suppresses the sensor edge while
leaving the trigger available for offscreen shots. The paired command
compares two aim files with identical buttons. Use the same aim files
in the review. `early` and `late` refer to the time within a line.

~~~sh
build/genesis/omega-program --justifier-pairs 30 build/routes/patrol-shots-3000.pad build/routes/door-early-3000.pad build/routes/door-late-3000.pad build/bank lethal-enforcers.zip
build/replays/omega-program --review 30 build/routes/door-early-3000.pad build/routes/door-late-3000.pad build/bank 1
~~~

See the [Lethal Enforcers results](compatibility.md#konami-justifier)
for the sequel's recordings and the score checks.

### Replay four J-Cart controllers

Use `--jcart <system.pad> <cartridge.pad>` in place of `--tape <file>` in
frame, series or audio mode. Both files have the same two-byte format.
The first drives P1 and P2. The second drives P3 and P4 through the
[cartridge connector](../../consoles/genesis/core/SRAM.md#codemasters-and-j-cart).
Each tape must cover the target. Extra fields in either file are ignored.
The probe returns 12 without creating a capture if the board lacks
cartridge controller ports. Ordinary `--tape` keeps P3 and P4 released.

~~~sh
build/genesis/omega-program --series 150 4050 game.zip build/four.ppm 288000000 --jcart build/pads/left-4200.pad build/routes/streets-battle-away-4050.pad
~~~

Keep the console tape fixed and vary the cartridge tape to check the
extra controllers. For `--compare`, supply the two cartridge tapes with
their respective series. The comparison's P1 and P2 then refer to P3
and P4. The separate `--pairs` batch command accepts only console tapes.

### Generate the regression tapes

Run the [generator](replays/main.omg) from the repository root with a new
output directory. It writes ten input files by default or 665 with `--gameplay`.

To change a recording, find its index in [the replay tests](replays/tests.omg)
and follow [the route index](replays/routes.omg) to the family that owns it.
The [input helpers](replays/routes/input.omg) combine overlapping buttons and
apply any delay before writing to one of the two controller ports.
Keep existing indices and filenames stable. When appending a pair, update
the final family's `LAST_GAMEPLAY`, add both hashes and check the catalog
bounds in the tests. The CLI reads its limits from the route index.

See [getting past setup and long introductions](compatibility.md#getting-past-setup-and-long-introductions)
for the sports, racing, combat and adventure replay timings. The
[team selection and live play checks](compatibility.md#team-selection-and-live-play)
cover controller assignments, kick returns, later downs and faceoffs.
The [three-button pad checks](compatibility.md#three-button-pad-release)
use the 6000-field `ravine` and `sortie` pairs to separate Start from C during play.
For games that count how long Start is held, compare the [seven- and
eight-field presses](compatibility.md#holding-start-on-a-three-button-pad)
in `brawl-seven` and `brawl-eight`. The `escape` pair adds a later Start
press to `brawl` to leave a pause or inventory screen.
For [mission entry and steering](compatibility.md#mission-entry-and-steering),
compare `patrol-plane` with `skyline` to isolate a single Start press
in Exo Squad. Use `squad` to check flight after resuming.
For [Pringles stage selection](compatibility.md#pringles-stage-selection)
compare the three `chips` pairs before the longer `crunch` run.

~~~sh
omega build --offline --compare-tests --build-dir build/replays apps/genesis_probe/replays/build.omg
build/replays/omega-program build/genesis/pads
build/genesis/omega-program --frame 4200 game.zip build/left.ppm 288000000 --tape build/genesis/pads/left-4200.pad
build/genesis/omega-program --frame 4200 game.zip build/right.ppm 288000000 --tape build/genesis/pads/right-4200.pad
~~~

Use `control-1800.pad` and `move-1800.pad` for the
[initial comparisons](compatibility.md#controller-comparisons).
The [late direction tests](compatibility.md#late-direction-tests) use
`left-4200.pad` and `right-4200.pad`, then `left-6060.pad` and
`right-6060.pad`. Each longer tape continues **Right** at 4200.
The four [anchor replays](#longer-gameplay-checks) use
`sonic-6000.pad`, `ristar-6000.pad`, `shinobi-iii-6000.pad` and
`gunstar-heroes-6000.pad`. The [tests](replays/tests.omg) compare each
tape against the digest of the original recording.

For [flight, jumping and hex movement](compatibility.md#flight-jumping-and-hex-movement)
use `--pairs 120` with the left and right files for `herzog-units`,
`herzog-flight`, `nyn` and `daimyou`. Run `nyn` on both Tanglewood images.

For [Stadium battles and campaign orders](compatibility.md#stadium-battles-and-campaign-orders)
run `--pairs 120` with `stadium-left` and `stadium-right` for the cartridge
access, then `stadium-retry` and `stadium-expire` for Continue. Compare
`wu-order` and `wu-amount` separately in Sangokushi V.

For [Feng Shen and other Taiwanese cartridges](compatibility.md#feng-shen-saves-and-other-taiwanese-cartridges)
use `--pairs` at the listed interval for the ordinary runs. Compare
`fourth-save-13440.pad` and `fourth-empty-13440.pad` in separate
`--series 120 13440` runs with `--reload 6601` for slot four.

For [role-playing games](compatibility.md#role-playing-games-and-cartridge-ram)
compare the left and right routes with `--pairs 120`. Run
`terra-new-6720.pad` and `terra-empty-6720.pad` separately with
`--series 120 6720` and `--reload 3401` to check cartridge initialization.

For [strategy turns and campaign saves](compatibility.md#strategy-turns-and-campaign-saves)
use `--pairs` for orders and movement. For saves run each tape
independently with [a fresh board](#reload-a-cartridge-save-on-a-fresh-board).
Use `--reload 5401` for Romance of the Three Kingdoms III and
`--reload 7801` for Nobunaga's Ambition. Check the slot and the
first order after loading against the empty run.

~~~sh
build/replays/omega-program --gameplay build/strategy
build/genesis/omega-program --series 120 8280 game.zip build/saved.ppm 288000000 --reload 5401 --tape build/strategy/beiping-save-8280.pad
build/genesis/omega-program --series 120 8280 game.zip build/empty.ppm 288000000 --reload 5401 --tape build/strategy/beiping-empty-8280.pad
~~~

For [track events and pitching](compatibility.md#track-events-and-pitching)
use interval 60. Compare `sprint` with `coast` on the track, `c` with
`run` in the hurdles and `left` with `right` on the baseball field.
Read the finish times or check the batter and the count. Both longer
baseball recordings continue the shorter left recording.

~~~sh
build/replays/omega-program --gameplay build/track
build/genesis/omega-program --pairs 60 build/track/finish-sprint-3300.pad build/track/finish-coast-3300.pad build/finish gold.zip
build/replays/omega-program --review 60 build/track/finish-sprint-3300.pad build/track/finish-coast-3300.pad build/finish 1
~~~

For [football and soccer after kickoff](compatibility.md#football-and-soccer-after-kickoff),
use interval 60. In ESPN Sunday Night NFL compare `pontiac-a` and
`pontiac-b`. Both pairs change only the second controller's direction.
Check the down and ball position on the play selection screen and
inspect the field markings during play.

~~~sh
build/replays/omega-program --gameplay build/kickoff
build/genesis/omega-program --pairs 60 build/kickoff/pontiac-b-left-7200.pad build/kickoff/pontiac-b-right-7200.pad build/drive espn.zip
build/replays/omega-program --review 60 build/kickoff/pontiac-b-left-7200.pad build/kickoff/pontiac-b-right-7200.pad build/drive 1
~~~

For [golf shots and putting](compatibility.md#golf-shots-and-putting),
use `sawgrass` on either revision of the original PGA Tour Golf.
Compare the second shot distances on hole one and continue through
the transition to hole two. For PGA Tour Golf III, use `fairway`
for the drive and `fringe` for a separate change while putting.

~~~sh
build/replays/omega-program --gameplay build/golf
build/genesis/omega-program --pairs 60 build/golf/sawgrass-left-9000.pad build/golf/sawgrass-right-9000.pad build/round pga07.zip pga09.zip
build/replays/omega-program --review 60 build/golf/sawgrass-left-9000.pad build/golf/sawgrass-right-9000.pad build/round 2
~~~

For [Mega Games and Worms selections](compatibility.md#mega-games-and-worms-selections),
use `storm-pack` for Alien Storm and `grid` for the main race in
Super Monaco GP. In Worms compare `league` with `league-start` to
check whether the teams have entered play.

For [racing controls](compatibility.md#racing-controls), compare `gear-b`
and `gear-c` in Top Gear 2 at interval 60. Check speed and lap count
even when both pairs give the same number of different pictures.
Use `gearbox` to steer earlier and follow recovery from a rollover.

~~~sh
build/replays/omega-program --gameplay build/racing
build/genesis/omega-program --pairs 60 build/racing/gearbox-left-6000.pad build/racing/gearbox-right-6000.pad build/track topgear2.zip
build/replays/omega-program --review 60 build/racing/gearbox-left-6000.pad build/racing/gearbox-right-6000.pad build/track 1
~~~

For [basketball tipoffs and controller assignment](compatibility.md#basketball-tipoffs-and-controller-assignment),
compare the original NBA Jam with `jam-te`, `jump` and `whistle`.
These recordings isolate the Start presses that pause and resume play.
Use `timeout` for a second direction change after resuming.

~~~sh
build/replays/omega-program --gameplay build/tipoff
build/genesis/omega-program --pairs 60 build/tipoff/timeout-left-12000.pad build/tipoff/timeout-right-12000.pad build/second-possession jam.zip
build/replays/omega-program --review 60 build/tipoff/timeout-left-12000.pad build/tipoff/timeout-right-12000.pad build/second-possession 1
~~~

For [NBA Live 95–98](compatibility.md#nba-live-95-through-98), generate the
gameplay set. The example checks the 1998 release. Use the same
pair for 96 and 97. For 95 substitute `court-early-left-6600.pad`
and `court-early-right-6600.pad` in both commands.

~~~sh
build/replays/omega-program --gameplay build/genesis/play
build/genesis/omega-program --pairs 100 build/genesis/play/court-left-6600.pad build/genesis/play/court-right-6600.pad build/court game.zip
build/replays/omega-program --review 100 build/genesis/play/court-left-6600.pad build/genesis/play/court-right-6600.pad build/court 1
~~~

The [Super Fighter RPG runs](compatibility.md#leaving-the-opening-areas)
use the same three commands. Choose the pair and checkpoint interval
for the release. Start each run with blank cartridge storage.

For games that pause on the last Start press or finish their opening
sequence later, see [timing the first controls](compatibility.md#timing-the-first-controls).
Use the interval for the selected pair in both commands. The horse
and pinball pairs change action buttons instead of direction.

For [World Series Baseball](compatibility.md#world-series-baseball-batting),
use the same commands with the take and swing tapes. For example, on
retail '95 use `plate95-take-4500.pad` and `plate95-swing-4500.pad`
at interval 60. Check the visiting team's controller label at field
1920 before comparing swings. Repeat with `plate95-late-take-9000.pad`
and `plate95-late-swing-9000.pad` at interval 120.

For the [startup and in-level checks](compatibility.md#startup-and-in-level-checks)
use the same two commands with the following tape stems and lengths.
Use a fresh directory for each capture. Only the probe takes `--rev1`,
before `--pairs`. The reviewer takes the same interval as the probe.

| Game | Tape stem | Fields | Interval | Console |
| --- | --- | ---: | ---: | --- |
| Demolition Man beta and retail | `rooftops` | 6000 | 150 | Export NTSC `--rev1` |
| Busytown, August 17 beta | `station-resume` | 6900 | 100 | Export NTSC |
| Busytown, other builds | `station` | 6900 | 100 | Export NTSC |
| Asterix and the Power of the Gods (U), map | `station` | 6900 | 100 | Export NTSC |
| Asterix, Gaulish Village | `village` | 5500 | 100 | Export NTSC |
| Asterix, Laudanum or Gaulish Forest | `camp` or `forest` | 8700 | 100 | Export NTSC |

For instance the camp files are `camp-left-8700.pad` and
`camp-right-8700.pad`. Both continue `station-left-6900.pad`.
Both forest files continue `station-right-6900.pad`.

For [pause and retry checks](compatibility.md#pause-and-retry-checks), use
the same commands with these pairs. For example `retry-left-4500.pad` and
`retry-right-4500.pad` test the next life in Kid Chameleon. P2 stays idle.

| Tape stem | Fields | Interval | First P1 difference | What to check |
| --- | ---: | ---: | ---: | --- |
| `resume` | 3600 | 180 | 2191 | Press Start at 1200 after the usual introduction. |
| `resume-early` | 3600 | 90 | 1221 | Move before losing the first life. |
| `resume-late` | 7200 | 180 | 5041 | Continue `resume-right` through 3600, then test steering again after identical movement. |
| `retry` | 4500 | 90 | 2091 | Press Start at 1200 and 1800, then use B and movement. |
| `retry-late` | 8100 | 90 | 5401 | Continue `retry-right` through 4500, jumping on both branches. |
| `retry-west` | 8100 | 90 | 5401 | Continue `retry-left` through 4500 to avoid the early continue screen in Taz-Mania. |
| `escape` | 10800 | 90 | 7741 | Continue `resume-late-right` through 7200, then steer with the same C presses. |
| `quarry` | 2700 | 30 | 1651 | Leave the lift in the Ocean Flintstones prototype and steer during a jump with A. |
| `quarry-late` | 5400 | 30 | 2791 | Continue `quarry-right` through 2700, then turn back or jump the gap. |
| `alley` | 5400 | 90 | 3511 | Enter stage one of [Power Rangers – The Movie](compatibility.md#power-rangers-the-movie) and move along the street. |
| `alley-late` | 9000 | 90 | 6391 | Continue `alley-right` and change direction during combat. |
| `industrial` | 2250 | 15 | 1322 | Compare `industrial-long-2250.pad` and `industrial-short-2250.pad` in [The Lawnmower Man](compatibility.md#the-lawnmower-man). |
| `industrial-late` | 3900 | 30 | 2251 | Continue the short turn and steer Left or Right through the next opening. |
| `flipper` | 3600 | 90 | 1501 | Hold Down then A before comparing Left with A against Right with C. Both direction and button differ. |
| `assign-early`, `assign`, `assign-mid`, `assign-late` | 3600 | 90 | 2191 | Select the left team on the Controllers screen in [NBA Action '95](compatibility.md#nba-action-95-controller-assignment). |

For [Taz, Frog Dude and The Flintstones](compatibility.md#taz-frog-dude-and-the-flintstones),
use interval 90 for both `resume` pairs.
For [The Ooze and Sonic](compatibility.md#the-ooze-and-sonic), use interval
120 for both `resume` pairs and 90 for both `retry` pairs. For the following
pairs append `-left` or `-right` and the field count, as in
`dump-beta-late-right-9000.pad`. Only the P1 direction changes.

| Tape stem | Fields | Interval | First P1 difference | What to check |
| --- | ---: | ---: | ---: | --- |
| `dump`, `dump-beta` | 6300 | 90 | 4591 | Take opposite paths from the pipe in Toxic Dump Part I. Use `dump-beta` through June 26. |
| `dump-late`, `dump-beta-late` | 9000 | 90 | 6661 | Continue the corresponding Left run through 6300, then move Down before steering. |
| `sphere` | 4500 | 45 | 2381 | With Sonic 1 attached, press A+B+C then Start to enter Blue Sphere. |
| `sphere-late` | 6300 | 45 | 4591 | Continue `sphere-right` through 4500, then turn again. |

For [Carmen Sandiego](compatibility.md#witness-interviews-and-flights)
use interval 90. In Where in the World use the early tapes for
Brazil and the ordinary ones for USA, Europe. For Where in Time
use the last two pairs. All three releases start with a new detective.

| Tape stem | Fields | First P1 difference | What to check |
| --- | ---: | ---: | --- |
| `case-early`, `case` | 5400 | 3501 | Compare `-up` with `-down` for the exit and witness interview. |
| `flight-early`, `flight` | 9000 | 6211 | Continue Down, then compare `-left` with `-right` for the destination and clock. |
| `time` | 14400 | 10111 | Compare `-left` and `-right` for Travel and Data in Mexico. |
| `time-late` | 18000 | 14941 | Continue Left to France and compare `-up` and `-down` in the search menu. |

## Checking player control

A title screen can start a demo on its own. Compare the same field after
the same menu inputs, varying one action during play. Inspect the position,
score and next piece as well as the report. In the left and right cases
below the instruction counts were identical despite the different moves.

These are short local observations on the NTSC export board with the
[controller replay change](https://github.com/CathedralOS/Nostalgia/pull/287)
and the [sound bank latch](https://github.com/CathedralOS/Nostalgia/pull/289).
Use a matching cartridge revision. A different revision or a timing fix
can change when the game accepts input. No cartridge or capture is included.

For each run start with 3,600 zero bytes. Set the P1 byte at zero-based
offset `2 * (field - 1)` for every field in each inclusive interval. Keep
P2 released. Use a fresh output path for each run. For example, to check
the drop case after preparing its input file, run

~~~sh
build/genesis/omega-program --frame 1320 game.zip build/drop.ppm 40000000 --tape build/drop.pad
~~~

For Columns (USA, Europe), press Start (hex 80) on fields 430–437,
540–547, 650–657 and 760–767 in **every** run. The control releases
everything afterward. Each row starts again from power.

| Extra P1 input, hex | Field | Observation on the left playfield |
| --- | ---: | --- |
| None | 1200 | Blue, purple, yellow from top to bottom at x=64 |
| Left (04) on 1170–1175 | 1200 | Same stack one column left at x=48 |
| Right (08) on 1170–1175 | 1200 | Same stack one column right at x=80 |
| B (10) on 1170–1175 | 1200 | Yellow, blue, purple at x=64 |
| Left on 1170–1175, Down (02) on 1190–1310 | 1320 | Two stacks placed, score 49. Control still at zero |
| Left on 1170–1175, Down on 1190–1580 | 1640 | Game Over at 82. Control still playing at zero |

For Altered Beast (USA, Europe), press Start **only** on fields 430–437.
Compare field 1140 with and without Right on fields 1110–1122. The player
moves closer to the first enemy while the background stays fixed.

Repeat from power with the same inputs and compare the entire PPM and
report. This checks repeatability at selected fields. It leaves physical
hardware accuracy, audio, later levels and sustained play unverified.

## Longer gameplay checks

For [paired continuations](compatibility.md#continuing-all-four-anchors)
of all four 6000-field checks, generate the `--gameplay` set. Each
continuation preserves both controller streams through field 6000.

These local NTSC runs used the [YM2612 key and register decoder](../../consoles/genesis/core/audio/YM2612.md)
and a sibling Silicon MC68000 with ABCD. Without ABCD, Shinobi III stops
at PC `$96CC` after the title menu. Gunstar Heroes also needs the
[sound RAM word write](../../consoles/genesis/PROVENANCE.md) behavior.

Each Start field below begins a six-field press. In the control run,
release both pads otherwise. In the movement run, also hold P1 Right
from the listed field through field 1,800 and add C for ten fields
starting 140 fields after Right begins. At field 1,800 all four games
showed different player positions or scrolling compared with the control.

| Cartridge | Start fields | First Right | Field 6,000 with continued input |
| --- | --- | ---: | --- |
| Sonic The Hedgehog (USA, Europe) | 600 | 980 | Green Hill loop, 24 rings |
| Ristar (USA, Europe) | 600, 700, 800, 900, 1000 | 1390 | At the first ledge with a hand extended |
| Shinobi III - Return of the Ninja Master (USA) | 600, 700, 900 | 1630 | Forest, 4,500 points with the Z80 running |
| Gunstar Heroes (USA) | 600, 700, 800, 900, 1000, 1100, 1200, 1300 | 1470 | Past the forest enemies, 73 vitality |

To continue the movement tape, hold Right and pulse B and C through
field 6,000. For each field set `offset = field - 1801`. Hold B when
`offset % 47 < 6` and C when `offset % 97 < 12`. Keep P2 released.
Use a 12,000-byte tape and an explicit instruction budget.

~~~sh
build/genesis/omega-program --frame 6000 game.zip build/late.ppm 96000000 --tape build/long.pad
~~~

These are historical results. See the [periodic wait retest](compatibility.md#periodic-bus-waits-and-pac-man-2)
for the latest 6000-field pictures and input comparisons.
These checks sample the target field only. Ristar's untouched intro at
field 600 also renders directly in shadow/highlight mode at 320 × 224.
The earlier run with an idle Z80 reached the cave at 4,750 points in
Shinobi III. The other three final pictures matched their earlier runs.

### Sound driver results

The 6,000-field movement runs each produced 5,333,571 stereo pairs
with zero unmapped Z80 memory transfers. These are local probe counts
for the revisions above. All four runs had PSG activity despite zero
Z80 PSG writes because the MC68000 also drives that port.

| Game | Z80 instructions | YM key-ons | DAC writes | FM active pairs | DAC active pairs | PSG active pairs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Sonic | 38,804,314 | 1,486 | 929,042 | 4,538,124 | 4,906,253 | 3,405,234 |
| Ristar | 40,048,047 | 2,944 | 554,939 | 4,742,899 | 3,715,797 | 3,845,350 |
| Shinobi III | 38,951,382 | 1,711 | 591,282 | 4,962,563 | 3,701,688 | 3,326,740 |
| Gunstar Heroes | 44,490,197 | 1,910 | 631,400 | 4,693,429 | 2,338,288 | 4,424,105 |

The counts establish sound driver execution and signal activity. Timing,
instrument timbre, mix levels and effects still need comparison against
hardware. See the [FM detune checks and input sequences](compatibility.md#fm-detune-and-sound-during-play),
[modulation comparisons](compatibility.md#fm-modulation-checks) and
[FM limits](../../consoles/genesis/core/audio/YM2612.md#fm-output).
