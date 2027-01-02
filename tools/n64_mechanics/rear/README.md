# Z paddle continuity coupon

Build [the inspector](../README.md) and run the following from the Nostalgia root. Use an empty output folder. Keep this board, the main board and the cartridge gauge in separate directories.

```sh
mkdir -p build/rear
cd build/rear
../inspect/n64_inspect z-board
kicad-cli pcb drc --all-track-errors --severity-all --format json -o drc.json unpowered-z.kicad_pcb
kicad-cli pcb export ipcd356 -o terminals.d356 unpowered-z.kicad_pcb
kicad-cli pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,Edge.Cuts --output plotted/ unpowered-z.kicad_pcb
```

**Keep unpowered.** The [board](../../../consoles/n64/hardware/board/layout/controller/rear_card.omg) reuses the [Z electrodes](../../../consoles/n64/hardware/board/layout/controller/rear_contact.omg) and [slide](../../n64_cad_compile/controller/controls/rear/README.md). It connects the previously open test lands to two distinct solder pads. Their placement and wiring are proposed replacements. The existing main board remains a prototype.

## Follow the two conductors

The [pinned CFS8120 source](https://github.com/RWeick/N64-Controller-CFS8120-200010-00/blob/cb21baaaad183410c0439e65bd702f83788aa32f/N64_Controller.kicad_pcb#L1458-L1478) gives J5 two Ø1.00 holes. Its [U1 pin 20](https://github.com/RWeick/N64-Controller-CFS8120-200010-00/blob/cb21baaaad183410c0439e65bd702f83788aa32f/N64_Controller.kicad_pcb#L2484-L2491) carries Z. The donor specifies neither the layout of this small switch nor its orientation. Use these assignments on the replacement.

| Network | Daughterboard contact | Hand solder | Main board | Main board terminal X,Y mm | IC check |
| --- | --- | --- | --- | --- | --- |
| BTN_Z | SW1.1 | W1 | J5.1 | 82.380, 25.287 | U1.20 |
| GND | SW1.2 | W2 | J5.2 | 84.880, 25.287 | U1.18 |

- Look at the contact face facing the paddle. Its local +X and +Y follow controller +X and +Z. The origin is (−5.70, 21.20, −18.00) mm. The unpopulated back seats against the keeper. Keep the 11.40 × 9.00 outline and select the stack by the measured heights at the seating and contact surfaces. The nominal web support is 1.20 below the seat and the 35 µm contact face another 0.035 below it. Include coating, bonding and finish in the height measurement.
- Check the 0.40 gap and Ø4.55 contact opening. Keep W1 and W2 at (1.80, 1.625) and (9.60, 1.625) in the daughterboard frame. Each 1.20 × 2.15 land starts 0.55 from the board edge, exposes 1.70 along the outgoing wire and has a 0.60 covered tail. The 0.20 feed traces run under the web skirt. Verify the web seats without rocking on the covered trace steps. The nominal 0.05 height budget is small enough for mask buildup to matter.
- Use `unpowered-z.zip` for the complete set of Gerber layers. Both drill classes are empty. Compare with the KiCad plots, adding 9.00 to plotted Gerber Y for board coordinates. Check the contact and lap windows on F.Mask and the absence of paste on both layers. IPC shows the lap contacts as S3 because the windows are separate graphics. KiCad 10.0.9 reported zero violations and zero unconnected items in the sample.
- Before wiring, measure SW1.1 to W1, SW1.2 to W2 and isolation between W1 and W2. Install the membrane and exercise the switch. Measure continuity during press and restoration of isolation on release. Verify J5 visually and electrically before attaching either wire. Once attached, in-circuit resistance can include paths through U1.

## Wire the unpowered fixture

Open `z-wiring.png` for the underside during assembly. The [two curves](../../../consoles/n64/hardware/enclosure/controller/rear/lead.omg) run from the open edge of the slide to the plated holes at J5. The [assembly](../../../consoles/n64/hardware/enclosure/controller/rear/wiring.omg) shows exposed contact lands, tinned ends and insulated conductors. The Gerbers carry the complete trace and mask patterns. Solder fillets, adhesive, buried traces and the thin mask steps under the web are absent from the mesh.

Use [the generated sheet](bench.omg) `unpowered-z-wires.txt` to make a forming jig. Its XYZ points are in controller millimetres. P1, P2, P4 and P5 are cubic control points. Route the jacket along the curves, with 2.55 stripped at W and 2.80 at J5. W1 and W2 consume approximately 31.40 and 28.27 mm of straight wire including stripped ends. The printed integration interval excludes process tolerance and strain. Fit and trim actual stock in the fixture.

1. Select by measured outside diameter ≤0.55, nominal Ø0.25 tinned end and supplier static bend capability at 3.00 mm centreline radius. These are proposed input constraints. No original wire or bonded joint has been characterized.
2. Before installing the main PCB, use `z-j5.png` at X = 12.631 to inspect the through end. Seat the wires from below, solder from the component side and verify barrel wetting. The straight section projects 0.60 above the main board. The empty radial gap in the section requires solder. Keep neighboring through-hole component tails within 1.25 of the underside.
3. With the lower shell off, register the keeper and wired main board in the jig. Dress the leads clear of the empty H3 mounting bore. Before closing, check placement within 0.15 of the centreline, including the board registration error. Keep both ends free of tension.
4. Use `z-lap.png` at X = −3.899 to inspect W1. Solder each bare lap to its own pad on the exposed underside. The nominal overlap is 1.40. Verify at least 1.20 on metal and keep the fillet within 0.50 of the conductor axis. Protect the membrane and adhesive from heat. Keep solder out of the switch and adhesive out of the contact window.
5. Verify lead strain relief, solder clearances, withdrawal strength and full-stroke resistance on the physical assembly. For the exploded service pose desolder W1 and W2 first. The leads travel with the main board.

## Read the fit evidence

[The sweep](scan.omg) checks both leads against the workbench triangles of the two shells, main assembly, keeper, rear switch, full paddle travel, stick and installed Pak. It checks 32 subcurves per cubic and both straight ends, charges the bound on departure from each chord, and checks every opposing pair. Testing the paddle at half travel and subtracting 0.375 mm covers all 0.75 mm of translation. Every jacket must retain 0.15 mm allowance for combined placement and 0.13 for possible seat lift. The screen assumes the wire can stay within this displacement envelope. Confirm springback and stress in a formed sample. The 22 render rings follow the same centreline within 0.060 mm chord error.

| Lower bounds in mm before placement allowance | W1 | W2 |
| --- | ---: | ---: |
| Centreline bend radius | 3.292 | 3.292 |
| Jacket to assembly | 0.338 | 0.340 |
| Jacket to moving paddle | 0.845 | 0.702 |
| Bare end to J5 bore wall | 0.362 | 0.362 |
| Reserved mounting posts | 2.764 | 1.386 |
| Reserved component tails | 2.294 | 2.383 |

Values are rounded to 0.001 for reporting. The interlead gap is at least 0.800 mm with both radii fully charged. The [post and terminal checks](clearance.omg) reserve full-diameter posts through every mounting bore and short tails through the other plated component holes. The first trial passed the assembly surfaces yet intruded 0.369 into a potential H3 post. A regression retains that trial. Both ends of the required lap must also meet real exposed copper triangles.

## Limits

[Delivery](delivery.omg) checks ownership, dimensions, mask openings, pill coverage and DRC. It samples plotted copper at 25 and 10 µm, reopens KiCad and compares the re-exported layers. Require two islands and four terminals. [Regressions](test.omg) run with `--group RearBoardTests::run` on the [mechanics plan](../build.omg). The checker rejects a shifted split, unterminated feed, bare trace in a wire window, missing plated hole or reassigned U1 pin. Use `n64_inspect switches` for moving-part interfaces and exported elastomer coupons.

Geometry cannot establish contact resistance, tactile force, wear, thermal damage, adhesion, plating life, strain relief or acceptance by the controller ASIC. Measure the assembled stack, contact force and resistance through the entire stroke, including side play, before any electrical operation.
