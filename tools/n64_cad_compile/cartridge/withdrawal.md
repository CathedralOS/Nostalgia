# Game Pak seating study

[Case and label design](README.md) · [Assembly checks](assembly.omg) · [Moving contact checks](laminate.omg)

This study lowered the shell and trial card together by 3.70 mm. The measurements below use the console assembly frame in millimetres, with +Y upward and +Z towards the label. Keep the cartridge centred on X = 0 and Z = −35.50. At rest the mouth is at Y = 25.30, the card edge at 26.80 and the crest at 101.30. The vertical location is a design trial. The [donor drills](README.md) constrain the recession of the card inside the shell. They cannot locate the entire assembly relative to the console board.

## Which checks run during generation

The [cartridge compiler](assembly.omg) inspects the generated solids and verifies wall sections, label lands, the recessed seat, bores and pilot floors. The previous land check used the tip height for [a 51.70 hinge](https://github.com/CathedralOS/Nostalgia/blob/f6c22f89/consoles/n64/hardware/enclosure/console/nus001_datums.omg). Keep that flat section for comparison. For the actual 47.20 hinge, [laminate.bearing](laminate.omg) also checks the outer surface and 2.00 wall at X = ±40 on both halves at each end of the [label clearance interval](README.md#fit-the-cartridge-labels). The two endpoints are full insertion and the lift at which the die clears the complete swept hub by 0.25. The initial study used −0.18, zero and +0.18 lateral play towards the hub. The current check extends to ±0.245.

The R46 study below records **one-off measurements** on the exported parts. Use [the regeneration commands](../README.md#regenerate-and-inspect) for the `console` and `cartridge` targets. Check the binary STL hashes before comparing triangle numbers. Indices start at zero.

## Did moving the case change its shape?

Compare [the previous case at 30.50 seat](https://github.com/CathedralOS/Nostalgia/tree/dc62bf9a/tools/n64_cad_compile/cartridge) with the 26.80 seat. At the old seat the revised compiler produced byte-identical STL, STEP and runtime modules for both halves. At the new seat some triangles changed. Subtract 3.70 from each previous Y, without fitting a new frame. For every triangle take each corner, each edge midpoint and the centroid. Measure to the nearest triangle of the other export with [Fabrica proximity.closest](https://github.com/CathedralOS/Fabrica/blob/978c9ce/source/geometry/solid_kernel/relations/proximity.omg). Repeat in reverse.

| STL | New SHA-256 prefix | Faces before / after | Samples both ways | Largest sampled distance |
|---|---|---|---:|---:|
| `n64_cart_front.stl` | `7c589773e3207393` | 2254 / 2248 | 31,514 | 0.000038 |
| `n64_cart_rear.stl` | `900cac265b6ffbe0` | 2444 / 2436 | 34,160 | 0.000005 |

These are numerical comparisons of sampled meshes. An unsampled surface defect could remain. The numbers give no estimate of real tooling accuracy.

The four [artwork and die](../../../consoles/n64/hardware/manufacturing/trial_print.omg) SVGs matched byte for byte. Compare runtime vertices in emission order within each component after converting centimetres to millimetres and removing the 3.70 shift. The front and back films had 1,039 and 2,420 vertices. The RF sheets had 400, screws and spacers 1,552, and the board with its parts and tracks 904. Each retained the same packed colour and metadata. The largest residual was below 0.000009 mm.

At each screw axis X = ±42, Y = 67.60 the front STL ranged from Z = −27.65 to −26.90, with no hit through the rear. At Y = 69.10 the front ranged from −29.90 to −26.90 and the rear from −41.85 to −39.30. The [RF sheets](../../../consoles/n64/hardware/enclosure/peripherals/nus01_shield.omg) started at Y = 36.80. Across the 24 moving tip sections at X = ±40 the front retained Z = −28.90 to −26.90 and the rear −44.10 to −42.10. The seated tip hit Y = 37.971–38.004. At label handoff the corresponding rows on the seated export were Y = 30.571–30.604 front and 32.571–32.604 rear.

## Can the shell withdraw straight up?

The [loaded assembly](../../../consoles/n64/hardware/enclosure/peripherals/n64_cartridge_mesh.omg) emitted 10,331 vertices. All fit in the convex capsule of radius 8.60 around the X segment from −48.40 to +48.40 at Z = −35.50, Y from 25.30 through 101.30, within 0.00002 mm of numerical slack. Extending that volume upward covers every intermediate lift.

The guide collar enters the open bottom of the shell. Bound the free space inside the case by |X| ≤ 37, |Z + 35.50| ≤ 6.59, Y ≤ 36.79. Every triangle of each newly exported shell lies wholly outside at least one of these five planes. The [films](../../../consoles/n64/hardware/enclosure/peripherals/nus01_film.omg), RF sheets, screws and spacers are above this space. The PCB enters the collar by design. The following guide bound covers **the case, films, RF sheets, screws and spacers**. Check the PCB, keys, electrical contacts and moving dust leaves separately.

For every stationary triangle compute the largest of three lower bounds on the gap during upward withdrawal.

1. Subtract its highest Y from 25.30.
2. In XZ measure the [segment to projected triangle gap](https://github.com/CathedralOS/Fabrica/blob/978c9ce/source/geometry/solid_kernel/relations/separation.omg) from the capsule centreline, then subtract 8.60.
3. For the guide only, find the minimum signed distance of the triangle to the five inner planes, positive inside the opening.

Repeat with 0.21634 subtracted from the transverse bounds, including the four vertical inner planes. This covers simultaneous translations of ±0.12 in X and ±0.18 in Z, with no rotation. Deduct 0.00002 from each final bound and retain the smallest value over all triangles. The table rounds the results to 0.001.

| Stationary STL | SHA-256 prefix | Faces | Centred | With translation | Limiting face, centred / translated |
|---|---|---:|---:|---:|---|
| `n64_guide.stl` | `e5658c24bf2f93a0` | 1104 | 0.250 | 0.134 | 276 / 302 |
| `n64_cad_top.stl` | `04b0426ef61ed670` | 41038 | 0.437 | 0.221 | 31999 / 31999 |
| `n64_cad_bot.stl` | `a86c6050031b0416` | 20226 | 10.100 | 10.100 | 17331 / 17331 |
| `n64_spreader.stl` | `7566d7c171a496e2` | 336 | 3.900 | 3.684 | 125 / 125 |
| `n64_clamp_post.stl` | `3bf3c3a1d047ba4d` | 128 per post | 5.500 | 5.284 | 86 / 86 |

Translate the first post in XZ by (0, 0), (40, 0), (40, 32), (86, 0) and (128, 36) to test the five [clamp positions](../../../consoles/n64/hardware/enclosure/console/nus001_datums.omg). The second and fourth positions limit post clearance. These are rigid translation bounds. A tilted cartridge, warped shell, assembly preload or other tolerance stack can consume the remaining clearance. Verify those physically before release.

## Replay with the wider bearings

Repeat the same comparison with the [revised guide and leaf](../../../consoles/n64/hardware/enclosure/console/README.md#bearing-clearances-at-assembly-limits).
Replace the guide STL with the 1,104 triangle version whose hash begins
`bc9c1c0bf17e43a2`. The R47 leaf STL begins
`11ebe742edd10395`. The [section-driven leaf](../../../consoles/n64/hardware/enclosure/console/README.md#from-a-section-to-a-moving-part) begins `53d3a929cb18ba29`. Both use 136 triangles and the same planar tip. At both X stations the walls stay 2.00 thick at
Y 37.928–37.977 in the seated sweep, 30.528–30.577 at the front label
handoff and 32.528–32.577 at the rear. These use the nominal pivot
height with ±0.245 lateral movement applied to the profile.

For a conservative separate withdrawal trial, apply 0.27281 in the
transverse bounds, covering ±0.12 in X and ±0.245 in Z together.
Actual card movement relative to the guide has the smaller running
limit. Keep the same posts and shell exports. The guide, roof, base,
spreader and nearest clamp give 0.077, 0.164, 10.100, 3.627 and
5.227 respectively. The limiting guide face is still 302.
This is a rigid straight lift. It excludes guide retention, friction,
cable loads, dimensional process errors and a tilted cartridge.
