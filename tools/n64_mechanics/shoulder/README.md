# Upright L/R switch coupon

[Mechanics](../README.md) · [Controller board](../../../consoles/n64/hardware/board/controller_reference.md) · [Travel and holder](../../n64_cad_compile/controller/shoulder/README.md#backed-contact-study)

## Export the unpowered board

Build [n64_inspect](../README.md#inspect-the-assemblies) and run
`n64_inspect lr-board` in a writable review directory.
Inspect `unpowered-lr.kicad_pcb` and the separate plated and plain
drill files in `unpowered-lr.zip`. This is a proposed 12 × 5.40 × 1 mm
switch coupon. The analytic shoulder STEP is still a blank fit gauge.

* The [artwork](../../../consoles/n64/hardware/board/layout/controller/shoulder_card.omg)
  uses two 0.80 × 1.50 mm lands at 1.10 mm pitch on the contact side.
  Their common Ø3.05 mm aperture excludes paste. A 0.20 mm trace
  runs from each electrode to a 1 mm square land with a 0.50 mm drill.
* Each W1 centre is 1.15 mm below the top edge. Both 1 mm lands
  clear that edge by 0.650 mm and the 3.50 mm guide by 0.250 mm.
  A 0.075 mm mask expansion leaves 0.575 mm and 0.175 mm respectively.
  Check mask registration, edge finishing, wire insulation and solder
  fillet height on both faces.
* The proposed Ø2.30 mm insert covers a 0.20 mm radius patch on
  each land with 0.15 mm placement allowance, 0.10 mm edge wear
  and 0.05 mm etch allowance. Confirm the finish with the supplier.
* [The exporter](../coupon.omg) checks the generated files before
  writing them. Each net has two terminals. At 25 and 10 µm pitch
  expect two isolated copper components and six contact samples
  because each plated termination contributes a land on both faces.
  The [tests](test.omg) also lift a trace, move a pad, exchange a
  net and alter a drill. Run the mechanics suite with
  `--group ShoulderBoardTests::run`.

Run standalone KiCad DRC on the exported board.

```sh
kicad-cli pcb drc --all-track-errors --exit-code-violations --format json \
  --output unpowered-lr.drc.json unpowered-lr.kicad_pcb
```

Both W1 lands on the former 5.00 mm board failed the default 0.50 mm
copper-to-edge rule by 0.25 mm. Extending the free edge 0.40 mm keeps
the seat, switch and wire datums unchanged. Moving W1 down 0.30 mm
would put copper 0.05 mm into the guide. The [board check](../../../consoles/n64/hardware/board/layout/controller/shoulder_card.omg)
reserves 0.50 mm to the routed edge even after mask expansion.
The [insertion check](../../n64_cad_compile/controller/shoulder/README.md#upright-switch-and-wire-clearance)
uses the taller stock.

## Connect the same artwork on either side

View SW1 face on, with W1 at the top. W1.1 is to the left.
The proposed contact is passive. Reversing the wire order on the
left keeps the ground lead inboard on both hands. Fit a separate
coupon in each guide with SW1 facing the key. Orient the cable
toward the backing.

| Contact side | Signal | Return |
| --- | --- | --- |
| L | W1.2 to J3.1 to U1.58 | W1.1 to J3.2 to GND |
| R | W1.1 to J4.1 to U1.21 | W1.2 to J4.2 to GND |

Check the [main-board terminals](../../../consoles/n64/hardware/board/layout/controller/leads.omg)
with `n64_inspect copper`. Verify backing pressure, routing, insulation,
resistance and release before connecting anything powered.

## Form the leads

Run `n64_inspect lr-board` for `unpowered-lr-wires.txt`. Use this
[schedule](bench.omg) with the [shared forming conventions](../forming.omg)
and the assembled XYZ datum. Read one pair per key. The board origins
differ by hand so the right signal and return have shorter runs.
The [installed paths](../../../consoles/n64/hardware/enclosure/controller/shoulder/wiring.omg)
use Ø0.18 mm tinned conductors, Ø0.40 mm insulation and minimum static
bend radius 1.60 mm. Leave 0.45 mm exposed on each approach. The bare
ends extend 0.40 mm beyond SW1 and 0.60 mm above the main board.
The resulting nominal strip lengths are 1.85 and 2.65 mm.
With 0.15 mm radial placement allowance, the Ø0.18 mm tinned end
requires at least 0.48 mm of finished clear diameter. The nominal
Ø0.50 mm hole has only 0.01 mm of radial reserve. Confirm plating,
finished hole tolerance and tinned diameter with a physical pin gauge.

The cut bounds account for integration and output rounding. Add
manufacturing tolerances separately. Build and check a fixture before
selecting stock. The [installed checks](../../n64_cad_compile/controller/shoulder/README.md#installed-leads)
cover a proposed final placement. Lead retention, solder fillets,
order of assembly, strain, cycle life and compatibility remain open.

## Inspect the mounted webs and leads

Run `n64_inspect four-lr-wires` to produce `lr-left.png`,
`lr-right.png` and `lr-contact.png`. Check the left and right wire
order before comparing the contact face. Both shoulders use the
[drilled coupon and paths](../../../consoles/n64/hardware/enclosure/controller/shoulder/assembly.omg)
with the main board in its seated pose. The upper and lower shell,
lever, fasteners and other harnesses are removed for inspection.
The web is unloaded. Inspect the installed stroke with the
[backed switch check](../../n64_cad_compile/controller/shoulder/README.md#backed-contact-study).

The two faces of each rectangular W1 land follow the actual
barrel in the coupon. The wires are shown before soldering.
Straight exposed tails meet the insulation on either end. The
mesh samples the forming curves with 12 chords per insulated
run, rejecting centreline deviation above 0.08 mm.
The qualification model uses the continuous cubics.
