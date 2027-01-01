# Game Pak to CPU registration

[Fixture dimensions](../../../consoles/n64/hardware/enclosure/console/edge/README.md) · [Mechanical inspector](../README.md) · [Motherboard registration](../../../consoles/n64/hardware/board/motherboard_reference.md)

**Keep the eight-position fixture unpowered and separate from original hardware.** With the trial guide removed, the trial supply blade overlaps the ground position of a standard card. Its read blade sits over a position used for +12 V on revision 03. A donor card can leave this pad disconnected. The actual contact force, continuity and resulting current path are unverified.

Build [`n64_inspect`](../README.md), then run `n64_inspect mating`. Exit zero means the survey ran on a valid trial assembly. Any reported conflict remains a blocker. `copper` independently checks the authored eight circuits. `GamePakContactTests` checks the frame, drill coordinates, angled slot and blade projection. The survey makes no artwork changes.

Run [`n64_inspect pressure`](socket/README.md) for a separate opposed-bank mechanical study. It checks the actual [gauge](gauge/README.md) against all 50 proposed metal sections and measured P6 drill stations, including skew and preload limits.

## Export and inspect the keyed trial

From an empty directory beside the inspector build, run

```sh
../inspect/n64_inspect eight
kicad-cli pcb drc --all-track-errors --severity-all --format json -o drc.json unpowered-eight.kicad_pcb
kicad-cli pcb export ipcd356 -o unpowered-eight.d356 unpowered-eight.kicad_pcb
```

