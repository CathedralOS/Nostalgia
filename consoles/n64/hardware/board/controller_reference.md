# NUS-005 controller board

[Hardware](../README.md) · [Assembly](../enclosure/controller/controller_pcba.omg) · [Audit tests](../tests_audit.omg)

Use the **unpowered fit gauge** to test clearance before ordering a populated PCB. The KiCad electrical reference currently fails DRC. The workbench and copper exports share a separate [unpowered prototype route](../../../../tools/n64_routing/README.md).

| Task | Source | Scope |
| --- | --- | --- |
| Check the physical outline and holes | [KiCad gauge](reference/controller_fit_gauge.kicad_pcb) · [STEP](reference/controller_fit_gauge.step) | 140 × 60 × 1.6 mm, 26 line segments, 8 arcs and 10 nonplated holes. No copper or components. |
| Inspect the 3D assembly | [Board profile](controller_profile.omg) · [Controls](controller_buttons.omg) · [Screw positions](../enclosure/controller/fasteners.omg) · [Pak](../enclosure/controller/pak_datums.omg) | The display uses the measured outline, drill centres and footprint origins. Component bodies, membrane stroke, shell pose and seating heights still need measurement on hardware. |
| Follow the button signals | [Routed controller](nus_ctrl_pcb.omg) | 57 connected nets. The workbench still highlights selected input and power nets. |
| Place the 57-net board | [Placement](layout/controller/population.omg) · [Placement tests](../../../../tools/n64_mechanics/population_tests.omg) | 43 footprint sites and 189 terminals. The initial board has 132 missing connections. |
| Inspect electrical design | [RWeick CFS8120-200010-00](https://github.com/RWeick/N64-Controller-CFS8120-200010-00/tree/cb21baaaad183410c0439e65bd702f83788aa32f) | Upstream KiCad project, 51 footprints, 64-pad CNT-NUS, 32 Pak contacts and two shield tabs. Use this revision only. |

## Provenance and coordinate system

The gauge is a mechanical extraction from RWeick's [N64_Controller.kicad_pcb](https://github.com/RWeick/N64-Controller-CFS8120-200010-00/blob/cb21baaaad183410c0439e65bd702f83788aa32f/N64_Controller.kicad_pcb), under the [GPL v3](reference/LICENSE). The gauge preserves Edge.Cuts and nonplated drills, replaces each drill's parent footprint with a board-only hole, and removes electrical artwork. Its STEP model extrudes the bottom outline face, including the ten holes, to the nominal finished thickness. Reopening the STEP in FreeCAD yielded one valid solid of 9,944.43 mm³. KiCad's board-only STEP represents just the 1.51 mm dielectric on this stackup. Using that thinner core for fitting would overstate clearance.

The PCB file SHA-256 is `31c4876dde37f904d0ab3fa47077fd844c3e556ece14075b07ad7061848137d2` for the upstream revision. KiCad to local XY in mm is `(x − 75.578, 123.844 − y)`. The STEP uses this local frame. Local XYZ to unposed controller XYZ is `(x − 69.75, 22.4 + z, −7.5 − y)`. The stock moves rigidly. The workbench triangulates KiCad's 106-point outline and 32 chords per drill. Use the analytic gauge for machining.

* H1 and H6 use Ø4.8 mm drills at (34.9735, 36.5) and (104.9235, 36.5). Their footprint library names say 4.5 mm. The drill coordinates govern. The display rounds positions to integer micrometres.
* The other six H holes are Ø2.2 mm. The [machined locating pins](../../../../tools/n64_cad_compile/qualification/joints/README.md) use H2 at (63.107, 17.845) and H7 at (110.539, 18.826) from the underside. The reference identifies both as nonplated mounting holes. Confirm neither is reserved for donor components or flexible membranes. H1 and H6 retain their clamping screws. J1 has two Ø4.3 mm nonplated holes on 40 mm centres and a socket centre at (70.069, 51.05). The gauge omits all plated slots and contacts.
* Confirm the actual controller revision before fitting. Measure stock thickness, both wing gaps, shoulder heights, connector travel and membrane compression on a donor. Verify the board sits without bending when the screws are tightened.

## Check the routed circuit against the gauge

The routed board uses positive Y toward the rear of the controller. The old approximation with three rectangular notches let a trace pass rule checks while crossing the true edge. Both electrical writers, the inspector and the assembled substrate use the same 106-point perimeter. The controller rounds the source chord endpoints to the nearest micrometre once, when building the board. The independent gauge retains the analytic arcs. Run [the offline copper check](../../../../tools/n64_mechanics/README.md#inspect-the-plotted-copper) to test every route, drill, annulus and land against that perimeter at 0.5 mm. The footprint boxes use 0.2 mm. The centre cut reaches Y = 12.0 mm. For an independent check, export the routed prototype to KiCad, replace its Edge.Cuts with the gauge lines and arcs translated by (−75.578, −63.844) mm, and check copper-to-edge clearance at 0.5 mm. Do not duplicate the drills. The two Ø4.3 mm nonplated holes at X = ±20 mm belong to J1's 50 × 10 mm courtyard. The donor lists them as local J1 holes. Treating those holes as unrelated board fixtures produces two KiCad 10 courtyard conflicts. This overlay checks fit of the proposed artwork only. It cannot qualify the upstream electrical project.

### Proposed switch stack

Use [the eleven donor centres](controller_buttons.omg), [prototype routing](nus_ctrl_pcb.omg) and [stroke check](layout/controller/key_contacts.omg) together. The centres come from the CFS8120 board. The two-electrode pattern and the bonded silicone parts are new proposals. Neither the KiCad donor artwork nor a stock membrane can validate them.

| Item | Nominal geometry | What to verify |
| --- | --- | --- |
| Contact pair | Two 3.40 × 1.50 mm lands on the upper face, 35 µm copper, 0.60 mm gap | Signal above centre, ground below. Confirm ENIG thickness, finish, contamination and conducting silicone compatibility. |
| Mask | Common Ø5.75 mm aperture, no paste or reference ink | B, C-left and C-up return through vias to the east. The other eight exit south. The nearest of those vias is 4.10 mm from its centre. Check neither artwork nor annuli intrude into another opening. |
| Web | Ø7.2 mm skirt, Ø6.46 mm inner opening, Ø6.06 mm head, height 1.835 mm above the laminate | Verify the annular foot can be held in position and the web can invert without binding. The geometry omits carrier film, adhesive and mask thickness. |
| Conductive insert | Ø3.80 × 0.30 mm, 0.455 mm free gap to copper | Maintain a 0.235 mm radius contact patch on each electrode after 0.10 mm edge wear, 0.05 mm etch loss and offset. Measure the minimum contact area and required pressure on coupons. |

Run [`n64_inspect copper`](../../../../tools/n64_mechanics/README.md#inspect-the-plotted-copper). It checks the electrode nets and placement, artwork clearances, eleven rest positions, seven axial presses and all four arms in each cardinal and diagonal rocker position. Expect 50 station checks and 19 selected contacts. The rocker projection uses the rig's X then Z rotation, with full plunge at each commanded endpoint. It bounds sliding along the underside and rotation with it. This does not model arbitrary intermediate thumb motion, rubber buckling or the time required to switch.

The proposed lateral allowance is 0.760 mm from [registration](../../../../tools/n64_cad_compile/qualification/joints/README.md), plus 0.050 mm placement and 0.050 mm shear. The 16-sided geometry leaves 0.040 mm clearance to the aperture and at least 0.061 mm under the head for the seven stems. A separate **±0.030 mm assembled vertical error limit** includes stack height, finish, bonded insert and local bow. Normal board thickness and bow allowances cannot guarantee this. At ±0.050 mm an adjacent arm can already close during a cardinal press. Measure the free and loaded gaps at all stations under clamp force.

For each digital command the spherical stop seats at a nominal 0.200 mm plunge. The CAD comparison allows 0.0001 mm numerical error separately from the assembled stack allowance. At this nominal stroke the compression demand above the insert reaches approximately 0.604 mm. The [bearing checks](../../../../tools/n64_cad_compile/qualification/joints/README.md#bearing-and-contact) bracket the actual model's touchdown and screen the same eight tilt commands at every plunge from 0.199 to 0.209 mm. Over this wider interval the minimum open and closing reserves are 0.0066 and 0.0207 mm. Allow up to 0.614 mm of required compression, about 59% of the 1.045 mm available. The remaining height excludes hard bottoming only. The [workbench assembly](../enclosure/controller/controller_pcba.omg) uses the same undeformed solids and the rig moves the rigid keys. It does not deform the rubber. Test force, return, creep, resistance, isolation and life before accepting any stroke. Use [the native coupon and section exporter](../../../../tools/n64_mechanics/README.md#inspect-and-export-a-switch-coupon) for the undeformed geometry. The hardware qualification for the membrane remains unresolved. The switch prototype does not resolve the incomplete U1 wiring below.

### Pak socket and unresolved wiring

The [J1 mating study](../enclosure/controller/socket/README.md) uses the same registered drills and slot strokes as the electrical board. The assembled substrate cuts the ten nonplated holes and all 58 owned terminals, including the 34 J1 operations. The workbench omits the 72 small tented routing bores from the runtime mesh. The ZIP includes them. The separate unpowered gauge retains just the 10 mechanical holes.

[The socket layout](layout/pak_socket.omg) assigns all 32 contact numbers from the pinned CFS8120 design. Each has one Ø1 mm plated drill and a Ø1.75 mm annular land. The four staggered rows preserve the donor's departure from nominal pitch to the nearest micrometre. J1.1 and J1.17 share GND, J1.15 and J1.31 share VCC (named VDD33 here), and J1.9 routes A2 to U1.41. The workbench still highlights A2 for aggregate Pak activity. The first trial routed the return across the right shoulder switch. At Y = 46.400 mm the revised 450 µm trace leaves 250 µm nominal clearance from the switch trace and leading row.

The former workbench used only 20 U1 lands. Its DRC passed while 27 Pak signals had no peer and 38 expected U1 pins were absent. [The donor check](layout/pak_socket.omg) now requires all 32 contact numbers and their assigned U1 endpoints. This includes the two D5 pads and the multiple supply and ground pads. [The package](layout/controller/cnt_nus.omg) registers all 64 formed leads to their actual lands. The lead bends, package body height and solder process are provisional.

J1.33 and J1.34 are shield slots. Both 2.50 × 4.00 mm lands have ground returns on the lower face. Independent KiCad drill and Gerber exports from the pinned donor locate the slot centres at X = 55.394 and 84.744 mm, Y = 51.050 mm. The Ø1.35 mm tool strokes run 0.85 and 1.40 mm along Y. The 0.30 mm offsets move the **copper** outwards to X = 55.094 and 85.044 mm. The [routed bare-board ZIP](../../../../tools/n64_routing/README.md#recheck-the-archive) contains 130 operations in `pth-drill.drl`, including two G85 strokes, and ten holes in `npth-drill.drl`. Plotting the emitted board separately in KiCad 9 confirmed both tool tables, all positions and both lands. All 34 J1 plated operations agree with donor CAM after translation and rounding to the nearest micrometre. A reversed slot stroke has the same endpoints. The mechanical gauge excludes the plated holes and slots by design. **Do not order the powered controller board from these outputs.**

## Populate the offline routing input

Call [population.populate](layout/controller/population.omg) with an exclusive mutable
Fabrica `Board`. The call resets the board and installs the same perimeter,
ten nonplated holes, eleven split membrane switches and 34 J1 terminals
as the live circuit. It sets 200 µm minimum trace width and clearance on
two layers. There are 131 surface lands, 58 owned plated terminals and
no routing vias, traces or zones. The 43 sites plus the eight standalone
H holes account for the 51 source footprints. Both oscillator sites are
present. Identify the populated option on hardware before assembly.

The source is the pinned [CFS8120-200010-00](#provenance-and-coordinate-system)
PCB above. Reconstruct pad positions and widths from the footprint transforms.
For a local KiCad pad at (u,v) rotated by footprint angle a, add
(u cos a + v sin a, v cos a − u sin a) to its KiCad origin. Then apply the
board transform above and round to micrometres. Use the pad’s final
orientation for width and height. No routes, pours or switch artwork are
copied. All 167 non-switch terminals agree in center and outer dimensions
with that source to the nearest micrometre. **75 oval and 12 rounded
rectangular lands use rectangular envelopes.** This adds copper at their
corners and changes mask, stencil and solder wetting requirements.

| Element | Source facts and model assumptions |
| --- | --- |
| [U1](layout/controller/cnt_nus.omg) | The 64 land centers retain the 3 µm shift at pins 17–19. Pins 50 and 51 both use D5. Pins 22 and 23 share the internal data net. Pin 60 has C3 to ground. |
| J1 | The socket body extends from Y = 22.4 to 11.5 mm under the board. Its 50 × 10 mm courtyard is on the bottom. Using the source top courtyard in this placement overlaps C13. Preserve tool and land coordinates in either case. |
| J2 | Contacts 1, 2 and 4 have Ø1 mm drills. Contact 3 is a surface ground termination. F1, F2 and F3 separate cable and local ground, supply and data respectively. Verify part identities and orientation. |
| J3, J4, J5 | L, R and Z have signal at pin 1, ground at pin 2. J5 rotates −90°. [Direct wire terminals](layout/controller/leads.omg) retain plated drills and mask openings, with no package height, paste or BOM part. Locate the switches and solder envelopes separately. |
| J6 | Pins 1–6 carry XA, VCC, GND, XB, YA, YB. U1 pins 6–9 read XA, XB, YB, YA. See the [unpowered continuity fixture](../../../../tools/n64_mechanics/j6/README.md). |
| C1, C2, C8 | C1 positive is pin 1. The body center is 1.25 mm to its right. The other two have 7.60 mm pitch. Package heights remain proposals. |

IDs 1–47 preserve the earlier simulation mapping. Here ID 3 is the internal side of
F3, ID 4 means OSC1 and ID 6 means XA. IDs 48–50 are XB, YA and YB.
IDs 51–54 are OSC2, R2.OSC2, R3-C14 and CNT-NUS.P60. IDs 55–57 are
cable ground, 3.3 V and data. An unknown part ID or component kind means
the catalog still lacks that assignment. See [unresolved conflicts](reference/electrical.md#work-required-on-200010-00)
for disputed U1 ground, supply and D5 ties, R1 numbering and ERC issues.
The PCB supplies working hypotheses. Continuity measurements, a verified
schematic and component data are still required.

From the Nostalgia root, run the placement and independent pin checks.

```sh
omega build --offline --compare-tests --group PopulationTests::run --psi-work-budget 1200000000 tools/n64_mechanics/build.omg
```

An unrouted KiCad 9.0.2 export returned zero error-level placement
violations and 132 unconnected items. All 57 nets start open, with zero
single-terminal nets. The regression checks that merging two optical
channels fails the endpoint test even if placement DRC stays clean.
[Route and verify](../../../../tools/n64_routing/README.md) with the offline driver. The current board required four deterministic passes and has 647 tracks and 72 additional plated vias. KiCad 9.0.2 found no violations or unconnected items. Both 25 and 10 µm Gerber readbacks identified 391 layer contacts in 57 connected components. The router protects the eleven switch windows, each H1/H6 clamp face and the D-pad bearing. Mechanical clearance assumes the stated mounting and guide tolerances.

The board is a design trial. Validate the conflicting donor signals, connector pin orientation, power distribution, component heights, actuator stack and fabrication limits before any powered build.

## Regenerate and check the unpowered gauge CAM

From the Nostalgia root with KiCad 9.0.2, copy the gauge to an empty build directory to keep KiCad's project state local.

```sh
set -eu
out=build/n64-controller-gauge
mkdir -p "$out"
cp consoles/n64/hardware/board/reference/controller_fit_gauge.kicad_pcb "$out"
cd "$out"
pcb=controller_fit_gauge.kicad_pcb
kicad-cli pcb drc --all-track-errors --exit-code-violations --format json -o gauge-drc.json "$pcb"
kicad-cli pcb export gerbers --layers Edge.Cuts --no-protel-ext -o ./ "$pcb"
kicad-cli pcb export drill --format excellon --excellon-separate-th --excellon-units mm --excellon-zeros-format decimal -o ./ "$pcb"
test "$(grep -c '^X.*D01' controller_fit_gauge-Edge_Cuts.gbr)" -eq 34
test "$(grep -Ec '^G0[23]' controller_fit_gauge-Edge_Cuts.gbr)" -eq 8
test "$(grep -c '^X' controller_fit_gauge-NPTH.drl)" -eq 10
! grep -q '^X' controller_fit_gauge-PTH.drl
```

The profile Gerber and NPTH file use the same absolute origin. Specify **unclad 1.6 mm stock** with the fabricator. The empty PTH file has no cuts. Gauge DRC passed with zero violations. Comparison against KiCad's upstream Gerber and Excellon output matched all outline moves, arcs, tools and NPTH positions.

## Reproduce the electrical review

Read the [switch, connector and alternate revision review](reference/electrical.md) before interpreting the violation totals.

Use a fresh checkout in the ignored build tree. Run from the Nostalgia root. The final command returns status 5 on the pinned design. Do not order this electrical board.

```sh
set -eu
git clone https://github.com/RWeick/N64-Controller-CFS8120-200010-00.git build/controller-review
cd build/controller-review
git switch --detach cb21baaaad183410c0439e65bd702f83788aa32f
pcb=N64_Controller.kicad_pcb
echo "31c4876dde37f904d0ab3fa47077fd844c3e556ece14075b07ad7061848137d2  $pcb" | sha256sum -c -
kicad-cli pcb drc --schematic-parity --all-track-errors --exit-code-violations --format json -o drc.json "$pcb"
```

KiCad 9.0.2 reported 315 errors and 57 warnings plus 14 schematic parity warnings. Review the 31 shorting-item reports, 196 solder-mask bridges, keepouts, clearances, thermal relief and net conflicts against the actual contact process and a donor schematic. Zero unconnected items does not establish correct connectivity. Recheck library mapping and the board house's carbon-contact and mask rules before any electrical release.

[The mechanical test](../tests_audit.omg) checks board area, NPTH sizes and locations, screw registration, slot centre, layer height and emitted triangle counts. Run the registered hardware group from the Nostalgia root.

```sh
omega build --offline --compare-tests --group Nus001AuditTests::run --psi-work-budget 1000000000 consoles/n64/hardware/build.omg
```

## Repeat the static fit review

Use the unposed STL pair and the 1.60 mm STEP gauge. Tessellate the gauge, apply the rigid transform above and run triangle contact detection against each shell separately. Keep intended seat contacts visible. In VTK, use all contacts with box and cell tolerances set to zero. Group contact endpoints by height and check the footprint of each group against the two screw axes.

### Current continuous deck

On NUS-005.r5 the zero-tolerance VTK screen found contacts only at the intended H1/H6 annuli. No endpoints appeared between Y = 22.401 and 23.999 mm. The separate nominal screens for component envelopes, seven axial button cylinders, eleven membrane cylinders and the two shoulder envelopes found no contact with the revised shell surfaces. The [106-segment perimeter test](../../../../tools/n64_cad_compile/qualification/joints/README.md#pcb-perimeter) includes an assumed process and registration allowance. These screens do not validate the populated board or its wiring.

| r5 STL | SHA-256 | Gauge contact plane |
| --- | --- | --- |
| Upper | `b4d2e5798b2c5be763746b5231c26240160bd70642616c0c8cb4a230a630d462` | Y = 24.00 mm |
| Lower | `8d510686b435ed7fda0ebb68f258cfdef43834f3f5a57cda41158278a11aee77` | Y = 22.40 mm |

### Earlier independent pads

| Reviewed STL | SHA-256 | Gauge contacts |
| --- | --- | --- |
| Reinforced upper | `097d8102787d27d37c5b156ff50652f4d00dc37cf6074acaf1192df6398cf9c7` | H1/H6 shoulders at Y = 24.00 mm |
| Lower | `46ec91227fb10508d1ba4386801637ea2061567e81e006904e1b2c407d9c7c2d` | H1/H6 shoulders at Y = 22.40 mm |

This table records an earlier shell pair, before the machined locating pins. On that pair no gauge contacts occurred between Y = 22.401 and 23.999 mm. The same shell pair cleared nominal envelopes for U1 with leads, C1, the 22 smaller passives, Y1/Y2, J1–J6 and the Pak tongue. The seven axial buttons were checked as full-radius cylinders through the bores. The eleven membranes were bounded by Ø7.2 mm cylinders. The two shoulder caps were bounded by their unchamfered crescents from Y = 11.80 through 21.90 mm. Both cleared the gauge and shells with a nominal 0.50 mm vertical gap to the stock.

That historical review compared the Z and stick parts with the shells and main board. It missed a 2.400 mm interference between the lower race and the Z switch board. See the [new sleeve and keeper checks](../../../../tools/n64_cad_compile/controller/controls/README.md#proposed-fit-in-millimetres) before using the stick assembly. The stick rim touched the upper ledge only at Y = 34.80 mm. For the Pak, extend each bounding box 48 mm along negative Y from the seated pose. The swept body, cap, latch, ribs and tongue cleared the lower shell and both nominal socket rails along this straight path.

These are surface contact checks on nominal geometry. Repeat them on geometry changes. See [sampled clearance and travel](../enclosure/controller/README.md#prototype-measurements) for control travel and [wall measurements](../enclosure/controller/README.md#upper-wall-measurements) for the reinforced regions. Manufacturing tolerances, solder fillets, wiring, connector spring contacts and latch deformation still require separate validation.
