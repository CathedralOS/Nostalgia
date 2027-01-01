# NUS-01 Game Pak

Build a mechanical prototype of the two case halves around the [96 × 56 × 1.2 mm board](../../../consoles/n64/hardware/board/layout/cartridge.omg). All dimensions use millimetres. Keep the edge connector at Y = 30.50 and the split plane at Z = −35.50 in the console assembly. Positive Z faces the label.

| Task | Start here |
|---|---|
| Change the capsule, roof, grooves or label pockets | [Body and tools](body.omg) |
| Check insertion through the roof and guide | [Chute and withdrawal](chute.omg), [guide and hinge travel](../console/cartridge_guide.omg) |
| Inspect the CPU J1 spring, toe and insertion sweep | [Terminal checks](terminals.omg), [mating dimensions and evidence](../../../consoles/n64/hardware/enclosure/console/edge/README.md) |
| Move the screw seats or change the probes | [Assembly and release checks](assembly.omg) |
| Change the mounting pattern | [Board drills](../../../consoles/n64/hardware/board/layout/cartridge.omg), [shared datums](../../../consoles/n64/hardware/enclosure/console/nus001_datums.omg) |
| Change the RF sheets, fasteners or spacers | [Sheet punches](../../../consoles/n64/hardware/enclosure/peripherals/nus01_shield.omg), [turned parts](../../../consoles/n64/hardware/enclosure/peripherals/nus01_fasteners.omg) |
| Review the stack or disassembly | [Scene assembly](../../../consoles/n64/hardware/enclosure/peripherals/n64_cartridge_mesh.omg), [travel tests](../../n64_mechanics/cartridge_tests.omg), [guide and doors](../../../consoles/n64/hardware/enclosure/console/README.md#game-pak-assumptions) |

Run the [pinned compiler build](../README.md#regenerate-and-inspect) from Nostalgia. Use `build/n64-compiler/n64_cad_compile cartridge` for this pair. The `all` target includes it. Inspect `build/n64_cart_front` and `build/n64_cart_rear` as STL or faceted STEP. Promote both generated `_asset.omg` files together to [assets/cartridge](../../../consoles/n64/hardware/enclosure/assets/cartridge/). Both halves must pass connected shell and non-neighbor separation checks. Independent sections measure the crest and rolled lip, parting edge, blind pilot, through bore, head seat, recesses and grooves on the finished solids.

The `cartridge` target also checks the two boards, lateral registration throughout the inserted band of the 64.50 mm tongue and fastener clearance over the parallel stroke. It exports one unloaded console J1 contact at X = −28.00 in `build/n64_j1_contact.stl` and `.step`. Review the 51,712-position CPU_J1 tolerance sweep, seven nominal travel reports, heel and tip positions and [stock tolerances](../../../consoles/n64/hardware/enclosure/console/edge/README.md). The free solid is a forming target. The loaded preview uses the same strip at seated deflection. Compile the `console` target for the mating guide.

## Evidence and departures

The [installed-cartridge photo by Céréales Killer](https://commons.wikimedia.org/wiki/File:Nintendo_64_with_Mario_Kart_64_cartridge_20040725.jpg) shows the crown, paired flutes, rounded ends and exposed height. The [SummerCart64 enclosure](https://github.com/Polprzewodnikowy/SummerCart64/tree/a1e7996d2cbece686820a5c785029c68514f17b0/hw/shell) is an independent hardware design. Cross-sections of its published front shell show an overall width of 116, height of 75.99, half-depth of 9.00, label bed inset of 0.20, grooves near X = ±34, a crest drop of 5.66 at X = 42 and an approximately 0.80 radius edge return. These are comparisons with that revision. No source mesh or artwork is embedded. Factory dimensions remain unverified.

Our 114 × 76 × 17.20 body leaves 0.35 lateral and 0.50 front and rear clearance in the lower guide, before tolerances. The 159 radius crown blends into the two faces with a 0.80 radius return. Each half has a 0.18 edge break on the crown. The front bed is 57.40 wide with rounded shoulders. The rear bed is 62 × 31. Both are 0.30 deep and left empty. The five-degree draw and three-chord 0.24 floor radius are proposed tooling choices. Six finished sections per half check the transition to the flat bed. The 0.015 allowance is a geometry regression tolerance. Confirm the draw and the transfer fit on physical coupons. Nominal wall thickness is 2.00 away from pockets, grooves, edge breaks and fasteners.

### Register the mouth to the board

Use the published [back shell](https://github.com/Polprzewodnikowy/SummerCart64/blob/a1e7996d2cbece686820a5c785029c68514f17b0/hw/shell/sc64_shell_back.stl) and [matching board](https://github.com/Polprzewodnikowy/SummerCart64/blob/a1e7996d2cbece686820a5c785029c68514f17b0/hw/pcb/sc64v2.kicad_pcb#L10063-L10241). In a mouth-to-crown section of that shell, the lower rim lies at −12.00 and the Ø2.50 bores at X = ±47.50 are centered at −3.25. On the donor board these mounting axes lie at drawing Y = 128.25 and the finger edge at 125 + 10.50. The 8.75 shell distance minus the 7.25 board distance gives **1.50 of recession**. This registers the pair using physical holes. It provides no OEM tolerance.

The earlier board protruded 7.70 below our shell. The recessed edge now seats at 30.50, the lip at 29.00 and crest at 105.00. The trial board's own Ø3.00 drills remain at X = ±42. Set them at board Y = 40.80 so the installed bosses, spacers and RF holes coincide at world Y = 71.30. The [raised J1](../../../consoles/n64/hardware/enclosure/console/edge/README.md#routed-mating-edge) supports the tongue inside the shell.

### Check the exposed height

Compare [Evan-Amos’s installed cartridge](../console/controls/README.md) with [`n64_inspect four-loaded`](../../n64_mechanics/README.md). The seven landmarks use the two cartridge ends at deck level but exclude its crest. The 1600 × 859 fit has 9.37 px RMS error. Across 25 columns from X = 1070 through 1310 at 10 px intervals, the median top edge is about 20 px higher in the model. Its lower silhouette is about 12 px higher. The apparent height is therefore about 8 px greater. The comparison uses the first and last samples in rows 0–284 with alpha above 180 and red in 91–224. Grooves and bright reflections can corrupt individual columns. This is an unresolved visual difference. Use measured seating heights before changing the physical stack.

## Seated and split views

The two shells use a shared local coordinate system. Each FCAD contains paired visibility with and without the opposite half, estimated from 32 hemispherical samples per corner up to 9 mm away. [Pose setup](../../../consoles/n64/hardware/enclosure/peripherals/n64_cartridge_mesh.omg) switches channels when the fasteners release and the halves separate. The calculation omits the board and guide. Use the [independent tracer](../../n64_mechanics/README.md) for the assembled view. Check groove and bed dimensions on the STEP or STL, which are independent of the visibility calculation.

## Fit trial

1. Put a 0.40 sheet against the two front bosses. Punch 3.40 square holes at the board drill centres, X = ±42, Y = 71.30.
2. Use 1.20 nominal support stock. Verify the bare core and finished stack separately against the [contact screen](../../../consoles/n64/hardware/enclosure/console/edge/README.md#incoming-dimensions-and-residual-risks). Sandwich the board between insulating spacers with 5.80 outside diameter and 2.30 inside diameter. The label side takes two 4.60 spacers. The rear takes two 2.80 spacers. Add the second punched sheet and close the screw half.
3. Fit two M2 × 14 fastener envelopes from the rear. The nominal head is 4.00 × 1.90 with a 1.50 hex drive. Head seats are 4.50 across and 2.25 deep. Check 2.05 nominal engagement and 0.20 remaining depth in the blind 1.70 pilots. Only the thread root is modeled inside the pilot.
4. Confirm insertion and dust door travel with the unpowered board gauge. The workbench moves the entire cartridge vertically before separating the members along their screw axes. Screw envelopes travel with the rear cover and insulating spacers with the board.

Review driver access, thread form, insert or tapping process, clamping load, creep, RF bonding, clearances under tolerance and retention at the mouth before manufacture. Spacers, screws and punched sheets are assembly geometry and are outside the two printed case exports. The electrical example has eight representative contact axes. Verify the pinout and connector independently before wiring or applying power.
