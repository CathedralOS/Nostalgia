# Unpowered J6 continuity fixture

[Inspector](../README.md) · [Controller board](../../../consoles/n64/hardware/board/controller_reference.md) · [Rear switch](../rear/README.md)

Use the six test lands to check the controller wiring while the lower shell is off. The fixture has no encoder. **Keep the assembly unpowered.** A fitted stick still needs a centring spring, two mechanical pickups, optical wheels, sensors, pull-ups and qualified wiring. Treat the moving stem as a clearance sample. See the [original mechanism](https://github.com/herzogf/rebuild64/tree/d3123faf2ba2efdc8c30bd65bf25641dac5af8f7) and a [replacement module analysis](https://github.com/heyitsjames/1up-stick-analysis/tree/e1daad380d155226135c61072ffa6a4b1cac42af).

The lap and probe copper stop 0.55 mm from the routed edges. The [coupon exporter](../coupon.omg) checks for a 0.50 mm minimum on the layout and its KiCad readback. The previous 0.30 mm and 0.40 mm margins passed KiCad's contact-pad checks. Check the contact copper independently, including the covered trace and the mask window.

## Reproduce the trial

Build [n64_inspect](../README.md) from the Nostalgia root. Use a clean directory for each board.

```sh
mkdir -p build/j6
cd build/j6
../inspect/n64_inspect j6
kicad-cli pcb drc --all-track-errors --severity-all --format json -o drc.json unpowered-j6.kicad_pcb
kicad-cli pcb export ipcd356 -o terminals.d356 unpowered-j6.kicad_pcb
kicad-cli pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,Edge.Cuts --output plotted/ unpowered-j6.kicad_pcb
```

The [shared exporter](../rear/delivery.omg) reopens the KiCad file and compares its artwork to the [Fabrica board](../../../consoles/n64/hardware/board/layout/controller/stick_card.omg). Expect six islands and twelve terminals in `unpowered-j6.zip` at both 25 and 10 µm sampling. Compare KiCad plots after adding 5 mm to Gerber Y. Both drill files are empty. Check twelve F.Mask windows and no paste. IPC reports S3 for contacts whose openings are separate graphics. KiCad 9.0.2 and 10.0.9 each reported zero violations and zero unconnected items. These checks cover the coupon. [Donor conflicts](../../../consoles/n64/hardware/board/reference/electrical.md) remain.

## Distinguish measurements from proposals

The [CFS8120-200010-00 board](https://github.com/RWeick/N64-Controller-CFS8120-200010-00/blob/cb21baaaad183410c0439e65bd702f83788aa32f/N64_Controller.kicad_pcb#L2006-L2035) has six Ø1.00 mm plated holes at 2.00 mm pitch. Check the [U1 assignments](https://github.com/RWeick/N64-Controller-CFS8120-200010-00/blob/cb21baaaad183410c0439e65bd702f83788aa32f/N64_Controller.kicad_pcb#L2460-L2486). The [photographed assembly](https://github.com/SaifSabban/N64-WirelessControllerMod/blob/a16913c54285d93179c4f2024222964697c1a0a0/Extra/Images/10.jpg) carries a blue underside connector. Its body and latch still need measurement.

The [section check](mount.omg) found 5.239 mm from PCB underside to shell below the middle of the row on this housing. For scale, KiCad's six-way PH [horizontal](https://github.com/KiCad/kicad-packages3D/blob/b8b3cfdfad88ba66f21002b3de51dc6f7d55ba5a/Connector_JST.3dshapes/JST_PH_S6B-PH-K_1x06_P2.00mm_Horizontal.step) and [vertical](https://github.com/KiCad/kicad-packages3D/blob/b8b3cfdfad88ba66f21002b3de51dc6f7d55ba5a/Connector_JST.3dshapes/JST_PH_B6B-PH-K_1x06_P2.00mm_Vertical.step) envelopes rise 4.85 and 6.00 mm respectively. Pitch alone cannot identify the connector or prove a fit. Leave the header unpopulated. Its rectangular reservation stays on the PCB. Feed wires from the component side, soldering underneath. Wire colours, bracket, board, probe dimensions and routes below are trial choices.

| J6 | Channel | U1 | Wire | Test land | Cut length mm |
| --- | --- | --- | --- | --- | ---: |
| 1 | XA | 6 | W1 white | T1 | 43.199–43.232 |
| 2 | VCC | 10 | W2 red | T2 | 40.371–40.400 |
| 3 | GND | 18 | W3 black | T3 | 37.637–37.662 |
| 4 | XB | 7 | W4 yellow | T4 | 35.029–35.051 |
| 5 | YA | 9 | W5 green | T5 | 32.596–32.617 |
| 6 | YB | 8 | W6 blue | T6 | 30.420–30.440 |

## Assemble and inspect

1. Check W1 to T1 through W6 to T6 on the bare coupon. Verify isolation of each circuit. The 10.40 × 5.00 × 1.60 mm stock uses a single copper face. Hold the finished exposed copper 0.035 mm proud. Refer to `j6-probes.png` from −X. Board +X follows +Z, board +Y follows +Y. W1 is on the right. The lower corner of the laminate on the copper side is (−8.90, 19.85, −16.45) mm.
2. Locate the board against the [keeper slide](../../n64_cad_compile/controller/controls/rear/cradle.omg). Use a 4.40 × 3.40 × 0.10 mm bond layer centred at (−7.25, 22.20, −11.50). Check the slide at Z = −12.049 in `j6-seat.png`. Keep the test lands, adjacent Z board and slide clear of adhesive.
3. Form the [six paths](../../../consoles/n64/hardware/enclosure/controller/j6/harness.omg) from `unpowered-j6-wires.txt`. Each cubic uses the four printed control points including its endpoints. The bounds include integration error only. Adjust cut stock to actual forming, strip 2.60 at W and 2.765 at J6, and check centreline placement within 0.15 mm. Select flexible insulated wire by measured OD ≤0.55 mm, tinned-end Ø0.25 mm and static centreline bend rating ≤3.00 mm.
4. Keep the J6 end 0.60 below the board. Check `j6-tail.png` at X = −36.013. Verify barrel wetting and no bridges. Fixture the two boards in their installed pose. Solder the six laps to their exposed 1.10 × 1.85 mm lands. The nominal overlap is 1.485. Require at least 1.20 on metal and confine each fillet within 0.50 of its wire axis. See `j6-lap.png` at Z = −7.249 and check the wire order in `j6-wiring.png`.
5. Probe T1 through T6 from −X before closing. Each 1.10 × 0.90 mm test area has 4 mm of normal approach reserved for a Ø0.50 tip. Check continuity at each J6 bore and assigned U1 lead. An installed IC can introduce parallel paths. Check insulation, adhesive, solder strain relief and contact stability through full stick and Z travel. Desolder the six W ends and the [two Z laps](../rear/README.md) before separating the keeper from the main board. The leads follow the PCB in exploded views.

## Read the fit measurements

[The scan](scan.omg) checks every J6 wire against the two Z leads, the other five J6 leads and assembled triangles. The [sweep](../rear/scan.omg) charges the departure of each Bézier segment from its chord. It uses 16 subdivisions per span for J6, 32 for Z and 64 per span for self-clearance. The spindle check bounds every moving triangle through 0.512 radians in any azimuth. The paddle moves 0.75 mm. Verify all nine bond witnesses and zero obstruction counts. The [tests](test.omg) reject shifted holes, channel swaps, altered windows and truncated forming sheets. Run `--group StickBoardTests::run` on the [mechanics plan](../build.omg).

| J6 minimum in mm | Sample | Required |
| --- | ---: | ---: |
| Bend radius | 3.210 | 3.00 |
| Jacket to assembly | 0.308 | 0.28 |
| Through end to bore | 0.362 | 0.28 |
| Between jackets | 0.581 | 0.56 |

The allowance includes 0.15 placement and 0.13 possible seat lift per lead. The first routing trial put W1 into the keeper. The second cleared the keeper but left only 0.181 mm at the inclined shell boss. Check actual assembly before production. The measured minimum leaves 0.028 mm beyond the combined placement allowance. The revised route also checks the [workbench chords](../../../consoles/n64/hardware/enclosure/controller/j6/assembly.omg) separately. The four-sided rendering uses 12 rings per jacket. At full wire diameter the displayed chords leave 0.312 to the assembly and 0.436 between J6 jackets. Use the forming schedule for manufacture. Measure force, strain, bend set, wear, fillet heights and adhesive strength on physical samples.

The [spindle test](mount.omg) encloses the board, probe approach, formed wires and drawn chords in one box. It checks the X and Z sides and the top independently. For a vertex at radial distance r and height h above the pivot, the radial bound after tilt is r + |h| sin(0.512). The lowest height is at least min(h, h cos(0.512)) − r sin(0.512). Convexity of the radial bound and concavity of the height bound extend a common separating line to every point on a triangle. A long tapered shaft triangle can clear the box above one end and beside the other, so a single horizontal or vertical test alone can falsely report a collision.
