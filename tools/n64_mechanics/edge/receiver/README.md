# Loose P6 socket mounting coupon

**Keep all power disconnected.** This separate, unrouted board tests a loose socket against the [measured drill transfer](../README.md#cpu-drill-transfer). It has no connection to the CPU, the eight-contact design or the emulator. Its outline, stock and copper are bench design choices. There is no fit or electrical release.

## Generate and inspect

From the Nostalgia root with the [inspection toolchain](../../README.md) active, use an empty output directory.

```sh
ulimit -s 524288
omega build --offline --build-dir build/receiver tools/n64_mechanics/inspect_build.omg
mkdir -p build/receiver/board
(cd build/receiver/board && ../n64_inspect receiver)
omega build --offline --tests --group ReceiverTests::run tools/n64_mechanics/build.omg
```

[`receiver`](delivery.omg) writes only `unpowered-receiver.zip`. Its nine files are the two copper, mask and silk layers, outline and separate plated and nonplated Excellon files. [The constructor](model.omg) checks every station against the original coordinates, runs board rules and checks isolation. The archive must match the plots and split drill sets. Independent copper readback at 25 and 10 µm requires 70 islands and 132 layer contacts. [Tests](test.omg) reject truncation, displaced holes, merged nets and flattening a slot by just 18 µm. The current KiCad subset cannot represent these oblique cuts independently of rectangular copper, so no KiCad board is produced.

## Registration and station inventory

The [CERN-OHL-P-2.0 OpeN64 revision 03 facts](../donor.omg) use X right and Y up. Apply (−82.850, +59.065) mm once to the original metric Excellon coordinates. This puts the Ø9.25 mount pair at (7.970, 12.965) and (102.030, 13.035) on a 110 × 26 mm two-layer coupon. Preserve the 0.070 mm skew. Use nominal 1.60 mm stock for this trial.

| Coupon station | Feature | Centre or stroke |
| --- | --- | --- |
| P01–P50 | 50 plated Ø1.10 | Donor pin order and position |
| P51–P62 | 12 plated slots, Ø1.00 tool | G85 travel (+1.000, +0.018) in donor file order |
| P63–P70 | Eight top shield lands | Donor surface pad order |
| Inner rows | 48 unplated Ø1.10 | Two rows of 24, column 14 absent |
| Mounts | Two unplated Ø9.25 | 94.060 mm X span |

P51–P70 are test identifiers for the donor's common shield features. Every terminal has its own isolated net on the bare coupon. A fitted shield can join these features. Before placing the socket, check isolation between every pair and continuity from top to bottom of each barrel.

For an external check, [export the original drills with KiCad](../../../../consoles/n64/hardware/board/motherboard_reference.md#reproduce-the-measurements). On this revision select X 90 to 185 mm and Y −55 to −37 mm. Use PTH T10 round hits, PTH T7 G85 slots and NPTH T1 and T2. Compare the translated centres, endpoints and diameters within each plating class as unordered sets. All 62 plated and 50 unplated operations matched at 1 µm resolution. The native drilled substrate also triangulated with all 112 cuts, 14,040 vertices and 32,484 indices.

## Differences and limits

- Round plated lands are Ø1.576 mm. The whole-micrometre radial annulus rounds 237.5 µm up to 238 µm.
- Shield slot lands replace 1° rotated 2.50 × 1.50 mm ovals with enclosing 2.500 × 1.520 mm rectangles. The minimum nominal metal beyond the tool is 0.250 mm. The eight surface pads replace 1° rotated 2.80 × 1.35 mm rectangles with enclosing 2.824 × 1.400 mm rectangles. The extra corner copper and corresponding mask openings require separate shield-fit checks.
- Request finished dimensions, registration, plating allowance, G85 tool support, mask expansion and final thickness tolerances from the fabricator. Confirm the socket and tail envelopes, insulation, retained stock, clearances and the actual finish before fitting. Do not force insertion. A matching drill transfer cannot establish shield bearing, socket engagement or the identity of the inner EXT contacts.
- Keep the [finger gauge](../gauge/README.md) and [spring proposal](../socket/README.md) separate. The known [authored CPU conflicts](../README.md#cpu-drill-transfer) remain open.
