# Unpowered Game Pak contact gauge

[Source checks and slot survey](../README.md) · [Inspector](../../README.md) · [Board model](model.omg) · [Export](delivery.omg) · [Bench sheet](bench.omg) · [IPC readback](readback.omg) · [Tests](test.omg)

**Keep all power disconnected.** This is a passive continuity and fit coupon for a loose socket. Every finger has one isolated path to a probe. There is no shared ground, supply, memory, logic, battery or plated hole. The [eight-blade trial](../../../../consoles/n64/hardware/enclosure/console/edge/README.md) can cross live and ground positions. Never use that circuit as a substitute for the socket.

## Reproduce

Build [n64_inspect](../../README.md) under `build/inspect`. From the Nostalgia root, use an empty output directory. The export overwrites three files with the prefix `unpowered-fingers`. Use KiCad 10.0.9 for the independent IPC export.

```sh
omega build --offline --compare-tests --group FingerGaugeTests::run \
  --psi-work-budget 1000000000 --build-dir build/finger-tests tools/n64_mechanics/build.omg
mkdir -p build/gauge
cd build/gauge
../inspect/n64_inspect fingers
kicad-cli pcb drc --all-track-errors --severity-all --exit-code-violations \
  --format json -o drc.json unpowered-fingers.kicad_pcb
kicad-cli pcb export ipcd356 -o board.d356 unpowered-fingers.kicad_pcb
../inspect/n64_inspect fingers board.d356
kicad-cli pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,Edge.Cuts \
  --output plotted/ unpowered-fingers.kicad_pcb
```

The command without a filename checks the PCB, re-imports its KiCad export and verifies the archived profile, copper, masks and drills before writing. It checks the two-layer Gerber copper and Excellon holes at 25 µm and 10 µm sampling. Both passes must yield 50 isolated islands joining 100 terminals. A filename selects readback only. Use the KiCad IPC file to check all 100 identities, faces, nets, locations and dimensions independently. The reader also requires H1, the unplated orientation hole, with the correct diameter and centre.

KiCad 10.0.9 reports `S3` for all 100 copper-only pad records. The common openings are separate filled rectangles on the mask layers. IPC verifies pin geometry and identity. It cannot establish that the banks are exposed. Check both mask plots against the openings below before probing. Compare the assembled artwork with the actual finished coupon.

The three outputs belong together. The routed eight-channel cartridge datasheet uses 1.20 mm as a bare support dimension. This gauge uses a thinner core for the 1.20 mm finished stack. Keep the ordering notes with the correct board. The ZIP contains bare-board Gerbers and drill classes, the KiCad file permits independent checks and the text file maps all probe pairs. Keep this set separate from the workbench’s interconnected simulation exports. This inspector uses only the [empty board blank](../../../../consoles/n64/hardware/board/layout/cartridge.omg) from the trial. The trial CPU supplies a mechanical collar check only. Neither circuit supplies the gauge netlist or CAM. The exported net names run from P01 to P50. Assignments such as +12 V appear only in the hazard column of the bench sheet.

## Dimensions and orientation

Use millimetres. Hold the tongue down with the Ø3.00 unplated orientation hole at upper left. This is F.Cu, the label face. Front pins 1–25 run left to right. Rear pins 26–50 sit behind 1–25, so pin 26 is at the right when viewed from the rear with the tongue down. Read X on both faces from the handle edge closest to the hole. Read Y from the leading flat. The hole is centred at (8, 48).

| Feature | Nominal dimensions |
| --- | --- |
| Test handle and tongue | 96 × 56 overall. Rails 64.50 wide, tip flat 62.50, two 1 × 1 plan chamfers. Full-width shoulders at Y = 10.50. |
| Contacts per face | 25 at pitch 2.50. Centres X = 18 through 78. Copper width 1.50 with a 1.00 gap. |
| J1 front and J2 rear | 1.50 × 7.00 copper, Y = 1.00–8.00. Rectangular mask opening X = 15.75–80.25, Y = 0–7.06. |
| T1 front and T2 rear | 1.50 × 4.00 probe copper, Y = 38–42. Mask opening X = 17–79, Y = 38.50–41.50. |
| Individual channel | One 0.30 wide track, Y = 7.80–38.20, no feedthrough. Test at Y = 4.03 and 40.00. |

The contact envelope follows [SummerCart64 J_N1](../README.md#pin-coordinates). Its mask polygon runs from local Y = 3.50 to 10.50 and has a 0.12 stroke. At the 10.50 edge this gives a nominal 7.06 wipe window, exposing 6.06 of the 7.00 copper length. The gauge uses rectangular lands in place of the reference 0.05 corner radii. The board contour clips the leading corners of the common opening. The 96 × 56 handle, locator bore, probe bank and routes belong to this fixture. They are not measurements of a retail cartridge body.

Use the ZIP as one complete artwork set. In independent KiCad plots add 56 to Gerber Y to compare with the gauge frame. KiCad also opens an exact Ø3.00 circle at the unplated orientation bore. The Fabrica mask has just the two rectangular openings per side. The extra KiCad circle falls inside material removed at nominal drill size and alignment. Hole size and mask registration errors may leave a visible ring there. Check the board shop’s treatment of unplated holes. Do not mix layers between exports.

## Test limits

The reference two-layer stack uses 1.11 FR-4, two 0.035 copper layers and two 0.010 solder masks for 1.20 overall. At exposed contacts the nominal copper-to-copper exterior thickness is 1.18 before finish. Confirm the **finished** contact gauge with the fabricator and socket supplier. The files do not specify a stock thickness tolerance, bevel cross-section, plating chemistry or wear rating. A plan chamfer does not define the through-thickness lead-in. The reference specifies ENIG and requests a bevel without giving a cutter profile in the board artwork. Obtain a permitted edge finish, buildup and lead-in before insertion. Keep cutter travel and process uncertainty inside the 1.00 setback.

The outer rails of the trial guide at nominal dimensions allow ±0.120 lateral movement. Its new key stops the plain gauge 7.45 short of seating. The following lateral comparisons ignore this key. A centred 0.70-wide strip would retain 0.280 of copper per side at the limit. Placing crowns directly on the measured P6 tail axes would leave only 0.080 at position 20. These are two sensitivity cases, with no tolerance or wear deducted. Do not infer an OEM contact section from drill locations. Measure crown position, play, depth, plating, board registration and etched width. Require positive remaining margin over the full insertion stroke, and measure insertion force separately.

See [the opposed-bank study](../socket/README.md) for a straight-through tail proposal and the calculated consequences of reusing the old rail gap.

Before fitting, confirm all 50 pairs with a continuity meter. Measure isolation between every distinct channel, including front to rear. Then use a loose, isolated socket and record continuity to its tails, inner contacts and shield. A motherboard may tie several channels together. Resolve the KEY1/KEY2 conflict and measure the host separately with power removed. These tests cannot establish timing, logic, contact life, electrical ratings or readiness for a power test.