[The exporter](trial.omg) imports the emitted KiCad board again, compares its artwork with the ZIP and verifies the routed key against the trial receiver. Check the 32 perimeter segments, eight exposed fingers and 30 × 7.06 mask opening. Separately run `fingers` to confirm a 50-position plain gauge reaches the outside rails but fails the trial key clearance. Never force this fit. The [guide study](../../../consoles/n64/hardware/enclosure/console/edge/README.md#reject-an-incompatible-edge) explains the rejection depth. The survey below still projects the incompatible blade positions with the bridge absent.

## Check the four donor exports

Run [`n64_inspect pins`](sources.omg) on locally exported data. [The pin table](pinout.omg) relates schematic signals to each board’s actual net names. The command checks each source independently, including documented disagreements. It fails on a missing, repeated, swapped or misregistered station. A successful run establishes nominal source assignments only.

| Local variable | Source to export | Records checked | Source terms |
| --- | --- | --- | --- |
| `P5` | [RWeick CPU-03](https://github.com/RWeick/NUS-CPU-03-Nintendo-64-Motherboard/blob/168bb78b04a02e3ef8f32dfca7e18a22c5853a91/NUS-CPU-03.kicad_sch) | 50 terminal assignments plus shield 51 | GPL-3.0 repository |
| `P6` | [OpeN64 revision 03](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/OpeN64/OpeN64.kicad_pcb) | 50 numbered PTH, 50 NPTH, 12 shield slot centres, 8 surface shield lands | CERN-OHL-P-2.0 |
| `CARD` | [SummerCart64](https://github.com/Polprzewodnikowy/SummerCart64/blob/a1e7996d2cbece686820a5c785029c68514f17b0/hw/pcb/sc64v2.kicad_pcb) | 44 assigned contacts and 6 explicitly unconnected | Board marked CERN-OHL-S-2.0 |
| `JUNCTION` | [N64 Cartridge Splitter junction board](https://github.com/Polprzewodnikowy/N64_Cartridge_Splitter/blob/179b50996c16da5dedfb26d1dc8b79a99f527dd3/junction_board/junction_board.kicad_pcb) | 50 J1 contacts including KEY1 and KEY2 | No redistribution grant found |

Keep these reference files and exported netlists local. Only measurement facts, terminal identities and independent synthetic tests are in this repository. The two cards have the same upstream author. Together they corroborate the interface convention and make its role differences testable. They cannot establish production tolerances or every retail variation.

Set each variable to the corresponding source path. Use KiCad 9.0.2 for the schematic and 10.0.9 for the three IPC-D-356A boards. `K9` and `K10` point to the respective `kicad-cli` executables. Run from a writable review directory.

```sh
"$K9" sch export netlist --format pads -o p5.pads "$P5"
"$K10" pcb export ipcd356 -o p6.d356 "$P6"
"$K10" pcb export ipcd356 -o card.d356 "$CARD"
"$K10" pcb export ipcd356 -o junction.d356 "$JUNCTION"
../inspect/n64_inspect pins p5.pads p6.d356 card.d356 junction.d356
```

The reader accepts a maximum of 262143 bytes per export and keeps KiCad’s original axes. IPC quantizes to 2.54 µm ticks. After rounding to whole micrometres a coordinate that started on an integer µm differs by at most 1 µm. This is a file comparison allowance. A board shop must supply process and inspection tolerances separately. Pad mask flags exclude independent mask artwork. IPC gives pad dimensions, centre, angle and tool diameter but cannot establish slot travel or measured continuity.

The [tests](pinout_test.omg) cover swapped roles, reversed faces, missing inner holes at KEY and a same-net duplicate. In the real exports, independently changing 14 to GND, duplicating 14 in place of 13, removing plated hole 7, replacing PIF_CLK with CIC_CLK, reversing face at J1.1 or narrowing J1.17 all fail.

## Check the finished connector

Run `n64_inspect connected`. [Registration](registration.omg) compares every indexed corner of all eight loaded gold stampings in station-local coordinates after mesh compaction. The numerical readback allowance is 0.002 mm. This is independent of contact preload and tooling tolerances.

The previous instance pass reused tessellation storage for each intervening housing wall. Its readback still gave eight connected components seated at zero gap. The second through eighth leaves contained displaced vertices with up to 60.575 mm error. Keep [housing tessellation](../../../consoles/n64/hardware/enclosure/console/edge/assembly.omg) separate from the entire contact pass. [GamePakContactTests](../cartridge_tests.omg) injects a late deformation with intact seating.

## Pin coordinates

Face the label from the controller ports. X increases from the power switch to reset. Front pins 1–25 face +Z. Rear pins 26–50 face −Z. Both rows run from X = −30 to +30 at nominal 2.50 pitch, with pin 26 behind pin 1. All lengths are in mm.

- In the [OpeN64 assembled comparison](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/images/FullyAssembledComparison.jpg), the original NUS-CPU-04 and reproduction 03 have P5 on the silkscreen. Row 1–25 is toward the ports. The [P6 footprint instance](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/OpeN64/OpeN64.kicad_pcb#L12188-L12196) uses the same orientation, with the higher drawing Y at the front. Its library name refers to P5.
- In [SummerCart64 J_N1](https://github.com/Polprzewodnikowy/SummerCart64/blob/a1e7996d2cbece686820a5c785029c68514f17b0/hw/pcb/sc64v2.kicad_pcb#L10431-L10930), B.Cu has pin 1 at local X = +30. Face B.Cu toward the label and reverse drawing X. This gives the orientation above. Lands are 1.50 × 7 with a 1.00 setback. Its declared board thickness is 1.20. Our single-sided fixture uses 1.20 core plus 0.035 above the core.
- The [REF1256 clone](https://github.com/RWeick/REF1256-N64-GameBooster-Clone/blob/0d416621cad918449f4437246cbf2ea3faadbe21/REF1256%20Clone.kicad_pcb#L2779-L3299) presents F.Cu first with pin 1 at −30. Its lands are 1.50 × 9. Its [receiver](https://github.com/RWeick/REF1256-N64-GameBooster-Clone/blob/0d416621cad918449f4437246cbf2ea3faadbe21/REF1256%20Clone.kicad_pcb#L422-L971) uses 1.00 drills and 5.00 row spacing. That receiver cannot substitute for the CPU pattern.
- [REF1329](https://github.com/RWeick/REF1329-N64-Gameshark-Clone/blob/219c9e48f5622069686629ca6d2182a7a7ca6dec/REF1329_Altera.kicad_pcb#L5857-L6420) also uses the 1.50 × 9 bottom pattern. Its top pass-through uses a different 60.90 span. [NUS-MDM-10](https://github.com/RWeick/NUS-MDM-10/blob/0ff66cdf2618b1acbe4eda720a9782b313777587/NUS-MDM-10.kicad_pcb#L3826-L3950) has 1.50 × 6 lands on a 1.60 board. Do not combine variant thicknesses or contact lengths.

### Signal position checks

These are the nets in the [CPU-03 schematic](https://github.com/RWeick/NUS-CPU-03-Nintendo-64-Motherboard/blob/168bb78b04a02e3ef8f32dfca7e18a22c5853a91/NUS-CPU-03.kicad_sch#L55110). Export `kicad-cli sch export netlist --format kicadxml -o cpu.xml NUS-CPU-03.kicad_sch` and read the enclosing net of each P5 node. Shield pin 51 is grounded separately. This evidence does not qualify a revision 04 pinout.

| Front | Signal | Rear | Signal |
| ---: | --- | ---: | --- |
| 1, 2 | GND | 26, 27 | GND |
| 3–5 | AD15, AD14, AD13 | 28–30 | AD0, AD1, AD2 |
| 6 | GND | 31 | GND |
| 7 | AD12 | 32 | AD3 |
| 8 | /Write | 33 | ALE_L |
| 9 | +3.3 V | 34 | +3.3 V |
| 10 | /Read | 35 | ALE_H |
| 11, 12 | AD11, AD10 | 36, 37 | AD4, AD5 |
| 13, 14 | +12 V | 38, 39 | +12 V |
| 15, 16 | AD9, AD8 | 40, 41 | AD6, AD7 |
| 17 | +3.3 V | 42 | +3.3 V |
| 18 | PIF.DIO | 43 | PIF.DCLK |
| 19 | PIF.CLK | 44 | /INT1 |
| 20 | /Cold.Reset | 45 | /NMI |
| 21 | S_DAT | 46 | Video.Sync |
| 22, 23 | GND | 47, 48 | GND |
| 24 | LAUDIO | 49 | RAUDIO |
| 25 | GND | 50 | GND |

OpeN64 names positions [14](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/OpeN64/OpeN64.kicad_pcb#L20335-L20343) and [39](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/OpeN64/OpeN64.kicad_pcb#L20610-L20618) NC but assigns both to +12 V. REF1256 names these UNUSED. SummerCart64 marks them KEY and leaves 13, 14, 38, 39 and the audio pads disconnected. NUS-MDM connects 13 and 38 to 12 V and leaves 14 and 39 disconnected. Treat all four CPU positions as potentially live until continuity measurements establish otherwise. Preserve separate clock positions 19 and 43.

## Fit results on the eight-blade fixture

[`survey.nearest`](survey.omg) projects actual blade axes onto the nearest front lands. At ±0.120 of lateral travel, only blades 3 and 8 retain the full 0.700 width. Blades 2, 4 and 7 can miss their nearest pads entirely. The worst overlap is taken separately for each blade. It assumes a nominal centered card with full-thickness lands.

| Fixture | X | Source net | Projected front pin | Minimum overlap |
| ---: | ---: | --- | --- | ---: |
| 1 | −28 | VDD33 | 2 GND | 0.48 |
| 2 | −24 | GND | 3 AD15 | 0 |
| 3 | −20 | CIC_CLK | 5 AD13 | 0.70 |
| 4 | −16 | CIC_DATA | 7 AD12 | 0 |
| 5 | −12 | RESET_N | 8 /Write | 0.48 |
| 6 | −8 | AD_BUS | 10 /Read | 0.48 |
| 7 | −4 | PI_ALE | 11 AD11 | 0 |
| 8 | 0 | PI_RD_N | 13 +12 V position | 0.70 |

## CPU drill transfer

[Measured stations](donor.omg) come from the [CERN-OHL-P-2.0 OpeN64 project](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/LICENSE). Follow the [KiCad 10.0.9 export](../../../consoles/n64/hardware/board/motherboard_reference.md#reproduce-the-measurements). Select PTH T10 hits by matching [component pins](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/OpeN64/OpeN64.kicad_pcb#L20192-L20741) 1–50. Sort NPTH T1 by bank then X, T2 by X. Keep PTH T7 slot strokes belonging to P6 in file order. Translate the midpoint of the two Ø9.25 mount holes onto board (109, 108) without scaling or rotating. Retain the measured skew.

- Outer Ø1.10 plated rows have 1.575 diameter lands and 8.6592 mean row spacing. The plated centres depart from nominal finger X by up to +0.200 in this frame. Do not use tail positions directly as contact crowns.
- Inside, two rows of 24 unplated Ø1.10 holes have 3.6892 mean spacing. Column 14 is absent in both rows. This agrees with the KEY positions but cannot prove the shape or assignment of the EXT contacts.
- The shield uses 12 grounded 2 × 1 plated slots plus eight grounded SMD lands. Each G85 centreline advances (1.000, 0.018) in the exported coordinates. The survey keeps those oblique strokes. The outer pair of mounts has a 94.06 span versus 72.00 for the vacant trial holes.

Run [`mating`](report.omg) on the authored board from `c082402e`. Retire only J1 surface pads and keep its traces. The first pass checks actual tool overlap. The second adds 0.200 clearance and expands plated round drills to their full lands. Counts are affected stations. The printed feature indices are zero-based in the current board. Some stations strike multiple features.

| Stations | Tool overlaps | Clearance conflicts | Examples |
| --- | ---: | ---: | --- |
| 1–50 outer rows | 5 | 5 | 1–5 cross track 71 on CIC_CLK |
| 51–98 inner rows | 6 | 6 | 51–56 cross track 76 on CIC_DATA |
| 99–100 mounts | 2 | 2 | 99 crosses CIC_CLK, 100 crosses track 107 on MCLK_RCP |
| 101–112 shield slots | 2 | 3 | 102 intersects via land 37 on VDD33, 106 crosses AD_BUS, 104 violates clearance to CIC_CLK |

These are layout conflicts, including any same-net crossings. The screen excludes pours, shield land shapes, component bodies and contour edges. It cannot establish electrical shorts or prove the remaining stations clear for manufacture.

## Conditions for a replacement socket

Keep the CPU-03 transfer and authored CPU-04 layout separate. The current board has 32 available round NPTH records across the entire product. P6 alone needs 50, before the remaining mounts. Plan capacity from the complete product inventory and size-check each runtime board allocation and wasm arena before raising limits. Preserve the 12 oblique plated slots, with tools independent of both shield land axes and signal contacts, through the board, Gerber/Excellon, KiCad and solid exports. Check the 20 shield lands explicitly. A circle at the centre of a slot loses the full 1 mm tool travel.

Before replacing the trial, measure one original slot from both sides in the mounting frame. Determine which terminals continue into EXT, how the shield bears and how the carrier fastens. Preserve the 50 card positions, independent shield contacts and inner hole omissions in separate inventories. Check the loose socket with the [isolated two-sided contact gauge](gauge/README.md). Re-route the affected copper including the unrelated clock and recalculate the plane clearances. Require continuity, isolation, retention and insertion-force measurements before any power test.
