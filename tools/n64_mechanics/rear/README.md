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

- Look at the contact face facing the paddle. Its local +X and +Y follow controller +X and +Z. The origin is (−5.70, 21.20, −11.50) mm. The unpopulated back seats against the keeper. Keep the 11.40 × 9.00 outline and select the stack by the measured heights at the seating and contact surfaces. The nominal web support is 1.20 below the seat and the 35 µm contact face another 0.035 below it. Include coating, bonding and finish in the height measurement.
- Check the 0.40 gap and Ø4.55 contact opening. Keep W1 and W2 at (1.80, 1.55) and (9.60, 1.55) in the daughterboard frame. Each 1.20 × 2.30 land exposes 1.70 along the outgoing wire and has a 0.60 covered tail. The 0.20 feed traces run under the web skirt. Verify the web seats without rocking on the covered trace steps. The nominal 0.05 height budget is small enough for mask buildup to matter.
- Use `unpowered-z.zip` for the complete set of Gerber layers. Both drill classes are empty. Compare with the KiCad plots, adding 9.00 to plotted Gerber Y for board coordinates. Check the contact and lap windows on F.Mask and the absence of paste on both layers. IPC shows the lap contacts as S3 because the windows are separate graphics. KiCad 10.0.9 reported zero violations and zero unconnected items in the sample.
- Before wiring, measure SW1.1 to W1, SW1.2 to W2 and isolation between W1 and W2. Install the membrane and exercise the switch. Measure continuity during press and restoration of isolation on release. Verify J5 visually and electrically before attaching either wire. Once attached, in-circuit resistance can include paths through U1.

## Limits

[Delivery](delivery.omg) checks ownership, dimensions, mask openings, pill coverage and DRC. It samples plotted copper at 25 and 10 µm, reopens KiCad and compares the re-exported layers. Require two islands and four terminals. [Regressions](test.omg) run with `--group RearBoardTests::run` on the [mechanics plan](../build.omg). The checker rejects a shifted split, unterminated feed, bare trace in a wire window, missing plated hole or reassigned U1 pin. Use `n64_inspect switches` for moving-part interfaces and exported elastomer coupons.

Geometry cannot establish contact resistance, tactile force, wear, thermal damage, adhesion, plating life, strain relief or acceptance by the controller ASIC. Measure the assembled stack, contact force and resistance through the entire stroke, including side play, before any electrical operation.
