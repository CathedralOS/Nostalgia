# Cartridge height above the receiving PCB

[Game Pak](README.md) · [Photographic comparison](README.md#separate-exposed-height-from-insertion-depth) · [Mating geometry](../../../consoles/n64/hardware/enclosure/console/edge/README.md)

In a second independent assembly, the shell lip is **8.50 mm above the board** and the crest is **84.50 mm above it**. Both are 3.70 mm lower than in the [original trial](https://github.com/CathedralOS/Nostalgia/blob/9447327278c8ec05e74c7a5709dffb86b78a8f32/consoles/n64/hardware/enclosure/console/nus001_datums.omg#L144-L179). The case is 76 mm high in both designs. The [two photographs](README.md#separate-exposed-height-from-insertion-depth) suggest about 4–6 mm too much exposed height. This makes seating depth worth testing. The portable uses a relocated socket with simplified mating geometry. Its assembled pose cannot establish the insertion stop or OEM tolerances.

## Repeat the registration

1. Obtain [printsmith/N64Portable, assembly v109](https://github.com/printsmith/N64Portable/blob/a712f5cfb78b89eaefcbff53517770d91cb6deae/cad/step/N64P_Assembly_v109.step) at commit `a712f5cfb78b89eaefcbff53517770d91cb6deae`. The AP214 file has 31,210,544 bytes and SHA-256 `db8d4fceae858322fc4796c699d5f16926e9825622cdf81b0f5cbc16d5e42ae1`. The [builder](https://github.com/printsmith/N64Portable/blob/a712f5cfb78b89eaefcbff53517770d91cb6deae/README.md#L63-L74) describes a trimmed motherboard and cartridge relocation.
2. Import the STEP assembly with global placements intact. In `Cartridge+Slot v28` select occurrences #2568 `Cartridge v6`, #2569 `Cartridge Slot v3` and #2570 `Cart Relocator v32`. In the last one take the 68 × 19.20 × 1.60 PCB solid. The separately named `N64_CART_SLOT` on the bent motherboard is at the other end of the relocation.
3. Use millimetres in the imported frame. X runs along the opening. The cartridge withdraws along +Y. The centre plane of the tongue is Z = −53.50. Set height above the bare receiving PCB to `h = Y + 21.00`. The laminate extends from Y = −22.60 to −21.00. The slot base has a planar face at −21.00 with 715.076 mm² of common area on that board. The minimum distance between cartridge and PCB solids is 8.500 mm.
4. Measure trimmed faces or use tight B-rep extrema. In FreeCAD 1.0 with OCCT 7.8, `optimalBoundingBox(False)` gives the crest at Y = 63.50. The loose box extends to 76.66. Cross-check the crest with the cylindrical face of radius 159.730 centred at Y = −96.230. Confirm each solid separately and measure the intersections below.

| Feature | Portable Y (mm) | Height h (mm) | Section |
| --- | ---: | ---: | --- |
| Slot end tabs | −17.25 | 3.75 | Bores Ø3.40, bosses Ø5.90 |
| Base shoulder | −16.50 | 4.50 | Central block 69.30 × 20.50 |
| Cartridge lip and flush tongue | −12.50 | 8.50 | Mouth 72 × 12 centred on X = 0 |
| Top of receiver | −1.70 | 19.30 | Flat 69.30 × 9.80 |
| Central crest | 63.50 | 84.50 | Shell 116.50 × 18.65 across X and Z |

The independent [SummerCart64 shell](README.md#evidence-and-departures) is 116 × 18 with a 75.99 height. Its [matching PCB](README.md#register-the-mouth-to-the-board) is recessed 1.50 inside the lip. The portable uses a 1.60 thick, 64.50 wide flush tongue merged into its shell. Do not transfer that thickness or assume the leading edges agree.

## Check the carrier against OpeN64

Use the two [Ø9.25 mounting openings](https://github.com/cy-888/OpeN64/blob/4c40512f563ce95b60cce6f2ad0be6859ca31008/OpeN64/OpeN64.kicad_pcb#L19638-L19987) in the P5 footprint placed as P6. Their board centres are (90.820, 46.100) and (184.880, 46.030). Translate their midpoint (137.850, 46.065) to the midpoint of the portable bosses at (X, Z) = (0, −53.50). Keep the drawing axes without rescaling. The 94.06 X span differs from 93.90 in the STEP. Each centre is 0.087 mm from the corresponding cylinder axis at X = ±46.95. The radial allowance is 1.675 mm before that offset, so this is a compatible envelope with substantial play.

The relocation PCB has 50 Ø0.75 drill cylinders, 25 per row, on 2.53 pitch. Their rows at Z = −55.50 and −51.53 are 3.97 apart. [OpeN64](../../n64_mechanics/edge/README.md#cpu-drill-transfer) has 48 inner unplated holes on two rows 3.6892 apart and 50 outer plated holes on rows 8.6592 apart. The trial uses eight surface contacts. Keep these three interfaces separate.

## What the pose leaves unresolved

The portable receiver has a **solid** upper block. Its intersection with the cartridge is exactly the inserted tongue envelope, 64.50 × 1.60 × 10.80 = 1,114.56 mm³. Removing the 20 mm long rectangular tongue from a copy of the cartridge leaves 1.10 mm minimum separation to the receiver. The continuous lower pin envelope also intersects the relocator PCB by 370.935 mm³. There is no slot cut, individual spring, wiping surface or seated stop to recover here.

For the original eight-contact trial the PCB top was at Y = 16.80, the case lip at 29.00 and the crest at 105.00. A lip 8.50 above that PCB would put the lip at 25.30, the recessed leading edge at 26.80 and the crest at 101.30. Combining this pose with a receiver top 19.30 above the PCB gives **9.30 insertion**. Only 0.20 of straight rail remains before the 9.50 return. The [trial key](../../../consoles/n64/hardware/enclosure/console/edge/fit.omg) first encounters the routed profile at 8.851, already 0.449 short before depth and skew variation.

Retaining the original 7.45 insertion instead places the outer collar at h = 17.45 for this candidate. Rebuild the guide and the terminal bend down to the actual copper face. Recheck posts, folded dust doors, the swept lip, spring travel, contact wipe and rejection of a plain card. The portable slot subassembly has no dust doors. Confirm all heights and the actual point of arrest on a single unmodified assembly before using them as manufacturing dimensions.
