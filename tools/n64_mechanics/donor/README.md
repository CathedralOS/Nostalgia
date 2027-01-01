# CPU and RCP unpowered probe cards

[Mechanical inspection](../README.md) · [Package evidence](../../../consoles/n64/hardware/board/motherboard_reference.md#compare-community-package-drawings) · [Dimensions](packages.omg) · [Report](report.omg) · [Board](coupon.omg) · [CAM checks](delivery.omg) · [Tests](coupon_test.omg)

**The RCP proposal fails the default 0.200 mm copper clearance.** These independent test cards compare package fit with two projected contact envelopes. Neither card carries a motherboard circuit. Do not apply power or use a populated board as a continuity reference. No board shop or actual chip has been qualified.

## Generate both cards

Build the [headless inspector](../inspect_build.omg) from the Nostalgia root. Use a fresh directory for the outputs. The two commands with no input file write KiCad boards and CAM ZIPs after all internal checks pass.

```sh
omega build --offline --build-dir build/inspect tools/n64_mechanics/inspect_build.omg
mkdir -p build/probe-cards
cd build/probe-cards
../inspect/n64_inspect probe-cpu
../inspect/n64_inspect probe-rcp
```

Run again with an IPC file for independent readback only. The following example uses KiCad 10.0.9 without a project. Inspect error counts in both DRC reports. Run `ProbeProposalTests::run` through [the mechanics test build](../build.omg) for orientation and clearance controls.

```sh
for kind in cpu rcp
do
    file="unpowered-$kind"
    kicad-cli pcb export ipcd356 -o "$file.d356" "$file.kicad_pcb"
    ../inspect/n64_inspect "probe-$kind" "$file.d356"
    kicad-cli pcb drc --all-track-errors --severity-error -o "$file.drc" "$file.kicad_pcb"
done
```

## Register the board

Each card is 46 × 46 × 1.6 mm. View the copper face with the single Ø1.5 mm unplated bore at (42.5, 3.5) relative to the lower left. Centre the 28 mm square package at (23, 23). Pin 1 is the lowermost contact on the right. Count counterclockwise, proceeding up the right row, left across the top, down the left and right along the bottom.

| Proposed card | Pins per row | Pitch | Inner exposed width × length | Inner radius | Gap along row |
| --- | ---: | ---: | ---: | ---: | ---: |
| CPU | 30 | 0.800 | 0.550 × 1.100 | 15.650 | 0.250 |
| RCP | 40 | 0.650 | 0.500 × 1.812 | 15.294 | 0.150 |

All lengths are mm. Each external probe exposes 0.400 × 1.800 at radius 20.500 on the same pitch. The rectangular mask opening for each bank exposes a row of separate contacts. A 0.600 mm copper extension continues under the mask to a 0.200 mm trace. Thus the IPC record for an RCP contact shows 2.412 mm total copper length even though only 1.812 mm is exposed. The IPC mask flags omit the independent opening artwork. Review the actual mask plots.

1. Measure the produced card and the pin-1 bore. Verify the exposure, lead pitch and clearances. Check bare-board continuity from each inner contact B1–B4 to its matching outer probe T1–T4, using the same pin number. Verify isolation from every other channel. P001 through P120 or P160 are individual test channels, including all locations where a populated board might have shared rails.
2. If appropriate, use an unpowered sample and optical registration to compare both ends of each lead at one rigid pose. Record lateral spread and Z offsets. The projected area on the CPU drawing includes a sloped foot. Plan containment does not establish bearing, wetting or coplanarity.
3. Keep `n64_inspect packages p6.d356` as the separate measurement against the reproduction. It continues to fail for both proposed envelopes.

## Understand the checks

Both the authored and re-imported card intersect actual copper with the openings before checking for the 0.100 mm allowance on all contact edges at the package datum. The declared 0.150 mm minimum copper clearance and 0.200 mm minimum track width are read back as explicit Fabrica properties. These properties do not set KiCad project rules. The regenerated KiCad artwork must match the archive. Sampled Gerber connectivity at 25 and 10 µm gives 120 islands with 240 endpoints for the CPU and 160 with 320 endpoints for the RCP. All 560 IPC points and both key bores matched. Changing the last probe's net or face, shifting pin 160 by three IPC ticks, dropping the bore or using the wrong card all fail readback.

The default KiCad 10.0.9 error-only DRC found zero CPU violations, 156 RCP clearance violations and no opens. The 156 are the 39 adjacent pairs on each of four rows. A separate project tested the proposed process, with both board minimum and Default net-class clearance at 0.150 mm and track width at 0.200 mm. It found zero errors and no opens for both cards. Widening an RCP contact by 0.002 mm makes a 0.149 mm gap and fails even that check. No project settings accompany the exports. Require the actual board supplier's limits, including mask alignment and copper etch tolerances, before fabrication.
